# Q-SYS 10.5 文档知识库（全站快照）

> 来源: https://help.qsys.com/q-sys_10.5/
> 抓取时间: 2026-10-22（首批）/ 2026-12-03（UCI 与脚本文档补库）/ 2026-12-03（全站 590 页补全）/ 2026-10-10（144 页 10.5 版本补齐，代码块行号清洗）
> 用途: qplug 开发与系统集成参考

## 现状

**787 篇正文，26 个章节，合计 6.0 MB，与 10.5 站点 sitemap 的 787 个 `.htm` 内容页逐页对齐，缺口为 0**。全量清单见 **[INDEX.md](INDEX.md)**（按官方章节分组，含标题）。

> ⚠️ 体积提示：不要整目录读取。先用 **INDEX.md** 按标题定位，再打开单篇；`Schematic_Library/` 有 388 篇，逐篇读会淹没上下文。

**加工规则**（与官方原文的差异，均为保真处理）：
- MadCap 折叠面板 `div.dropDown` → H4 标题 + 正文，保留原有层级
- 支持矩阵类表格按 colspan/rowspan 展开为对齐的 Markdown 表，绿色勾选图标记为 `✓`，脚注上标保留（如 `✓4`）
- 图片改为绝对 URL（`https://help.qsys.com/...`），折叠占位图 `transparent.gif` 已剔除
- 官方标注 "Content coming soon" / "This content has moved to X" 的页面如实保留，共 9 篇极短页，不是抓取失败

## 精选导读

### 首发文件

| 文件 | 说明 | 状态 |
|------|------|------|
| [QDS_Release_Notes.md](QDS_Release_Notes.md) | QDS 10.5.0 完整发布说明（2026-09-29） | ✅ |
| [Access_Tokens.md](Access_Tokens.md) | QRWC Token 认证（Access Tokens 管理） | ✅ |
| [QRWC_NPM_Package.md](QRWC_NPM_Package.md) | @q-sys/qrwc NPM 库完整用法（apiKey 认证、Managed/Unmanaged 模式、控件读写） | ✅ |
| [Plugin_Encryption_Tool.md](Plugin_Encryption_Tool.md) | 插件加密工具（V3，10.5+） | ✅ |
| [QIO-WP-BT.md](QIO-WP-BT.md) | 蓝牙墙插硬件（蓝牙 5.4 / Auracast / PoE） | ✅ |

## UCI 全系列（Schematic_Library/）— 写 UCI 前必读

| 文件 | 说明 |
|------|------|
| [uci_supported_css_properties.md](Schematic_Library/uci_supported_css_properties.md) | **CSS 属性支持矩阵**：Graphics 29 属性 × 7 类图形、Controls 28 属性 × 8 类控件；✓=支持，数字=脚注（单边框/单圆角/QSC 专用字体样式/仅 url() 与 linear-gradient() 背景/px 与视口单位/不支持字体 fallback） |
| [uci_styles.md](Schematic_Library/uci_styles.md) | 样式系统全文：安装/保存/移除/自动更新、引用图片与自定义字体、icon font、meter/knob/fader 的 classic·filmstrip·layer 渲染、CSS 变量与 pressed 选择器 |
| [uci_class_reference.md](Schematic_Library/uci_class_reference.md) | QSC 官方 CSS 类名与用途（Teams 样式全套：buttonprimary / buttonsecondary / buttonsnapshot / icon* / text* / justify*），含示例截图 |
| [uci_variables.md](Schematic_Library/uci_variables.md) | UCI 变量的定义与用法 |
| [uci_variables_import_and_export.md](Schematic_Library/uci_variables_import_and_export.md) | UCI 变量导入导出 |
| [uci_toolbox_flexbox.md](Schematic_Library/uci_toolbox_flexbox.md) | Flexbox 布局工具箱（UCI 排版主力） |
| [uci_viewer.md](Schematic_Library/uci_viewer.md) | UCI Viewer 网页端（Status/Control） |
| [uci_viewer_app.md](Schematic_Library/uci_viewer_app.md) | UCI Viewer Windows 客户端 |
| [device_controller_script.md](Schematic_Library/device_controller_script.md) | Text Controller 组件（文本/字符串控制与脚本接口） |
| [uci_control_relink.md](Schematic_Library/uci_control_relink.md) | 控件重连（BETA） |
| [uci_control_remap.md](Schematic_Library/uci_control_remap.md) | 控件重映射（BETA） |
| [uci_update_from_bundle.md](Schematic_Library/uci_update_from_bundle.md) | 从 bundle 更新 UCI |
| [import__export_UCIs.md](Schematic_Library/import__export_UCIs.md) | UCI 导入导出 |
| [spe_uci.md](Schematic_Library/spe_uci.md) | Microsoft Teams Room (MTR) 集成（该 topic 已并入 MTR 内容） |

