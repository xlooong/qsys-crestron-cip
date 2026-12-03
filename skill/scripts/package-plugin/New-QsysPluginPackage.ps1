<#
.SYNOPSIS
    把 Q-SYS 插件文件打成 Q-SYS 可识别的 .nupkg（NuGet 包）。

.DESCRIPTION
    产物结构与 QSC 官方 qsc-managed-plugins 下的包一致：
      _rels/  [Content_Types].xml  <Id>.nuspec  content/  package/
    其中 content/ 内放插件本体与可选图标/帮助/样式。
    打包完成后会回读 zip 校验 content/ 与 nuspec 是否存在。

.PARAMETER PluginFile
    插件文件路径，支持 .qplug / .qplugx / .qplugx2。

.PARAMETER Id
    NuGet 包 ID，必须全局唯一，不要与 QSC 官方包重名（建议加个人前缀）。

.PARAMETER Version
    包版本，只能递增，例如 1.0.0。

.PARAMETER Title
    显示名称；缺省用 Id。

.PARAMETER Author
    作者；缺省用当前 Windows 用户名。

.PARAMETER Description
    包描述，支持 Markdown。

.PARAMETER Icon
    可选，包图标文件（png/jpg），会复制为 content/icon.png。

.PARAMETER IconUrl
    可选，公网 https 图标 URL。个人包上架 Q-SYS Library 时需要；不要用 http://content/...

.PARAMETER ExtraFiles
    可选，额外文件（帮助页、截图、CSS、字体等），全部复制进 content/ 根目录。

.PARAMETER OutputDir
    输出目录，缺省为当前目录。

.PARAMETER NuGetExe
    可选，nuget.exe 路径；缺省用 PATH 中的 nuget，找不到则下载到
    %LOCALAPPDATA%\QscPluginPackaging\nuget.exe。

.EXAMPLE
    .\New-QsysPluginPackage.ps1 -PluginFile .\wxldemo.qplug -Id WxlDemoPlugin `
      -Version 1.0.0 -Title "WXL Demo Plugin" -Author longwang `
      -Description "Demo package" -Icon .\icon.png -OutputDir .\dist
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)][string]$PluginFile,
    [Parameter(Mandatory = $true)][string]$Id,
    [Parameter(Mandatory = $true)][string]$Version,
    [string]$Title,
    [string]$Author = $env:USERNAME,
    [string]$Description = "",
    [string]$Icon,
    [string]$IconUrl,
    [string[]]$ExtraFiles = @(),
    [string]$OutputDir = (Get-Location).Path,
    [string]$NuGetExe
)

$ErrorActionPreference = 'Stop'

function Resolve-FullPath([string]$Path) {
    $p = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Path)
    if (-not (Test-Path -LiteralPath $p)) { throw "文件不存在: $p" }
    return (Resolve-Path -LiteralPath $p).ProviderPath
}

function Get-NuGetExe {
    param([string]$Explicit)
    if ($Explicit) { return (Resolve-FullPath $Explicit) }
    $cmd = Get-Command nuget.exe -ErrorAction SilentlyContinue
    if ($cmd) { return $cmd.Source }
    $cache = Join-Path $env:LOCALAPPDATA 'QscPluginPackaging'
    $exe = Join-Path $cache 'nuget.exe'
    if (-not (Test-Path -LiteralPath $exe)) {
        New-Item -ItemType Directory -Force -Path $cache | Out-Null
        Write-Host "下载 nuget.exe -> $exe"
        Invoke-WebRequest -Uri 'https://dist.nuget.org/win-x86-commandline/latest/nuget.exe' -OutFile $exe -UseBasicParsing
    }
    return $exe
}

$pluginPath = Resolve-FullPath $PluginFile
$ext = [IO.Path]::GetExtension($pluginPath).ToLowerInvariant()
if ($ext -notin @('.qplug', '.qplugx', '.qplugx2')) {
    throw "插件扩展名必须是 .qplug / .qplugx / .qplugx2，当前: $ext"
}
if ($Id -notmatch '^[A-Za-z0-9][A-Za-z0-9._-]*$') {
    throw "Id 只能包含字母、数字、点、下划线、连字符: $Id"
}
if ($Version -notmatch '^\d+(\.\d+){1,3}(-[0-9A-Za-z.-]+)?$') {
    throw "Version 必须是 NuGet 版本格式（如 1.0.0）: $Version"
}
if (-not $Title) { $Title = $Id }

