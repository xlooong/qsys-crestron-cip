# qsys-designer-mcp 实战手册

> 上游：`nerif-tafu/qsys-designer-mcp`（MIT，非 QSC 官方；通过反射调用本机 Designer 的 .NET 程序集）
> 本机验证：2026-12-03，v0.1.0（commit `3edf6a3`），23 个工具握手通过
> 适用：无头生成 `.qsys`、批量改设计、生成多页 UCI、静态信号流检查、仿真 + QRC 读写
> 不适用：完整 `.qplug` 业务逻辑（`new_plugin` 只出 TCP 骨架）；把插件自动放进 `.qsys`（spec 不支持 plugins）

**取证顺序（第一原则）**：官方 README / `examples/` / 源码 docstring → 本机实测调用 → 才考虑问大模型。本文所有参数与返回结构均来自源码与本机真实调用，不是猜的。

---

## 0. 能力边界（先看这张表）

| 任务 | 支持 | 入口 |
|---|---|---|
| 从零生成 `.qsys` | ✅ 约 1 秒，无 Designer 窗口 | `build_design` |
| 读任意 `.qsys`（含别人做的） | ✅ 组件/属性/初值/引脚/连线/UCI | `read_design` |
| 查组件类、引脚号/名、控件名 | ✅ 不用猜 | `probe_components` |
| 静态查信号流 | ✅ 走真实接线图 | `check_design` |
| 多页原理图 / 多页 UCI | ✅（UCI 有硬限制，见 §4） | spec `pages` / `ucis` |
| Text Controller + Lua | ✅ 可写进 spec | `class: "device_controller_script"` |
| 起仿真、读写控件、验 Lua | ✅ 无音频 | `emulate_design` + `qrc_*` |
| 修正存储值的 taper | ✅ 需仿真 | `calibrate_values` |
| 生成 `.qplug` | ⚠️ 只出 TCP 驱动骨架 | `new_plugin` |
| 插件自动放进 `.qsys` | ❌ 官方明确不支持 | 手工拖入 |
| Snapshots / Named Controls / Signal Name 块 | ❌ 不在 spec | Designer 手工 |
| 生成 `.qplugx2` | ❌ 加密容器 | 不可能 |

---

## 1. 安装与注册

### 1.1 前置

- Windows 10/11
- Q-SYS Designer 9.x 或 10.x，正常安装
- Python 3.11+ 或 `uv`

### 1.2 三种安装方式（任选）

```powershell
# 临时运行，不落盘
uvx --from git+https://github.com/nerif-tafu/qsys-designer-mcp qsys-designer-mcp

# 常驻（本机用的这种）
uv tool install git+https://github.com/nerif-tafu/qsys-designer-mcp
# 可执行文件：%USERPROFILE%\.local\bin\qsys-designer-mcp.exe

# pip
pip install git+https://github.com/nerif-tafu/qsys-designer-mcp
```

Claude Code 一行注册：

```powershell
claude mcp add qsys -- uvx --from git+https://github.com/nerif-tafu/qsys-designer-mcp qsys-designer-mcp
```

VS Code / Cursor 用 `mcp.json`（本机在 `%APPDATA%\Code\User\mcp.json`）：

```json
{
  "servers": {
    "qsys-designer": {
      "type": "stdio",
      "command": "C:\\Users\\longe\\.local\\bin\\qsys-designer-mcp.exe",
      "args": [],
      "env": { "QSYS_DESIGNER_DIR": "C:\\Program Files\\QSC\\Q-SYS Designer 10.3" }
    }
  }
}
```

### 1.3 环境变量全表

