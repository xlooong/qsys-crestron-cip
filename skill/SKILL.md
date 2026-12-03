---
name: qsc-qplug-dev
description: "Q-SYS qplug 插件开发技能。当用户要求创建、编辑、调试 Q-SYS Designer 插件（.qplug 文件），或涉及 wxl_personal_plug 系列插件时使用。覆盖控件定义、面板布局、属性参数、运行时 Lua 逻辑、GitHub 发布。Use when creating, editing, or debugging Q-SYS Designer plugins (.qplug), or working with the wxl_personal_plug plugin series."
---

# Q-SYS Qplug Development

## ⭐ 第一原则（所有工作必须遵循，优先级最高）

**绝对不能闭门造车瞎摸索！** 遇到问题按以下优先级查找资料：

### 第一步：豆包自己找（先自己查）
- 官方文档：help.qsys.com、Q-SYS Designer 文档
- 个人 skill：qsc-qplug-dev、crestron-csharp-dev 等
- GitHub 公开资源（Q-SYS 官方仓库、第三方示例）
- 先自己查，不依赖大模型

### 第二步：用 DeepSeek 找（如果豆包自己找不到）
- 调用 DeepSeek API 分析问题
- **一定要获取 DeepSeek 的完整回复**
- **不能丢弃 DeepSeek 的回复数据**
- 把 DeepSeek 的分析结果完整展示给用户看

### 第三步：用 AIGoCode 找（如果 DeepSeek 建议做了还是有问题）
- AIGoCode 最贵，质量也最好
- **不能丢弃 AIGoCode 的数据**
- 把 AIGoCode 的分析结果完整展示给用户看

### 核心要求
- 所有大模型的回复都不能丢弃，要完整展示给用户
- 按优先级使用：豆包 → DeepSeek → AIGoCode
- 每一步都要展示给用户看，不能自己藏着

---

## Overview

Q-SYS qplug 是 Q-SYS Designer 的 Lua 插件，单文件包含元信息、属性、控件、布局和运行时逻辑。本技能提供编写规范、控件类型参考、常见陷阱和调试经验。

## 快速参考 / Quick Reference

**编写规范与控件类型**: 读取 `references/qplug-standards.md`
- 9 文件 Plugin Compiler 框架结构
- 必需函数（GetControls/GetProperties/GetControlLayout/GetPages 等）
- Button/Knob/Text/Indicator 控件类型与引脚规则
- 布局图形类型与坐标规范
- 实践验证的常见陷阱表

**DeveloperHelp 官方文档知识库**: 读取 `references/developer-help/README.md`
- Getting_Started/ - Core OS 环境、Script vs Plugin、Building a Plugin
- Standards_Definitions/ - Style Guide、Reserved Control Names、Reserved Functions（27页完整）
- Development_Tools/ - Plugin Compiler、Plugin Encryption Tool
- Code_Examples/ - Basic Framework、Dynamic Pages、Hex Data、TCP/UDP/Serial/SSH/HTTP/JSON/XML/Telnet
- Recommended_Practices/ - TCP/UDP/Serial 最佳实践、Lua Scopes、Pcall、Plugin Debug
- Community/ - Locimation/GitHub/QSC官方社区项目学习笔记

**Schematic 组件库参考（开发最常用）**: 读取 `references/q-sys-10.4-docs/Schematic_Library/`（62 页完整，README 内有清单）
- 脚本组件: Control_Script / Text_Controller / Block_Controller
- 控制组件: Command_Buttons / Custom_Controls / Control_Router / Control_Delay / When / Selector / Sequencer / Flip_Flop / Value_Stepper / Press_and_Hold / Date_Time / Event_Log / LFO / PIN_Pad / Call_Sync / USB_Router / UCI 控制器等
- 音频组件: Gain / Gain_Ramp / Delay / Crossover / Crossfader / Room_Combiner / Router / System_Mute / Audio_File_Recorder / AEC / VAD
- 视频组件: AV_Stream_Router / Camera_Router / Mediacast_Router / NVM_Proxy / VisionSuite
- 布局组件: Channel_Group / Container / Popup_Button / Signal_Snakes
- 每个文件含组件说明/输入输出引脚/属性/Controls/Control Pins 表/Note-Tip 要点

**Designer 软件参考**: 读取 `references/q-sys-10.4-docs/Designer/`（19 页）
- 安装/上手/Emulate 模式/原理图使用/连接布线/图形工具/快捷键/属性面板/查找替换

