# Q-SYS 插件打包与分发（个人可复现）

> 目标：搞清楚 `Documents\QSC\Q-Sys Designer\Assets\qsc-managed-plugins` 里那种“QSC 模块”是什么，以及个人如何做出同结构的包。
>
> 证据来源：本机 29 个官方/厂商 `.nupkg` 实测结构 + Q-SYS 官方文档（Q-SYS Library、Asset Installer、Accessing Plugins、Plugin Compiler、Plugin Encryption Tool）+ Q-SYS KB《How To | Installing Custom Plugins》。
> 实测日期：2026-12-03。

---

## 0. 先分清三层，不要混为一谈

| 层级 | 产物 | 谁能做 | 安装位置 / 入口 | 能否被 Q-SYS Library 识别 |
|---|---|---|---|---|
| 本地插件 | 单个 `.qplug` / `.qplugx` / `.qplugx2` | 任何人 | `Documents\QSC\Q-Sys Designer\Plugins`，双击文件也可安装 | 否 |
| 个人包（Personal Package） | `.nupkg` + NuGet v3 feed | 任何人 | Q-SYS Library → My Library → My Packages → Asset Installer | **能**（个人包） |
| 官方托管资产 | `.nupkg` + `content/` + QSC 元数据/签名 | QSC 及合作厂商 | `Assets\qsc-managed-plugins\<id>.<version>` | 能（Verified 资产） |

关键结论：

- 目录里那些文件夹不是“QSC 专用格式”，本质就是 **NuGet 包 + 解包后的 `content/`**。
- 个人可以做出**结构完全一致**的 `.nupkg`，并通过 **Personal Package** 让自己的 Designer 安装/更新。
- 但“官方托管/Verified”与 `Is Managed` 属性是 QSC 侧能力：`Is Managed` 官方明确写的是 *For QSC-authored plugins only*，个人插件无法获得 Core Manager / Reflect 的托管清单行为。
- 想进入 Q-SYS Library 官方搜索结果，需要走 QSC 合作/认证渠道，不是自己传包就能上架。

---

## 1. 解剖 `qsc-managed-plugins`

### 1.1 目录形态

本机 `qsc-managed-plugins` 下有 49 个一级目录，29 个 `.nupkg`。目录名统一为：

```
<PackageId>.<Version>
例：PJLink.3.4.0.0
    GenericDisplay.1.0.1.0
```

每个目录里通常同时有：

```
PJLink.3.4.0.0\
├─ PJLink.3.4.0.0.nupkg          # 原始 NuGet 包
├─ content\                      # 解包后的实际资产（Designer 读这里）
│  ├─ pjlink.qplug               # 插件本体（或 .qplugx / .qplugx2）
│  ├─ icon.png / logo / 截图
│  ├─ pluginhelp.htm             # F1 帮助
│  ├─ pluginstyles.css
│  └─ *.otf                      # 帮助页字体
├─ PJLink.nuspec                 # 解包出来的清单
└─ _rels\ [Content_Types].xml ...# NuGet/OPC 元数据
```

### 1.2 29 个包的实测结构一致性

对全部 29 个 `.nupkg` 逐个读 zip 条目，顶层根**全部**是这 5 类：

```
_rels/
[Content_Types].xml
<PackageId>.nuspec
content/
package/
```

`content/` 内文件出现率（29 个包）：

| 文件 | 出现数 | 是否必需 |
|---|---|---|
| 插件本体 `.qplug` / `.qplugx` / `.qplugx2` | 27/29 | **必需**（另 2 个是 CSS/样例设计类资产包） |
| `icon.png` / `logo*` | 23/29 | 建议 |
| `pluginhelp.htm` | 13/29 | 可选 |
| `pluginstyles.css` | 9/29 | 可选（帮助页样式） |

结论：**包的最小充分结构 = `content/<plugin>.qplug*` + `<id>.nuspec` + NuGet 生成的 OPC 元数据**；图标、帮助、样式都是加分项。