| 变量 | 作用 | 本机值 / 默认 |
|---|---|---|
| `QSYS_DESIGNER_DIR` | 指定 Designer 安装目录，跳过自动挑版本 | **必设** `C:\Program Files\QSC\Q-SYS Designer 10.3` |
| `QSYS_QRC_HOST` / `QSYS_QRC_PORT` | QRC 地址 | 默认 `127.0.0.1:1710`（Designer 仿真） |
| `QSYS_QRC_USER` / `QSYS_QRC_PASSWORD` | Core 开了访问控制时用 | 空 |
| `QSYS_MCP_CACHE` | helper、measured positions、test copies | 默认 `%LOCALAPPDATA%\qsys-designer-mcp` |

**为什么必须钉 10.3**：helper 按 net8 编译，10.5 是 .NET 10，反射加载会报
`Could not load file or assembly 'System.Runtime.Serialization.Formatters, Version=10.0.0.0'`。
不钉环境变量时默认挑最新版 → 整个 MCP 直接不可用。

### 1.4 最小验证

```powershell
$env:PYTHONIOENCODING = "utf-8"
$env:QSYS_DESIGNER_DIR = "C:\Program Files\QSC\Q-SYS Designer 10.3"
python scripts\designer-mcp\step0_probe.py
```

期望看到：`designer_version 10.3.0.0`、`default_core Core 8 Flex`、23 个工具可选。
本机 `designer_versions` 实测返回：

```json
{
  "installed": [
    {"version": "10.5.2.0", "folder": "...\\Q-SYS Designer 10.5", "runtime": ".NET"},
    {"version": "10.3.0.0", "folder": "...\\Q-SYS Designer 10.3", "runtime": ".NET"},
    {"version": "9.13.0.0", "folder": "...\\Q-SYS Designer 9.13", "runtime": ".NET Framework"}
  ],
  "designer_version": "10.3.0.0",
  "default_core": "Core 8 Flex",
  "core_models": ["CoreMixer", "Core110f", "Core510i", "..."],
  "inventory_types": ["Aes67Receiver", "Aes67Transmitter", "..."]
}
```

---

## 2. 工具：精确参数与返回

> 下面签名来自 `qsys_mcp/server.py` 的 `@tool` 函数，返回结构来自本机真实调用。

### 2.1 学习 / 探测

**`designer_versions(version=None)`**
列出已装版本；`version="10.3"` 时附带该版本的 Core 型号与 inventory 类型。
返回：`installed[] / designer_version / default_core / core_models[] / inventory_types[]`。

**`probe_components(classes=None, core_model=None, usb_sound_cards=None, inventory=None, include_placeables=False, include_controls=True, designer_version=None)`**

`classes` 必须是**对象数组**，不是字符串数组：

```json
{"classes": [{"class": "gain"}], "designer_version": "10.3"}
```

本机实测返回（`gain`）：

```json
{
  "class": "gain",
  "properties": {"max_gain": "20", "min_gain": "-100", "multi_channel_type": "1", "multi_channel_count": "8"},
  "pins": [{"dir": "in", "index": 1, "name": "Input"},
           {"dir": "out", "index": 1, "name": "Output"}],
  "controls": [{"id": "bypass", "name": "Bypass", "type": "Boolean", "style": "Button", "min": 0.0, "max": 1.0},
               {"id": "mute", "name": "Mute", "type": "Boolean", "style": "Button", "min": 0.0, "max": 1.0},
               {"id": "gain", "name": "Gain", "type": "Float", "style": "Knob", "min": -100.0, "max": 20.0}]
}
```

用法要点：

- 类名写错会返回错误——这是安全的“试名字”方式
- `include_placeables=true` 才列出 `Flex In` / `USB Sound Card 1 In` 这些 Core I/O
- `inventory=[{"type":"SoftDanteInput","set":{"ChannelCount":"Dn16"}}]` 可查库存件属性（属性名要先空 `set` 探一次，`SoftDanteInput` 没有 `Count`）

### 2.2 构建 / 读回 / 检查

**`build_design(spec, path, overwrite=False, designer_version=None, spec_dir=None)`**

