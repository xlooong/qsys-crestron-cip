# Q-SYS 插件打包脚本

把单个 `.qplug` / `.qplugx` / `.qplugx2` 打成 Q-SYS 可识别的 NuGet 包，结构与
`Documents\QSC\Q-Sys Designer\Assets\qsc-managed-plugins` 下的官方包一致。

完整背景、nuspec 字段、个人包上架流程见 `../../references/plugin-packaging.md`。

## 依赖

- PowerShell 5.1+ / 7+
- `nuget.exe`：优先用 PATH 中的；找不到会自动下载到
  `%LOCALAPPDATA%\QscPluginPackaging\nuget.exe`（约 8 MB）

## 用法

```powershell
.\New-QsysPluginPackage.ps1 `
  -PluginFile .\wxldemo.qplug `
  -Id WxlDemoPlugin `
  -Version 1.0.0 `
  -Title "WXL Demo Plugin" `
  -Author longwang `
  -Description "控制某设备的 Q-SYS 插件" `
  -Icon .\icon.png `
  -IconUrl "https://raw.githubusercontent.com/xlooong/qsys-wxl-demo/main/icon.png" `
  -ExtraFiles .\pluginhelp.htm, .\pluginstyles.css `
  -OutputDir .\dist
```

产物：

```
dist\WxlDemoPlugin.1.0.0.nupkg
```

脚本会回读 zip，确认以下条目存在：

```
_rels/.rels
[Content_Types].xml
<Id>.nuspec
content/<插件文件名>
```

## 参数说明

| 参数 | 必填 | 说明 |
|---|---|---|
| `-PluginFile` | 是 | `.qplug` / `.qplugx` / `.qplugx2` |
| `-Id` | 是 | 全局唯一，建议加个人前缀；勿与 QSC 官方包重名 |
| `-Version` | 是 | NuGet 版本，只能递增 |
| `-Title` | 否 | 显示名，缺省用 Id |
| `-Author` | 否 | 缺省当前 Windows 用户名 |
| `-Description` | 否 | 支持 Markdown |
| `-Icon` | 否 | 复制为 `content/icon.png` |
| `-IconUrl` | 否 | 公网 https 图标；上架个人包列表时建议提供 |
| `-ExtraFiles` | 否 | 帮助页、截图、CSS、字体等，复制进 `content/` 根目录 |
| `-OutputDir` | 否 | 缺省当前目录 |
| `-NuGetExe` | 否 | 指定 nuget.exe 路径 |

## 打完包之后

本机安装：

1. 解出 `content/` 里的插件文件，双击安装；或
2. 直接复制插件文件到 `Documents\QSC\Q-Sys Designer\Plugins`。

分发/更新（个人包）：

1. 把 `.nupkg` 推到支持 NuGet v3 的 feed（MyGet / Gitea），feed 必须 HTTPS、匿名可读；
2. 取 registration URL：`<RegistrationsBaseUrl>/<PackageId>/index.json`；
3. Q-SYS Library → My Library → My Packages → Add Personal Package；
4. Designer → Tools → Show Asset Installer → 安装/更新。

## 注意

- 个人包不能获得 QSC 官方 Verified 标识，也不能设置 `Is Managed`（官方限定 QSC-authored）。
- `.qplugx2` 的生成工具未公开；脚本只负责打包，不负责加密。
- 每次改插件都要同时升 `PluginInfo.Version` 与 nuspec `version`。