### 1.3 两个真实样本

`PJLink.3.4.0.0.nupkg`：

```
_rels/.rels
PJLink.nuspec
content/icon.png
content/pjlink.png
content/pjlink.qplug
content/pjlink_control.png
content/pjlink_setup.png
content/pjlink_status.png
content/pluginhelp.htm
content/pluginstyles.css
content/qrembanner.png
content/qsclogogrey_40_reduced.png
content/shaded_rows_plugin.css
content/sinkinsans-400italic.otf
content/sinkinsans-400regular.otf
content/sinkinsans-600semibold.otf
package/services/metadata/core-properties/<hash>.psmdcp
[Content_Types].xml
```

`GenericDisplay.1.0.1.0.nupkg`：

```
content/genericdisplay.qplugx2      # 加密插件
content/generic_display_controls_page_light_theme.png
content/generic_display_setup_page_light_theme.png
content/logo.png
content/pluginhelp.htm
content/pluginstyles.css
content/q-sys_hex_logo_full_color_wide_final-01_reduced_250.png
content/qrembanner.png
content/qsc_icon.png
content/shaded_rows_plugin.css
content/sinkinsans-400italic.otf
content/sinkinsans-400regular.otf
content/sinkinsans-600semibold.otf
```

注意：官方包把**加密插件**直接放进 `content/`，所以“托管包”与“加密”是两件事，不要以为 `.qplugx2` 是包格式。

### 1.4 nuspec 关键字段（QSC 实际用法）

```xml
<?xml version="1.0"?>
<package xmlns="http://schemas.microsoft.com/packaging/2011/08/nuspec.xsd">
  <metadata>
    <id>PJLink</id>
    <version>3.4.0.0</version>
    <title>PJLink</title>
    <authors>QSC</authors>
    <owners>QSC</owners>
    <projectUrl>https://pjlink.jbmia.or.jp/english/</projectUrl>
    <!-- QSC 内部伪路径：Asset Installer 在包内解析 content/ -->
    <iconUrl>http://content/icon.png</iconUrl>
    <requireLicenseAcceptance>false</requireLicenseAcceptance>
    <description>Markdown 描述 + 截图 + Release Notes</description>
    <summary>一句话简介</summary>
    <releaseNotes>{"AssetType":" QSC_PLUGIN","CodeOwner":"QSC", ...}</releaseNotes>
    <tags>PJLink</tags>
  </metadata>
</package>
```

- 官方 `releaseNotes` 里塞了一段 JSON：`AssetType`（注意有些包值前面带空格）、`Manufacturer`、`DeviceType`、`PartnerIntegration`、`IsReflectEnabled`、`SupportName` 等，供 Q-SYS Library 展示与筛选。
- **个人包不需要照抄这段 QSC 专有 JSON**；按官方 Personal Package 的最低要求写 `id / version / title / icon / iconUrl / description` 即可。
- 个人包的 `iconUrl` 必须是**公网可访问的 https 图片**；不要写 `http://content/icon.png`（那是 QSC 包内伪路径）。

### 1.5 Designer 如何识别

- 本地插件：双击 `.qplug/.qplugx/.qplugx2`，或复制到 `Documents\QSC\Q-Sys Designer\Plugins`，重开 Designer，出现在 **Schematic Elements → Plugins**。
- 托管/个人包：Designer 登录 QSC ID → **Tools → Show Asset Installer** → 安装后进入 Asset Directory（默认 `Documents\QSC\Q-Sys Designer\Assets`，本机即 `Assets\qsc-managed-plugins\<id>.<version>`）。
- **F1 帮助只有在 Asset Installer 安装的包里才可用**；手工丢进 Plugins 目录的插件，即使带了 `pluginhelp.htm` 也不会走这套帮助入口。

---

## 2. 个人复刻路线（从源码到可安装包）