## 脚本（Control_Scripting/）

| 文件 | 说明 |
|------|------|
| [Q-SYS_Lua_Scoping.md](Control_Scripting/Q-SYS_Lua_Scoping.md) | Lua 作用域规则（局部/全局、脚本块间可见性） |
| [State_Trigger.md](Control_Scripting/State_Trigger.md) | State Trigger 组件用法 |
| [Code_Name_Script_Access.md](Control_Scripting/Code_Name_Script_Access.md) | Code Name + Script Access（外部访问的开关） |
| [Control_Aspects_Metadata.md](Control_Scripting/Using_Lua_in_Q-Sys/Control_Aspects_Metadata.md) | 控件元数据与 `Control.Aspects`（控件类型/属性/方法反射） |
| [Lua_Code_Examples.md](Control_Scripting/Using_Lua_in_Q-Sys/Lua_Code_Examples.md) | 常见脚本片段示例 |
| [Scripting_Solutions.md](Control_Scripting/Scripting_Solutions.md) | 典型场景解决方案 |
| [External_Lua_Modules.md](Control_Scripting/External_Lua_Modules.md) | 外部 Lua 模块加载 |
| [VSCode_Editor.md](Control_Scripting/VSCode_Editor.md) | VSCode 脚本编辑器集成 |
| [status_overview.md](Control_Scripting/status_overview.md) | Status 系统概览 |
| [Using_Lua_in_Q-Sys/ChannelGroup.md](Control_Scripting/Using_Lua_in_Q-Sys/ChannelGroup.md) | 通道组 API（官方名别名，详见 10.4 库 `Channel_Group.md`） |
| [Using_Lua_in_Q-Sys/Dante.md](Control_Scripting/Using_Lua_in_Q-Sys/Dante.md) | Dante API |
| [Using_Lua_in_Q-Sys/Directory.md](Control_Scripting/Using_Lua_in_Q-Sys/Directory.md) | dir（Directory）文件系统 API |
| [Using_Lua_in_Q-Sys/Lua_USB.md](Control_Scripting/Using_Lua_in_Q-Sys/Lua_USB.md) | USB HID 控制（37KB，按键/鼠标/读写报文） |
| [Using_Lua_in_Q-Sys/lua_web_socket.md](Control_Scripting/Using_Lua_in_Q-Sys/lua_web_socket.md) | WebSocket 客户端/服务端 |

**Lua 5.3 参考手册**（`Control_Scripting/Lua_5.3_Reference_Manual/`，Q-SYS 删减版）

| 文件 | 说明 |
|------|------|
| [1_-_Introduction.md](Control_Scripting/Lua_5.3_Reference_Manual/1_-_Introduction.md) | 1 – 引言 |
| [2_-_Basic_Concepts.md](Control_Scripting/Lua_5.3_Reference_Manual/2_-_Basic_Concepts.md) | 2 – 基本概念（值/类型/元表/GC/协程） |
| [3_-_The_Language.md](Control_Scripting/Lua_5.3_Reference_Manual/3_-_The_Language.md) | 3 – 语言全貌（37KB，语法与控制结构） |
| [8_-_Incompatibilities_with_the_Previous_Version.md](Control_Scripting/Lua_5.3_Reference_Manual/8_-_Incompatibilities_with_the_Previous_Version.md) | 8 – 与旧版本不兼容点 |
| [9_-_The_Complete_Syntax_of_Lua.md](Control_Scripting/Lua_5.3_Reference_Manual/9_-_The_Complete_Syntax_of_Lua.md) | 9 – 完整语法（EBNF） |
| [Contents-Index.md](Control_Scripting/Lua_5.3_Reference_Manual/Contents-Index.md) | 手册目录索引 |
| [Standard_Libraries/Standard_Libraries_Intro.md](Control_Scripting/Lua_5.3_Reference_Manual/Standard_Libraries/Standard_Libraries_Intro.md) | 标准库总览 |
| [Standard_Libraries/1_-_Basic_Functions.md](Control_Scripting/Lua_5.3_Reference_Manual/Standard_Libraries/1_-_Basic_Functions.md) | 1 – 基础函数（assert/error/pcall/print/type…） |
| [Standard_Libraries/2_-_Modules.md](Control_Scripting/Lua_5.3_Reference_Manual/Standard_Libraries/2_-_Modules.md) | 2 – 模块与 require |
| [Standard_Libraries/3_-_String_Manipulation.md](Control_Scripting/Lua_5.3_Reference_Manual/Standard_Libraries/3_-_String_Manipulation.md) | 3 – 字符串处理（18KB，pattern 语法） |
| [Standard_Libraries/4_-_Basic_UTF-8_Support.md](Control_Scripting/Lua_5.3_Reference_Manual/Standard_Libraries/4_-_Basic_UTF-8_Support.md) | 4 – UTF-8 支持 |
| [Standard_Libraries/5_-_Table_Manipulation.md](Control_Scripting/Lua_5.3_Reference_Manual/Standard_Libraries/5_-_Table_Manipulation.md) | 5 – 表操作 |
| [Standard_Libraries/6_-_Mathematical_Functions.md](Control_Scripting/Lua_5.3_Reference_Manual/Standard_Libraries/6_-_Mathematical_Functions.md) | 6 – 数学函数 |
| [Standard_Libraries/7_-_Operating_System_Facilities.md](Control_Scripting/Lua_5.3_Reference_Manual/Standard_Libraries/7_-_Operating_System_Facilities.md) | 7 – 系统设施（os.time/os.date/os.remove…） |