- `spec` 是**内联 JSON 对象**，不是文件路径
- `path` 是输出 `.qsys`；默认**拒绝覆盖**，只有明确要覆盖才传 `overwrite=True`
- `spec_dir` 是 `lua_file` 相对路径的基准目录
- 返回含 `components / wires / bytes / designer_version / unconfirmed_values / warnings`
- `unconfirmed_values` 里的项表示 taper 是假设值，必须 `calibrate_values` 或仿真后 QRC 核对

**`read_design(path, components=None, sections=None)`**

`sections` 可选：`properties / values / pins / wires / ucis`。大工程只取需要的段。
本机实测顶层键：

```
path, bytes, designer, saved_by, core, usb_slots, inventory, pages,
component_count, components[], wire_count, wires[], ucis[]
```

组件项含 `name / class / label / page / script_access / x / y`，按 `sections` 追加 `properties / values / pins`。

**`check_design(path, paths=None, allow_unconnected=None)`**

返回：

```json
{
  "passed": 2, "failed": 1,
  "results": [
    {"check": "component names unique", "pass": true, "detail": "9 names"},
    {"check": "no unexpected unconnected pins", "pass": false,
     "detail": ["MIC_IN.out.3 (Channel 3)", "..."]},
    {"check": "every stored value has a position", "pass": true, "detail": "ok"}
  ]
}
```

`paths` 断言：

```json
{"from": "FLEX_IN.out.3", "to": "USB_TX_CONF", "expect": false, "via": ["AEC_01"]}
```

`allow_unconnected` 用来放过多通道组件的空余引脚（`["MIC_IN.out.3", "SPK_OUT.in.2", ...]`），否则 8 通道只接 2 路会被判 FAIL——这是**误报**，不是设计错。

**`lua_check(code)`**
返回 `{"ok": true, "warnings": [...]}` 或 `{"ok": false, "error": "..."}`。
只做语法与轻量 lint（隐式全局、`while true` 无 Timer、`os.execute`），不检查 Q-SYS API 是否存在。

### 2.3 Designer 进程 / 仿真

| 工具 | 签名 | 要点 |
|---|---|---|
| `designer_status()` | — | 进程、当前设计、是否仿真中 |
| `open_design(path, discard_changes=False)` | 打开文件 | 会先关掉已开的设计；有未保存改动则失败 |
| `emulate_design(path, test_copy=True, discard_changes=False)` | 起仿真 | `test_copy=True` 复制到缓存并把所有块 `Script Access=All`；原文件不动 |
| `stop_emulation()` | 停仿真 | 停止也算一次“改动”，Designer 会记录运行值 |
| `close_design(discard_changes=False)` | 关所有 Designer | 未保存时会卡 30 s，见 §7 |
| `list_dialogs()` / `dialog_button(button)` | 处理弹窗 | 按钮名 `OK` / `Yes` / `Cancel` / `Don't Save` |
| `screenshot()` | 截图 | 图片会发给模型，涉密设计不要用 |

### 2.4 QRC（运行时）

| 工具 | 签名 | 说明 |
|---|---|---|
| `qrc_status()` | — | `State=Active`、`DesignName`、`Platform` |
| `qrc_list_components()` | — | 只列 `Script Access = External/All` 的组件 |
| `qrc_get_controls(component, controls=None)` | 读控件 | 不传 `controls` 返回全部 |
| `qrc_set_control(component, control, value, ramp=None)` | 写控件 | `ramp` 秒；对真机是**改生产系统** |
| `qrc_named_controls(names)` | 按名读 | Named Controls |
| `qrc_set_named_control(name, value, ramp=None)` | 按名写 | 同上 |
| `qrc_watch(component, controls, seconds=3.0, interval=0.25)` | 连续采样 | 验 ramp、状态机时序 |

`qrc_get_controls` 的返回项含 `Name / Value / String / Legend / Strings`；数组控件用 `Strings` 看全量历史（如 `log_history`）。