$outPath = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($OutputDir)
New-Item -ItemType Directory -Force -Path $outPath | Out-Null

$staging = Join-Path $env:TEMP ("qsys-pkg-" + [guid]::NewGuid().ToString('N'))
$content = Join-Path $staging 'content'
New-Item -ItemType Directory -Force -Path $content | Out-Null

try {
    # 1) 插件本体
    $pluginName = [IO.Path]::GetFileName($pluginPath)
    Copy-Item -LiteralPath $pluginPath -Destination (Join-Path $content $pluginName)

    # 2) 图标
    if ($Icon) {
        $iconPath = Resolve-FullPath $Icon
        Copy-Item -LiteralPath $iconPath -Destination (Join-Path $content 'icon.png')
    }

    # 3) 额外文件
    foreach ($f in $ExtraFiles) {
        if (-not $f) { continue }
        $src = Resolve-FullPath $f
        Copy-Item -LiteralPath $src -Destination (Join-Path $content ([IO.Path]::GetFileName($src)))
    }

    # 4) nuspec
    $esc = { param($s) [System.Security.SecurityElement]::Escape([string]$s) }
    $iconUrlXml = ''
    if ($IconUrl) {
        if ($IconUrl -notmatch '^https://') { Write-Warning "IconUrl 建议使用公网 https 地址: $IconUrl" }
        $iconUrlXml = "    <iconUrl>$(& $esc $IconUrl)</iconUrl>"
    }
    else {
        Write-Warning "未提供 -IconUrl；本机安装不受影响，但加入 Q-SYS Library 个人包列表时图标可能为空。"
    }

    $nuspec = @"
<?xml version="1.0"?>
<package xmlns="http://schemas.microsoft.com/packaging/2011/08/nuspec.xsd">
  <metadata>
    <id>$(& $esc $Id)</id>
    <version>$(& $esc $Version)</version>
    <title>$(& $esc $Title)</title>
    <authors>$(& $esc $Author)</authors>
    <owners>$(& $esc $Author)</owners>
$iconUrlXml
    <requireLicenseAcceptance>false</requireLicenseAcceptance>
    <description>$(& $esc $Description)</description>
    <summary>$(& $esc $Title)</summary>
    <tags>Q-SYS Plugin</tags>
  </metadata>
  <files>
    <file src="content\**\*" target="content" />
  </files>
</package>
"@
    $nuspecPath = Join-Path $staging "$Id.nuspec"
    $utf8NoBom = New-Object System.Text.UTF8Encoding($false)
    [IO.File]::WriteAllText($nuspecPath, $nuspec, $utf8NoBom)

    # 5) pack
    $nuget = Get-NuGetExe -Explicit $NuGetExe
    & $nuget pack $nuspecPath -OutputDirectory $outPath -NoPackageAnalysis
    if ($LASTEXITCODE -ne 0) { throw "nuget pack 失败，退出码 $LASTEXITCODE" }

    $nupkg = Join-Path $outPath ("{0}.{1}.nupkg" -f $Id, $Version)
    if (-not (Test-Path -LiteralPath $nupkg)) {
        $nupkg = Get-ChildItem -LiteralPath $outPath -Filter "$Id.*.nupkg" |
            Sort-Object LastWriteTime -Descending | Select-Object -First 1 -ExpandProperty FullName
    }
    if (-not $nupkg -or -not (Test-Path -LiteralPath $nupkg)) { throw "未找到生成的 .nupkg" }

    # 6) 回读校验
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $zip = [IO.Compression.ZipFile]::OpenRead($nupkg)
    try {
        $names = $zip.Entries | ForEach-Object { $_.FullName }
        $required = @("_rels/.rels", "[Content_Types].xml", "$Id.nuspec", "content/$pluginName")
        $missing = $required | Where-Object { $names -notcontains $_ }
        if ($missing) { throw ("包结构校验失败，缺少: " + ($missing -join ', ')) }
        Write-Host "`n包结构校验通过 ($($names.Count) 个条目):"
        $names | ForEach-Object { Write-Host "  $_" }
    }
    finally { $zip.Dispose() }

    [pscustomobject]@{
        Package   = (Resolve-Path -LiteralPath $nupkg).ProviderPath
        Id        = $Id
        Version   = $Version
        Plugin    = $pluginName
        SizeBytes = (Get-Item -LiteralPath $nupkg).Length
    }
}
finally {
    if (Test-Path -LiteralPath $staging) { Remove-Item -LiteralPath $staging -Recurse -Force -ErrorAction SilentlyContinue }
}