### Step 1 写 `.qplug`（或先拆成 9 个 Lua 文件）

单文件规范见 `qplug-standards.md` / `qplug-structure.md`。多文件开发用 QSC 官方 **Basic Plugin Framework**（VS Code Task）：

```
controls.lua
info.lua
layout.lua
model.lua
pages.lua
plugin.lua
properties.lua
rectify_properties.lua
runtime.lua
```

`plugin.lua` 里用包含指令拼装：

```lua
--[[ #include "controls.lua" ]]
--[[ #include "properties.lua" ]]
--[[ #include "layout.lua" ]]
--[[ #include "runtime.lua" ]]
```

图片转 base64：

```lua
Logo = "--[[ #encode "logo.png" ]]"
```

- `info.lua` 的 `Id = "<guid>"` 会在编译时替换成真 GUID。
- 编译时可选 `ver_maj / ver_min / ver_fix / ver_dev / ver_none` 自增 `BuildVersion`；但 **QDS 认的是 `PluginInfo.Version`，仍需手动升**。
- 编译完成后 `.qplug` 自动复制到 `Documents/QSC/Q-Sys Designer/Plugins/<plugin name>`。

常见错误：

- `sh.exe not found` → 把 `C:\Program Files\Git\usr\bin` 加进 PATH。
- `configure your 'user.name' and 'user.email' in git` → `git config --global user.name/user.email`。

### Step 2 加密（可选）

官方兼容矩阵：

| 扩展名 | 加密版本 | 最低 QDS | 说明 |
|---|---|---|---|
| `.qplug` | 无 | 任意 | 明文 Lua |
| `.qplugx` | V1 | 所有支持版本 | 旧 RSA 格式 |
| `.qplugx2` | V2 | 9.10+ | 9.10 引入 |
| `.qplugx2` | V3 | 10.5+ | 10.5 引入，安全性更高 |

官方 Plugin Encryption Tool 的公开用法只覆盖 `.qplug → .qplugx`：

```powershell
./plugin_tool.exe encrypt "TestPlugin.qplug" "TestPlugin.qplugx"
```

- 加密后**不可再修改**，改代码必须重新加密。
- 工具版本要与目标 QDS 匹配；V3 加密插件要求 QDS 10.5+ 才能打开/部署。
- **`.qplugx2` 的生成方式官方文档未公开**：公开文档只写 `.qplugx`；但 Odd Harmonics、nnounce 等第三方开发者确实在分发 `.qplugx2`，说明存在非公开/合作方工具链。个人项目若只需保护源码，先用 `.qplugx` 或直接分发 `.qplug`；不要把“能生成 `.qplugx2`”当成默认能力。
- 社区有浏览器端 `qpenc`（locimation.github.io/qpenc），非 QSC 官方，生产环境不建议依赖。

### Step 3 组织 `content/`

```
content/
├─ <plugin>.qplug            # 必需，文件名小写、无空格
├─ icon.png                  # 建议 1:1，包图标
├─ pluginhelp.htm            # 可选，F1 帮助
├─ pluginstyles.css          # 可选，帮助页样式
├─ *.png                     # 可选，帮助页截图
└─ *.otf                     # 可选，帮助页字体
```

要点：

- 插件文件名不必等于 `PackageId`，但建议保持一致，便于排查。
- 帮助页里的图片/CSS 用**相对路径**引用同目录文件；打包后仍在同一 `content/` 下。
- 不要放 `.qsys`、测试脚本、源码仓库文件。

### Step 4 写 nuspec（个人包模板）