### 2.5 标定 / 插件

- `calibrate_values(path, discard_changes=False)`：逐个把存储值设到引擎、读回 position、改文件、重启复验；只改 position，不改 value；会报告联动控件。
- `new_plugin(name, category="Custom", author="", description="")`：在 `Documents\QSC\Q-Sys Designer\Plugins` 生成 TCP 驱动模板，同名报错不覆盖，自动 UUID + `Version 0.1.0`。

### 2.6 资源与 prompt

| 类型 | URI / 名称 | 用途 |
|---|---|---|
| resource | `qsys://spec-format` | spec 全字段（同 §3） |
| resource | `qsys://lua-api` | Q-SYS Lua API 速查 |
| resource | `qsys://design-guide` | 信号流/增益结构/评审清单 |
| prompt | `review_design` | 按评审清单审一份设计 |

客户端调用：`resources/read {"uri":"qsys://spec-format"}`；`prompts/get {"name":"review_design","arguments":{"path":"..."}}`。

---

## 3. spec 全字段

```json
{
  "core": {"model": "Core 110f", "name": "Core-1"},
  "usb_sound_cards": 1,
  "inventory": [{"type": "SoftDanteInput", "name": "Stage-Dante", "set": {"ChannelCount": "Dn16"}}],
  "pages": ["Audio", "Control"],
  "components": [],
  "wires": [],
  "ucis": []
}
```

### 3.1 `core` / `usb_sound_cards` / `inventory`

- `core.model`：来自 `designer_versions.core_models`，空格和大小写不敏感；默认 Core 8 Flex
- `usb_sound_cards`：USB 声卡槽数，每槽 2 in / 2 out，生成 `USB Sound Card N In/Out`
- `inventory[].set`：库存件公共属性；属性名因类型而异（`SoftDanteInput` 是 `ChannelCount: "Dn16"`，没有 `Count`），先空 `set` 探测再填

### 3.2 `components[]`

| 字段 | 必填 | 说明 |
|---|---|---|
| `name` | ✅ | 唯一，成为 Code Name；字母开头，只含字母数字 `_` `-` |
| `class` | 二选一 | 组件类名，如 `gain` / `mixer` / `acoustic_echo_canceler_simd` / `device_controller_script` |
| `inventory` | 二选一 | `"Flex In"` / `"USB Sound Card 1 Out"` / `"HID Conferencing"` / `{"item":"Stage-Dante","placeable":"..."}` |
| `page` | — | 必须在 `pages` 里；**连线不能跨页** |
| `x`, `y` | — | 原理图坐标，按信号流从左到右，约 200 px 间距 |
| `label` | — | 块标签，默认 `name` |
| `properties` | — | 设计期属性，按 Code Name 设；依赖引脚数量的属性必须先设 |
| `script_access` | — | `None`（默认）/ `Script` / `External` / `All`；按最小权限 |
| `values` | — | 存储初值 `{"gain":-6,"mute":true}`；或 `{"value":v,"position":p}` |
| `text_controller` | — | 仅 `device_controller_script`：`{"controls":[...],"lua":"..."}` 或 `"lua_file":"x.lua"` |

### 3.3 存储值与 position（最容易翻车）

引擎启动时套用的是归一化 **position 0..1**，不是 value。builder 取值顺序：

1. 显式 `position`
2. `calibrate_values` 的测量缓存
3. 规则：布尔/整数精确；增益、Flex preamp/sensitivity、滤波器频率、动态比、limiter 阈值、mixer 交叉点 −6 dB 为实测；**其余为假设**

假设项会进 `unconfirmed_values`。联动控件要一起存，例如 Flex 输入：

```
sensitivity = 24 dBu − preamp_gain
```

只存 `preamp_gain` 时，重启后 sensitivity 会把增益带回错误值。

### 3.4 Text Controller 控件