**CSS/UCI 样式开发**: 读取 `references/q-sys-10.5-docs/Schematic_Library/`（10.5 官方全文，优先）+ `references/css-uci/`
- `uci_supported_css_properties.md` — **属性支持矩阵，写 style.css 前先查这张表，不要靠猜**
- `uci_styles.md` — UCI 样式系统完整指南（filmstrip/layer渲染、动态CSS类、按钮pressed选择器、CSS变量、@import）
- `uci_class_reference.md` — QSC 官方 CSS 类名与用途
- `CSS_Class_Reference.md` / `UCI_Styles.md`（`css-uci/`）— 10.4 期整理版，作补充

**插件打包与分发（做“QSC 模块”那种包）**: 读取 `references/plugin-packaging.md`
- `qsc-managed-plugins` 的本质：`<id>.<version>\` 目录 + `.nupkg` + 解包后的 `content/`
- 包最小结构：`content/<plugin>.qplug*` + `<id>.nuspec` + NuGet OPC 元数据；图标/`pluginhelp.htm`/`pluginstyles.css` 可选
- 个人路线：`.qplug` →（可选加密 `.qplugx`）→ `content/` → `nuget pack` → 本机 Plugins 目录，或推 NuGet v3 feed 后在 Q-SYS Library 加 Personal Package
- 边界：个人包能装能更新，但不能进官方 Verified 列表，也不能设 `Is Managed`（QSC-authored only）
- 一键打包：`scripts/package-plugin/New-QsysPluginPackage.ps1`

**外部访问权（交付门禁，必读）**: 读取 `references/external-access.md`
- 插件拖进设计后**默认是黑盒**，必须开 Code Name + Script Access 才能被外部访问
- QRC 1710 列全量组件/控件（报文必须 `\0` 结尾）、ECP 1702 逐条 `cg` 验 Named Control
- 没开的后果、验证命令、交付前 8 条门禁清单

**Hardware 硬件参考**: 读取 `references/q-sys-10.4-docs/Hardware/`
- `Processing/Core_Processors.md` — 14款Core处理器对比（网络I/O/板载I/O/Dante/AEC/VoIP/GPIO/RS232）
- `IO_Expanders/QIO-S4.md` — RS485接线（半双工: RTS=A+, TX=B-）
- `IO_Expanders/` — QIO系列扩展器（GPIO/IR/继电器/音频/24f/ML24i）
- `Control_IO/` — TSC 系列触摸屏（G2/G3）
- `Video/` — NC/NV/NVM/VSA 视频设备
- `Audio_Network_Amps/` — CX-Q/CXD-Q/MPA-Q/SPA-Qf 网络功放
- `Page_Stations/` — 寻呼站

**Q-SYS 10.5 文档库（全站 787 篇，sitemap 零缺口）**: 读取 `references/q-sys-10.5-docs/`
- **先查 `INDEX.md`**（按 26 个官方章节分组、含标题）定位到单篇再打开；**禁止整目录读取**，`Schematic_Library/` 一个目录就有 388 篇
- **组件页命名已变**：10.5 普遍改成全小写下划线，`Gain`→`gain`、`Router`→`router_with_output`、`LFO`→`control_lfo`、`Audio_File_Recorder`→`audio_file_recorder2`、`Control_Script`→`control_script_2`；按旧驼峰名找不到时用 INDEX.md 反查
- `QDS_Release_Notes.md` — 10.5.0 完整发布说明（V3插件加密、QRWC Token认证、Timer.CallAfter co-routine修复、Signal Tracing、Core 110f/TSC G2停产等）
- `Access_Tokens.md` — QRWC Token 认证管理（创建/撤销/角色权限，最多100个token）
- `Schematic_Library/` — **UCI 全系列 14 页（10.5 全量）**，写 UCI 前必读：
  - `uci_supported_css_properties.md` — **CSS 属性/选择器支持矩阵（Graphics 29 属性 × 7 图形、Controls 28 属性 × 8 控件，含 6 条脚注）**，属性能不能用只认这张表
  - `uci_styles.md` — 样式系统全文（安装/更新/引用图片与字体/icon font/filmstrip+layer 渲染 meter-knob-fader/CSS 变量）
  - `uci_class_reference.md` — QSC 官方 CSS 类名与用途（Teams 样式全套，含示例截图）
  - `uci_variables.md` / `uci_variables_import_and_export.md` — UCI 变量与导入导出
  - `uci_toolbox_flexbox.md` — Flexbox 布局工具箱用法
  - `uci_viewer.md` / `uci_viewer_app.md` — UCI Viewer（Web / Windows 客户端）
  - `device_controller_script.md` — Text Controller（文本/字符串控制器）
  - `uci_control_relink.md` / `uci_control_remap.md` / `uci_update_from_bundle.md` / `import__export_UCIs.md` / `spe_uci.md` — 控件重连/重映射、从 bundle 更新、UCI 导入导出、MTR 集成
- `Control_Scripting/` — **Lua 脚本全量（10.5）**：
  - `Q-SYS_Lua_Scoping.md` — 作用域规则（局部/全局、脚本块间可见性）
  - `State_Trigger.md` — State Trigger 组件
  - `Control_Aspects_Metadata.md` — 控件元数据与 `Control.Aspects` 反射
  - `Lua_Code_Examples.md` / `Scripting_Solutions.md` / `External_Lua_Modules.md` / `VSCode_Editor.md`
  - `Using_Lua_in_Q-Sys/` — Dante / Directory(dir) / Lua_USB(HID) / lua_web_socket / ChannelGroup
  - `Lua_5.3_Reference_Manual/` — Lua 5.3 参考手册（Q-SYS 删减版，1–3、8–9 章 + 标准库 1–7 章）
- `External_Control_APIs/` — 11 篇：`QRC/QRC_Commands.md`（10.5 官方命令表，含 `PA`/`CG` 全量）、`QRC/QRC_Overview.md`、`ECP/ECP_Commands.md`、`ECP/ECP_Overview.md`、`ECP/Test_External_Controls.md`、`external_controls_change_groups.md`、`Communications_Library.md`、`QRC/PARAPI.md`、`QRWC/`
- 其余章节同样已入库：`Hardware/` 71 篇、`Control_Scripting/` 62 篇、`Reflect/` 47 篇、`Application_Integration/` 34 篇、`Core_Manager/` 28 篇、`Q-Sys_Designer/` 18 篇、`RoomSuite-CollaborationBar/` 17 篇、`Networking/` 12 篇、`VisionSuite/` 11 篇、`Administrator/` 10 篇，按需经 INDEX.md 取用
- 根目录另有 `Plugin_Encryption_Tool.md`、`QRWC_NPM_Package.md`、`Access_Tokens.md`、`QIO-WP-BT.md` 等 10.5 新增单页

## 建工程与 UCI：qsys-designer-mcp（本机已装）

需要在 Designer 里从零搭 `.qsys`、批量改组件/连线、或生成多页 UCI 时，用 MCP 比手点快得多。插件侧它只有 `new_plugin` 一个脚手架（TCP 设备驱动模板，直接落到 `Documents\QSC\Q-Sys Designer\Plugins`，同名不覆盖），复杂 `.qplug` 仍按本 skill 手写与校验。

- **`.qplug` → `.qsys` 不是全自动**：spec 不支持 plugins，`build_design` 无法放置第三方插件，必须在 Designer 里手工拖入组件；`new_plugin` 只生成骨架，不写进 `.qsys`
- 需要“全自动进 `.qsys`”的房间/控制逻辑，改用 spec 支持的 **Text Controller**：`"class": "device_controller_script"` + `text_controller: {controls: [...], lua_file: "x.lua"}`（范例 `examples/designer-mcp/boardroom_room_mode.lua`）；设备驱动类逻辑才留在 `.qplug`
- 入口：`qsys-designer-mcp.exe`，已注册在 VS Code `%APPDATA%\Code\User\mcp.json` 的 `qsys-designer`，23 个工具
- **必须钉 `QSYS_DESIGNER_DIR=...\Q-SYS Designer 10.3`**：10.5 是 .NET 10，helper 是 net8，反射直接崩
- 流程：`probe_components`（查引脚/控件名）→ `build_design`（spec 建图）→ `read_design` + `check_design` → `unconfirmed_values` 非空则 `calibrate_values` → `lua_check` → `emulate_design` → `qrc_*` 验控制 → `stop_emulation`
- UCI 硬限制：`page` 元素不支持、翻页按钮会被静默丢弃；多页 UCI 左侧有 210–230 px 页菜单浮层，内容从 **x=252** 起；`count` 数组控件不支持；`style:"Text"` 默认灰底，用页面底色填 `color`
- 静态检查走接线图：mixer 视为全通，拉低交叉点不算断开，mix-minus 必须拆两个混音器
- 跑了 `emulate_design` 前先关掉 Designer；未保存窗口会让 `close_design` 卡 30 s
- **先用 `probe_components(classes=[{"class":"gain"}])` 查真实控件名**，`classes` 是对象数组不是字符串数组；控件 id 常与显示名不同（如 `frequency` vs `Frequency`）
- 完整工具签名/返回、spec 全字段、四条工作流、四个可套用案例：`references/designer-mcp.md` + `examples/designer-mcp/README.md`

## 工作流 / Workflow

0. **整份工程 / UCI（可选）**: 用 `build_design` 按 spec 生成 `.qsys` 与多页 UCI → `check_design` 过静态检查 → 再做下面的插件
0b. **插件进工程**: `new_plugin` 只生成 `.qplug` 骨架；`build_design` 放不进第三方插件，需在 Designer 手工拖入（或把逻辑改成 Text Controller 写进 spec）→ 重新 `read_design` 确认组件与 Script Access
1. **需求整理**: 先列出输入/输出引脚、属性参数、面板页面、行为逻辑，与用户确认
2. **编写 qplug**: 单文件结构，按 PluginInfo → GetProperties → RectifyProperties → GetPages → GetControls → GetControlLayout → 运行时 顺序
3. **归档**: 复制到 `C:\Users\<user>\Documents\QSC\Q-Sys Designer\Plugins\`
4. **测试**: Q-SYS Designer 中拖入组件，检查引脚、面板、运行时日志
5. **外部访问（若需对接中控/第三方）**: 组件块开 Code Name + Script Access → **重新部署** → 1710 验证组件可见、1702 验 Named Control（见 `references/external-access.md`）
6. **发布**: 每个模块独立 GitHub 仓库（命名 `qsys-<kebab-case>`，如 `qsys-crestron-cip`），用户 `xlooong`，中英文双语 README；需要像 `qsc-managed-plugins` 那样安装/更新时，按 `references/plugin-packaging.md` 打成 `.nupkg`（`scripts/package-plugin/New-QsysPluginPackage.ps1`），走本地 Plugins 目录或 NuGet v3 feed + Q-SYS Library Personal Package

## 关键规则 / Critical Rules (必须遵守)

- **创建新插件时必须生成唯一 `PluginInfo.Id`**，用 `[guid]::NewGuid().ToString()` (PowerShell) 生成，禁止复制粘贴旧插件的 Id；Id 一旦确定后续版本永远不改，只升 Version
- **每次修改插件内容必须同步升级 `PluginInfo.Version` 版本号**（如 1.0.0→1.0.1 或 1.1.0），Q-SYS Designer 靠版本号判断组件是否需要更新；版本号不升会导致设计文件里的旧组件无法检测到更新，甚至出现"提示更新到更低版本"的异常
- `ButtonType="Trigger"` 的 EventHandler 中 `c.Boolean` 为 false，必须无条件执行
- Knob 必须设 `ControlUnit="Integer"` 才生成外部引脚
- `ButtonStyle` 只影响面板外观，不影响引脚类型
- 修改 `*_count` 属性后必须删除并重新拖入组件
- 面板所有框留足边距，宁大勿小
- 每个插件底部必须有 Notes 中英文说明
- 面板文字全英文，Notes 中英文双语
- 看门狗用 `os.time()`，不要用 `os.clock()`
- **交付给外部系统（QRC/ECP）用时，必须在 Designer 里给组件块开 Code Name + Script Access 并重新部署** —— 没开就是黑盒：1710 列不出来、1702 回 `bad_id`。详见 `references/external-access.md`；**写完插件不等于交付完成**

## 视频里才有的操作要点（文档没写）

- **Block Controller 调具名控件**：块文本是 `trigger named control X` / `set control X Value to N`，控件名从 palette 自动带出；监听具名组件要组件先命名且 `Script Access = Yes`，块为 `on named component X <event> change`；链式延时把 `then after time (s)` 拖进 `after time (s)` 的 `do` 里。
- **UCI 变量换图标**：值填 **Material Icons 名**（`file:dl/default`、`laptop`、`videocam`、`desktop_mac`、`settings_input_hdmi`、`satellite`、`browser`），不是图片路径。
- **CSS 状态选择器**：`.Class>:value(1){…}`；`font-size` / `border-radius` 可不带单位；`url()` 相对 CSS 文件；样式包要在 Tools → Manage UCI Styles 里 Install，再在 UCI 属性选 Style、控件填 CSS Class Name。
- **Relink vs Remap**：单控件断链用 UCI Relink（选组件→选控件→Relink）；整页/批量用 Remap UCI Controls (BETA)；换组件类型时 `Remap Matching Controls` 会丢弃非同名控件。
- **全部 31 段视频的逐段还原**见 `references/video-demos.md`（含来源页、时长、操作序列）。

## 资源 / Resources

- `references/qplug-standards.md` — 完整编写规范与陷阱表
- `references/external-access.md` — 插件→QRC(1710)/ECP(1702) 的交付门禁、验证命令与清单
- `references/pitfalls.md` — 22 个真实踩坑记录
- `scripts/validate_qplug.py` — 校验脚本，单文件 `python validate_qplug.py x.qplug`，批量 `--dir`（会扫同目录查 Id 冲突）；只把致命项判 error，规范建议项判 warning
- `scripts/doc-sync/` — 文档库重建、插件扫描、视频抽帧的生成脚本（可复现，不参与校验），用法见其 `README.md`
- `references/wxl-conventions.md` — wxl_personal_plug 插件清单与GitHub仓库映射
- `references/css-uci/` — CSS/UCI 样式开发知识库
- `references/q-sys-10.4-docs/` — Q-SYS 10.4 全站文档知识库（Control_Scripting 34页 + External_Control 5页 + Schematic_Library 65页 + Hardware 24+产品 + CSS/UCI）
- `references/q-sys-10.5-docs/` — **Q-SYS 10.5 全站文档（787 篇 / 26 章，与官方 sitemap 逐页对齐、0 缺口）**，含 `INDEX.md` 总索引
- `references/developer-help/` — DeveloperHelp 知识库（Getting_Started + Standards_Definitions + Code_Examples + Recommended_Practices + Books + Community）
- `references/video-demos.md` — **31 段官方演示视频逐段还原**（全静音录屏，按 1 fps 抽帧读图整理）：Block Controller 具名控件/具名组件、UCI 变量换图标与换肤、CSS 样式包制作与挂载、UCI Relink/Remap 全流程、可分合会议室、Flexbox 动态按钮
- `references/designer-mcp.md` — **qsys-designer-mcp 使用手册**：23 个工具、spec 字段、UCI 生成硬限制、10.3 版本钉法、三个运行时坑、静态检查语义
- `examples/designer-mcp/` — **上游可直接套用的案例**（含 `README.md` 逐案说明与实测结果）：`boardroom.json`（30 组件/51 线/41 元素 UCI，实测 build 45,902 B）、`boardroom_room_mode.lua`（Text Controller 状态机）、`boardroom_runtime_test.py`（QRC 运行时测试）、`showcase-prompt.md`（约 220 组件大工程 brief）
- `scripts/designer-mcp/` — MCP 示例脚本与两份可直接改的 spec（最小会议室 / 5 页 UCI 董事长会议室），用法见其 `README.md`
- `references/video-frames/` — 上述视频的 **90 张关键步骤截图**（`<视频名>/<秒数>s.jpg`），索引见其 `README.md`；回忆界面细节时先看图再看文字
- `references/plugin-samples-index.md` — **本机 125 个 QPlug 样本索引**（28 个官方签名插件 + 59 个厂商库 + 38 个在用），含官方签名插件结构模板与 `.qplugx2` 容器格式
- `references/plugin-packaging.md` — **插件打包与分发**：29 个官方 `.nupkg` 实测结构、nuspec 字段、`.qplugx` 加密、个人 NuGet v3 feed + Q-SYS Library Personal Package 全流程、个人能做到/做不到的边界
- `scripts/package-plugin/` — `New-QsysPluginPackage.ps1` 一键打 `.nupkg`（自动生成 nuspec、下载 nuget.exe、回读校验），用法见其 `README.md`

## 覆盖边界 / What Is NOT Collected

站点文本与站点内演示视频均已收全，以下为**明确未入库**的资源，遇到时按此处理，不要以为漏抓：

| 资源 | 现状 | 需要时怎么办 |
|---|---|---|
| 1 个 `.ai` 引脚图（UCI Toolbox Flexbox） | 仅页面链接，未下载 | 需要矢量图时从页面直接下 |
| 本机插件样本 | **已建索引**，文件不入库 | 查 `references/plugin-samples-index.md`，按路径打开原文件 |
| QSC 支持站 KB、GitHub 官方示例仓库、硬件数据表 PDF | 站外，未抓 | 先 GitHub / KB 检索，再按第一原则降级问大模型 |
| 10.4 文档库 | 仅 159/768 页（历史差异参考） | 已被 10.5 全站覆盖，除查旧版行为外不用补 |

细则与统计口径见 `references/coverage-notes.md`。

- 官方文档: https://help.qsys.com/DeveloperHelp/
- Plugin Compiler: https://help.qsys.com/DeveloperHelp/#Development_Tools/Plugin_Compiler.htm