```xml
<?xml version="1.0"?>
<package xmlns="http://schemas.microsoft.com/packaging/2011/08/nuspec.xsd">
  <metadata>
    <id>WxlDemoPlugin</id>
    <version>1.0.0</version>
    <title>WXL Demo Plugin</title>
    <authors>longwang</authors>
    <owners>longwang</owners>
    <projectUrl>https://github.com/xlooong/qsys-wxl-demo</projectUrl>
    <iconUrl>https://raw.githubusercontent.com/.../icon.png</iconUrl>
    <requireLicenseAcceptance>false</requireLicenseAcceptance>
    <description>What it does, supported devices, requirements.</description>
    <summary>One-line summary.</summary>
    <tags>Q-SYS Plugin</tags>
  </metadata>
  <files>
    <file src="content\**\*" target="content" />
  </files>
</package>
```

- `id` 必须全局唯一，且**不要与 QSC 官方包重名**（如 `PJLink`、`GenericDisplay`）。
- `version` 只能递增；Q-SYS Library 取“用户可见的最新版本”。
- 个人包建议 `authors/owners` 写自己或团队名，别写 `QSC`。
- `description` 支持 Markdown；可放截图和 Release Notes。

### Step 5 打 `.nupkg`

```powershell
nuget pack .\WxlDemoPlugin.nuspec -OutputDirectory . -NoPackageAnalysis
```

本机实测产物条目（与 QSC 包结构一致）：

```
_rels/.rels
WxlDemoPlugin.nuspec
content/icon.png
content/wxldemo.qplug
[Content_Types].xml
package/services/metadata/core-properties/nuget.psmdcp
```

可直接用封装脚本：

```powershell
.\scripts\package-plugin\New-QsysPluginPackage.ps1 `
  -PluginFile .\wxldemo.qplug `
  -Id WxlDemoPlugin -Version 1.0.0 -Title "WXL Demo Plugin" `
  -Author longwang -Description "Demo package" `
  -Icon .\icon.png -OutputDir .\dist
```

脚本会自动：建 staging `content/` → 生成 nuspec → 调 `nuget.exe pack` → 校验 zip 顶层结构 → 输出 `.nupkg` 路径。
`nuget.exe` 不在 PATH 时会自动下载到 `%LOCALAPPDATA%\QscPluginPackaging\nuget.exe`。

### Step 6 安装 / 分发

**路线 A：本机即用（最快）**

1. 双击 `.qplug` / `.qplugx` / `.qplugx2`，确认安装。
2. 或复制到 `Documents\QSC\Q-Sys Designer\Plugins`。
3. 重开 Designer → Schematic Elements → Plugins。

**路线 B：个人包（可更新、可给别人装）**

官方要求：

- NuGet 服务器可通过 **HTTPS 公网访问**；
- 支持 **NuGet v3 API**；
- **Feed/包可匿名读取**（不能要凭据）；
- 包符合上面的 nuspec 最低字段。

已测试的托管：**MyGet、Gitea**。

操作：

1. 把 `.nupkg` 推到 NuGet v3 feed（MyGet / 自建 Gitea Package Registry）。
2. 取 registration URL：
   - 打开 `https://<feed>/api/v3/index.json`
   - 找 `@type = RegistrationsBaseUrl` 的那条
   - 拼 `<packageId>/index.json`
   - 例：`https://qsysassets.myget.org/F/bugfixing/api/v3/registration1/EugeneQsysCrossfadeRouter/index.json`
3. 浏览器先测该 URL，应返回含各版本元数据的 JSON。
4. Q-SYS Library → 登录 → **My Library → My Packages → Add Personal Package**，填 Asset Name 与 Package URL。
5. Designer 登录 QSC ID → **Tools → Show Asset Installer** → 安装/更新。
6. 包列表每天刷新；也可在包右侧菜单手动刷新。

### Step 7 更新与卸载

- 改代码 → 升 `PluginInfo.Version` 与 nuspec `version` → 重新打包 → 推 feed。
- 官方建议：安装新版本前移除通过旧 Asset Manager / 旧 Designer 安装的同名插件，避免版本冲突。
- Asset Installer 的 Installed Assets 页可卸载；Design Assets 页可看当前设计使用的版本并批量更新。