```json
{"name":"MeetingMode","type":"button","button_type":"toggle"}
{"name":"RoomOff","type":"button","button_type":"trigger"}
{"name":"MasterVolume","type":"knob","unit":"dB","min":-40,"max":0}
{"name":"MicMutedLed","type":"led"}
{"name":"RoomMode","type":"status_text"}
{"name":"Notes","type":"text"}
```

- `button_type`：`toggle` / `momentary` / `trigger` / `state_trigger`
- `unit`：`dB` / `Hz` / `Float` / `Integer` / `Pan` / `Percent` / `Position` / `Seconds`
- `count`：数组控件（`Controls.X[1..n]`）；`pins`：`None/Input/Output/Both`
- Lua 里 `Component.New("CODE_NAME")` 访问别的块，目标必须 `script_access = Script` 或 `All`

### 3.5 `wires`

```json
["MIC_TRIM.out.1", "AEC_01.in.1"]
["FLEX_IN.out.3", "USB_TX_CONF.in.1"]
["CONF_AUTOMIXER.out.Mix Output", "USB_TX_CONF.in.1"]
```

- 引脚可写 1-based 序号或名字
- 一个输出可接多个输入；一个输入只能接一根
- 两端必须同页

### 3.6 `ucis`

见 §4。

---

## 4. UCI 生成与硬限制

```json
{"name":"Touch Panel","pages":[{"name":"Main","color":"#FF1C1D21","elements":[
  {"type":"text","text":"ROOM VOLUME","x":30,"y":320,"w":300,"h":30,
   "color":"#FFFFFFFF","font_size":18,"align":"Left"},
  {"type":"control","component":"ROOM_MODE","control":"MasterVolume",
   "x":40,"y":360,"w":90,"h":400,"style":"Fader","color":"#FFD6D9DE"}
]}]}
```

- `style`：`Button` / `Knob` / `Fader` / `Text` / `Meter` / `Led`；省略用控件默认
- 颜色 `#AARRGGBB`（不是 `#RRGGBBAA`）
- 数组顺序即层级，后面的盖前面的
- 不要给控件垫底框，Designer 会画在控件上面
- UCI 不需要 Script Access
- 运行时要改按钮文字用 `Controls.X.Legend`，spec 里**不要给 `label`**

### 实测硬限制（10.3 + v0.1.0）

| 限制 | 表现 | 应对 |
|---|---|---|
| `type:"page"` 元素被拒 | spec 校验直接报不支持 | 多页靠运行时左侧自动页菜单 |
| 翻页按钮被静默丢弃 | 能建出来，点了不跳，也不报错 | 不要批量生成导航按钮 |
| 左侧页菜单是浮层 | 多页 UCI 左侧叠约 **210–230 px** | 内容从 **x=252** 起，右侧留 44 px |
| `count` 数组控件不支持 | Text Controller 的 `count` 被忽略 | 用独立命名控件（`Mtx_Out1_In5`） |
| `style:"Text"` 默认灰底 | 状态文字后出现灰色输入框 | 把 `color` 设成页面底色 |
| UCI 尺寸 | 1280×800 最稳 | 其他分辨率按比例重算，不要混用 |

---

## 5. 四条标准工作流

### A. 从零建一份新设计

```
designer_versions(version="10.3")
→ probe_components 查每个要用的类（别猜控件名）
→ 写 spec（组件、连线、values、ucis）
→ lua_check（Text Controller 的 Lua）
→ build_design(spec, path)
→ read_design(path) 核对
→ check_design(path, paths=[...], allow_unconnected=[...])
→ emulate_design(path, test_copy=True)
→ qrc_status / qrc_get_controls / qrc_set_control
→ stop_emulation
```

### B. 审计一份现有设计（只读）

```json
{"path":"C:\\Jobs\\Hall.qsys","sections":["components","wires","ucis"]}
```

重点看：