## 外部控制 API（External_Control_APIs/）

| 文件 | 说明 |
|------|------|
| [Communications_Library.md](External_Control_APIs/Communications_Library.md) | Q-SYS 通信库（TCP/UDP/串口统一接口，20KB） |
| [QRC/QRC_Commands.md](External_Control_APIs/QRC/QRC_Commands.md) | **QRC 命令表（10.5 官方全量，1702/1710/PA/CG）** |
| [QRC/QRC_Overview.md](External_Control_APIs/QRC/QRC_Overview.md) | QRC 协议总览（端口、报文格式、`\0` 结尾） |
| [ECP/ECP_Commands.md](External_Control_APIs/ECP/ECP_Commands.md) | **ECP 命令表（10.5 官方全量，`cg`/`cs`/`cc` 等）** |
| [ECP/ECP_Overview.md](External_Control_APIs/ECP/ECP_Overview.md) | ECP 协议总览（Named Control 模型） |
| [external_controls_change_groups.md](External_Control_APIs/external_controls_change_groups.md) | ECP/QRC 的 Change Group 批量订阅（官方名版本，另见 10.4 `Change_Groups.md`） |
| [QRC/PARAPI.md](External_Control_APIs/QRC/PARAPI.md) | PA Remote API（JSON-RPC 2.0 寻呼控制，20KB） |
| [QRWC/qrwc_overview.md](External_Control_APIs/QRWC/qrwc_overview.md) | QRWC 总览（WebSocket 控制） |
| [QRWC/qrwc_npm_library.md](External_Control_APIs/QRWC/qrwc_npm_library.md) | QRWC NPM 库（官方网页版） |
| [ECP/Test_External_Controls.md](External_Control_APIs/ECP/Test_External_Controls.md) | ECP 外部控制测试方法 |

## 与 qplug 开发相关的重点 ⭐

1. **V3 Plugin Encryption** — 插件加密升级到 V3，含 V3 加密插件的设计需要 QDS 10.5+
2. **QRWC Token 认证** — 外部 Web 应用通过 `apiKey` 传 token，不再暴露用户密码
3. **Timer.CallAfter in co-routine 崩溃修复** — 10.5 前在 Lua co-routine 中调 Timer.CallAfter 会崩溃，已修复
4. **.NET 10** — QDS/Administrator 运行时升级
5. **Signal Tracing** — 原理图信号追踪诊断工具
6. **Control Link Redundant Network 默认 No** — 单网系统不再误报
7. **Core 110f / TSC G2 系列停产** — 新项目选型注意
8. **QIO-WP-BT** — 新蓝牙墙插（Auracast + HFP 电话桥接）
9. **CSS 支持矩阵已可查** — 以前写 style.css 靠官方示例反推，现在 `uci_supported_css_properties.md` 直接给出逐控件支持情况；`box-shadow`、`border-*-color` 等不在表内即不支持

## 站点之外的补充（不在 help 站点内）

- [ ] Plugin Encryption Compatibility Matrix KB 文章（V1/V2/V3 兼容矩阵，QSC 支持站 KB）
- [ ] NVM-302E/302D USB AV Bridging 硬件规格（仅有产品页 `Hardware/...`，详细 bridging 说明在数据表 PDF）
- [x] 31 段演示视频（28 webm / 2 mp4 / 1 wmv，共 819 秒、全部无音轨）：已下载并按 1 fps 抽帧读图还原，成果见 `references/video-demos.md`
- [ ] 1 个 `.ai` 引脚图，仅保留站点链接
- [x] 本机插件样本：已建索引 `references/plugin-samples-index.md`（125 个文件，含签名插件结构与 `.qplugx2` 容器格式），代码文件不入库

站点内原文已全量入库：`Core_Manager/Core_Management/System_BckupRestore.md`（系统备份与还原）、`Application_Integration/NVM_Series_Application/`（NV 系列 8 篇）等均已覆盖。