---

## 3. 个人能做到 / 做不到

| 能力 | 个人 | 说明 |
|---|---|---|
| 做出与 `qsc-managed-plugins` 同结构的 `.nupkg` | ✅ | 本机已实测，29/29 结构一致 |
| 本地安装 `.qplug/.qplugx/.qplugx2` | ✅ | 双击或丢进 Plugins 目录 |
| 通过 Personal Package 分发/更新 | ✅ | 需公网 HTTPS NuGet v3 feed，匿名可读 |
| 生成 `.qplugx`（V1） | ✅ | 官方 Plugin Encryption Tool |
| 生成 `.qplugx2`（V2/V3） | ⚠️ 未证实 | 公开文档只给 `.qplugx`；第三方厂商在发 `.qplugx2`，工具链未公开 |
| 上架 Q-SYS Library 官方 Verified 列表 | ❌ | 需 QSC 合作/认证渠道 |
| `Is Managed = Yes`（Core Manager / Reflect 托管） | ❌ | 官方限定 QSC-authored plugins |
| 使用 `http://content/...` 作为 `iconUrl` | ❌ | QSC 包内伪路径，个人包会解析失败 |

---

## 4. 常见坑

1. **把 `.nupkg` 当插件直接丢进 Plugins**：Designer 不认，必须解出 `content/` 里的插件文件，或走 Asset Installer。
2. **`content/` 缺失**：把插件放在包根目录，Asset Installer 找不到资产。
3. **`iconUrl` 不是公网 https**：Q-SYS Library 列表图标裂图；个人包不要用 `http://content/...`。
4. **feed 需要登录**：官方要求匿名可读，私有 feed 会拉取失败。
5. **版本不递增**：Q-SYS Library 只认更高版本，同版本重推不会触发更新。
6. **`id` 与官方包冲突**：如自己打包叫 `PJLink`，会与 QSC 资产撞名；加个人前缀（`Wxl...`）。
7. **F1 没帮助**：手工安装不走 Asset Installer，`pluginhelp.htm` 不会出现在 F1。
8. **`.qplugx2` 当 zip 解**：它是 JSON 外壳 + 加密载荷，首字符 `{`，`version` 字段 2/3 区分 V2/V3。
9. **V3 插件在 10.4 打不开**：设计文件含 V3 加密插件时，QDS 必须 10.5+。
10. **加密后改源码**：`.qplugx` 不可修改，必须回到 `.qplug` 改完重新加密。

---

## 5. 本机验证记录

- 目标目录：`C:\Users\longe\Documents\QSC\Q-Sys Designer\Assets\qsc-managed-plugins`
- 29 个 `.nupkg` 全部含 `_rels/`、`[Content_Types].xml`、`<id>.nuspec`、`content/`、`package/`。
- 用 `nuget.exe 8.0.0.137` 按本模板打测试包，产物条目与 QSC 包一致（见 Step 5）。
- 测试包仅用于结构验证，不含可运行插件逻辑，未安装进 Designer。
- 官方文档：
  - Q-SYS Library / Personal Packages：https://help.qsys.com/Content/Q-SYS_Library/Q-SYS_Library.htm
  - Asset Installer：https://help.qsys.com/Content/Q-SYS_Library/Asset_Installer.htm
  - Accessing Plugins / 加密矩阵：https://help.qsys.com/Content/Q-SYS_Library/Accessing_Plugins.htm
  - Plugin Compiler：https://help.qsys.com/DeveloperHelp/Content/Development_Tools/Plugin_Compiler.htm
  - Plugin Encryption Tool：https://help.qsys.com/DeveloperHelp/Content/Development_Tools/Plugin_Encryption_Tool.htm
  - 自定义插件安装 KB：https://qsys.helpjuice.com/application-notes/how-to-%7C-installing-custom-plugins-to-q-sys-designer