- AEC 的 `Reference` 是否来自“送到房间扬声器、且在任何非线性处理之前”的信号
- 远端接收是否偷偷回流到远端发送（mix-minus）
- 输出前是否有 limiter
- `script_access` 是否按最小权限
- 多通道组件的空余引脚是否已在 `allow_unconnected` 里排除

### C. 改版：保留旧文件，生成 v2

1. `read_design` 取回完整 spec 结构
2. 只改差异（加麦克风、换 Core、加一页 UCI）
3. `build_design(spec, "...v2.qsys")`，**不要** `overwrite`
4. `check_design` 对比新旧断言结果

### D. 运行时验证 Lua / 状态机

1. `emulate_design(path)`（`test_copy=True` 自动全开 Script Access）
2. `qrc_status` 确认 `State=Active`、`DesignName` 对
3. `qrc_get_controls("ROOM_MODE", ["script_error_count","script_status"])`
4. 按状态机顺序 `qrc_set_control`，每步 `sleep 0.4` 再读回
5. UI 与 DSP 双向断言：面板值 == DSP 值 == LED
6. HID 这类 PC 侧信号在仿真中不可模拟 → 记 `BLOCKED`，不要伪造 PASS

---

## 6. 四个可直接套用的案例

全部在 `examples/designer-mcp/`。

### 案例 1：`boardroom.json` —— 30 组件完整会议室

- Core 8 Flex，1 个 USB 声卡
- 30 个组件：2 路 AEC、8 个 gain、3 个高通、3 个 PEQ、3 个 meter、automixer、leveler、compressor、limiter、mixer、Flex/USB/HID placeable、1 个 Text Controller
- 51 根线，全部按引脚名接（`AEC_01.in.Microphone`、`CONF_AUTOMIXER.out.Mix Output`）
- 1 页 UCI、41 个元素、19 个 Text Controller 控件
- 学习点：`inventory` 与 `class` 混用、`values` 初值、`lua_file` 引用、按名接线

### 案例 2：`boardroom_room_mode.lua` —— Text Controller 状态机

`Idle / Meeting / Presentation` 三态，`Room Off` 是动作。可直接复用的写法：

- `Component.New("MIC_MUTE")` 跨组件读写
- `refresh()` 永远从 DSP/HID 反读，面板不存状态
- `guardIdle()`：Idle 下拒绝外部解除静音
- `syncHostMute()`：Teams/Zoom HID 静音同步，`Timer.CallAfter` 去抖 1.5 s
- `setMode()` 幂等；重复按当前模式不重发命令

### 案例 3：`boardroom_runtime_test.py` —— QRC 运行时测试

不依赖 MCP 客户端，直接用包内 `QrcClient`：

```python
from qsys_mcp.qrc.client import QrcClient
q = QrcClient()
await q.get("MIC_MUTE", ["mute"])
await q.set("ROOM_MODE", "MeetingMode", 1)
await asyncio.sleep(0.4)   # SETTLE
```

断言层次：

- 组件存在性、类名（`AEC_01 == acoustic_echo_canceler_simd`）
- Core Flex 1–4 输入 / 5–8 输出
- 存储初值（HPF 100 Hz、limiter −10 dB、mixer −6 dB）
- 状态机每条路径 + UI/DSP 一致性 + 只有一个模式 LED 亮
- `script_error_count == 0`
- HID 不可模拟 → `BLOCKED` / `NOT TESTED`

### 案例 4：`showcase-prompt.md` —— 约 220 组件压测 brief

三可分宴会厅（A/B/C + 两道活动墙）、16 路麦克风、AES67 分区扩声、房间合并、投影/灯光/摄像驱动、6 种模式、触摸屏 + 技术员 UCI。它的价值不在“跑通”，而在**逼出真实缺口**：

- 明确要求区分静态检查 / 运行时检查 / 无音频无法验证
- 明确禁止伪造结果，做不到就记 gap
- 明确禁止覆盖任何已有 `.qsys`
- 适合当“新工程从零到验收”的提示词模板

---

## 7. 版本兼容与运行时坑

### 7.1 10.5 反射崩溃（必看）

```
Could not load file or assembly 'System.Runtime.Serialization.Formatters, Version=10.0.0.0'
```

- helper 按 net8 编译；10.5 跑 .NET 10 → 加载失败
- 10.3 正常；9.13 是 .NET Framework，走另一套编译路径，未实测
- **必须** `QSYS_DESIGNER_DIR=...\Q-SYS Designer 10.3`
- 10.5 打开 10.3 存的 `.qsys` 会提示升级格式，核对时用 10.3 的 exe

### 7.2 菜单冷启动超时

`emulate_design` 通过 UI Automation 点 `File → Emulate`，Designer 刚启动时子项未进 UIA 树，工具只等 0.4 s，报
`Menu item 'Emulate' not found`。

本地补丁在 `...\qsys_mcp\app.py` 的 `menu()`：子项重试 6×0.5 s、展开后等 1.0 s。**重装包会覆盖补丁**，升级后先复查。

### 7.3 `close_design` 卡 30 秒

未保存窗口的保存提示是 task dialog，三个选项是 `Text` 不是 `Button`，`CurrentIsModal` 也没被识别，`list_dialogs` 返回空。
稳妥做法：跑 `emulate_design` 前让 Designer 完全退出；`discard_changes=True` 会丢用户改动，先确认。

### 7.4 仿真没有音频

只能验控制状态，不能证明声音通、AEC 收敛、gate/limiter 动作。信号通路必须靠 `check_design` 静态证明。

### 7.5 USB HID 不可模拟

Teams/Zoom 的 `spk_led_*` 由 PC 写；仿真中 QRC 写入被接受但忽略（保持 0）。测试里只能记 `BLOCKED` / `NOT TESTED`。

### 7.6 Designer 必须英文界面

只有菜单和对话框名依赖语言；中文界面会导致 UI Automation 找不到 `File` / `Emulate` / `OK`。

---

## 8. 静态检查的语义（容易误判）

- 走**接线图**，不是运行时增益：mixer 被视为全通，交叉点拉到 −100 dB **不算断开**
- 因此 mix-minus 必须**拆两个混音器**（送扬声器一个、送远端一个），不能靠拉交叉点
- AEC 的 `Reference` 输入算“减法”，不算直通
- 多通道组件未接的通道会被判“悬空”，用 `allow_unconnected` 显式放过
- 断言 `expect: false` 用来证明“某信号**不**应到达某处”，比只查连通更有价值

---

## 9. 官方 Limits（原文）

- 仿真无音频，不能证明信号流、AEC 收敛、gate/limiter 动作
- USB HID 通话控制在仿真中不可测（PC 侧无法模拟）
- `Snapshots, named controls, signal-name blocks and plugins aren't part of the spec yet. Third-party plugins can't be placed.`
- Designer 必须英文
- 只在 9.13.1 / 10.3.0 测过；其他版本用同一套未公开内部接口，先在副本上试

---

## 10. 与 qplug 的边界

| 要做的事 | 用什么 |
|---|---|
| 从零建 `.qsys`、批量改组件/连线/页面 | `build_design` + spec |
| 生成/改多页 UCI | spec 的 `ucis` |
| 验证信号流、命名、悬空引脚 | `check_design` |
| 验控制逻辑与 Lua 联动 | `emulate_design` + `qrc_*` |
| 写 `.qplug` | `new_plugin` 出骨架 → 本 skill 手写 → `validate_qplug.py` |
| 把 `.qplug` 放进 `.qsys` | **手工拖入**；spec 不支持 plugins |
| 插件交付 QRC/ECP | `references/external-access.md` 门禁 |

`new_plugin` 行为（源码 `qsys_mcp/lua.py:151`）：

- 输出到 `Documents\QSC\Q-Sys Designer\Plugins\<安全文件名>.qplug`，同名报错不覆盖
- 自动 UUID 作 `PluginInfo.Id`，`Version="0.1.0"`，`Name="<category>~<name>"`
- 模板是 TCP 驱动：`IPAddress` / `Port` / `Connected` / `Status` + 连接组 + `TcpSocket` 收发
- 生成后重启 Designer（或 Tools → Reload Plugins）才可见

**全自动替代**：房间/控制逻辑写成 Text Controller 的 `lua_file` 放进 spec，`build_design` 直接生成进 `.qsys`，可被 `check_design` / `qrc_*` 全程验证。设备驱动类逻辑才留在 `.qplug`。

---

## 11. 本机路径与脚本

| 项 | 路径 |
|---|---|
| MCP 可执行 | `C:\Users\longe\.local\bin\qsys-designer-mcp.exe` |
| VS Code 配置 | `%APPDATA%\Code\User\mcp.json` |
| 包内知识 | `...\uv\tools\qsys-designer-mcp\Lib\site-packages\qsys_mcp\knowledge\` |
| 工具源码 | 同目录 `server.py`（23 个 `@tool`） |
| helper 缓存 | `%LOCALAPPDATA%\qsys-designer-mcp\helper\<版本>-net-*\qhelper.exe` |
| 仿真副本 | `%LOCALAPPDATA%\qsys-designer-mcp\test-copies\` |
| 本机样例 | `C:\Users\longe\Desktop\qsc test\` |
| 复现脚本 | 本 skill `scripts\designer-mcp\` |

脚本索引：

| 文件 | 作用 |
|---|---|
| `mcp_client.py` | 极简 stdio JSON-RPC 客户端（`initialize` / `call` / `read_resource`） |
| `step0_probe.py` | 版本、Core、placeable、组件类探测 |
| `step1_build.py` | 建图 → 读回 → 静态检查（含故意做坏的 mix-minus 对照） |
| `step2_emulate.py` | 仿真 → QRC 读写 → 截图 → 只清理自家草稿 |
| `boardroom_build.py` / `boardroom_ui.py` | 5 页 UCI 董事长会议室 |
| `boardroom_test.py` | 27 条运行时断言 |
| `render_preview.py` | 不启动 Designer，按坐标渲染 UCI 预览 PNG |
| `capability_probe.py` | UCI 能力探针（`page` / `count` 等结论出处） |

运行前置：

```powershell
$env:PYTHONIOENCODING = "utf-8"
$env:QSYS_DESIGNER_DIR = "C:\Program Files\QSC\Q-SYS Designer 10.3"
python scripts\designer-mcp\step0_probe.py
```

脚本里的 `BASE` 是当时的工作目录，换机器先改路径。`step2_emulate.py` 拉起 Designer 约 40–60 秒。

---

## 12. 取证记录（第一原则）

| 来源 | 取到的内容 |
|---|---|
| `README.md` | 支持矩阵、环境变量、资源/prompt、Limits、安全语义 |
| `examples/designer-mcp/boardroom.json` | 30 组件 / 51 线 / 41 元素 UCI 完整 spec |
| `examples/designer-mcp/boardroom_room_mode.lua` | Text Controller 三态状态机 + HID 静音同步 |
| `examples/designer-mcp/boardroom_runtime_test.py` | QRC 测试骨架、`SETTLE=0.4`、BLOCKED 处理 |
| `docs/showcase-prompt.md` | 约 220 组件宴会厅 brief 与“如实报缺口”规则 |
| `qsys_mcp/server.py` | 23 个工具签名与 docstring |
| `qsys_mcp/knowledge/*.md` | spec 字段、Lua API、设计评审清单 |
| 本机实测 | `designer_versions`、`probe_components(gain)`、`read_design`、`check_design` 的真实返回 |

官方仓库：`https://github.com/nerif-tafu/qsys-designer-mcp`
