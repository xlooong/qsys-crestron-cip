# 上游案例：qsys-designer-mcp 可直接套用的四份素材

来自 `nerif-tafu/qsys-designer-mcp` 的 `examples/` 与 `docs/`，2026-12-03 下载并实测。
配套手册：`../../references/designer-mcp.md`。

| 文件 | 角色 | 体量 |
|---|---|---|
| `boardroom.json` | 完整工程 spec，可直接 build | 30 组件 / 51 线 / 41 元素 UCI |
| `boardroom_room_mode.lua` | Text Controller 三态状态机 | 8.1 KB |
| `boardroom_runtime_test.py` | QRC 运行时测试脚本 | 16.6 KB |
| `showcase-prompt.md` | 约 220 组件宴会厅压测 brief | 19 KB |

---

## 案例 1：`boardroom.json` —— 先把它跑起来

**用途**：验证整条链路（build → read → check），再按它改自己的会议室。
**核心**：Core 8 Flex + 1 USB 声卡；2 路 AEC、8 个 gain、3 高通、3 PEQ、3 meter、automixer、leveler、compressor、limiter、mixer、Flex/USB/HID placeable、1 个 Text Controller；单页 UCI。

最小构建脚本（路径按需改）：

```python
import json, sys
sys.path.insert(0, r"...\qsc-qplug-dev\scripts\designer-mcp")
from mcp_client import McpStdioClient

spec = json.load(open(r"...\examples\designer-mcp\boardroom.json", encoding="utf-8"))
with McpStdioClient(env={"QSYS_DESIGNER_DIR": r"C:\Program Files\QSC\Q-SYS Designer 10.3"}) as c:
    c.initialize()
    print(c.call("build_design", {
        "spec": spec,
        "path": r"C:\Temp\boardroom.qsys",
        "designer_version": "10.3",
        "spec_dir": r"...\examples\designer-mcp",   # lua_file 的相对基准
    }))
```

**本机实测结果（10.3.0.0）**：

```
components=30  wires=51  bytes=45902
unconfirmed_values=[]  warnings=[]
read_design: component_count=30  wire_count=51  ucis=[("Boardroom Touch Panel", 1)]
```

`check_design` 裸跑是 `passed=2 failed=1`，唯一失败项是**空余引脚误报**：

```
FLEX_IN.out.5..8, FLEX_OUT.in.1..4, CONF_AUTOMIXER.out.1..2
```

把这 10 个引脚放进 `allow_unconnected` 后：

```
passed=3 failed=0
```

**改造点**：

- 换 Core：`core.model`
- 增减麦克风：复制 `MIC_01_*` 链路，改 `name` 与接线
- 换房间规模：改 `components[].x/y` 与 UCI 坐标（1280×800）
- 加页面：`pages` + 组件 `page`；连线不能跨页

---

## 案例 2：`boardroom_room_mode.lua` —— 状态机写法

**用途**：需要“Idle / Meeting / Presentation + Room Off”这类房间逻辑时，直接改这份，不要从零写。
**挂法**：spec 里 `class: "device_controller_script"`，`text_controller.lua_file` 指向本文件。

可直接复用的五个模式：

| 模式 | 代码位置 | 说明 |
|---|---|---|
| 跨组件读写 | `Component.New("MIC_MUTE")` | 目标块必须 `script_access = Script` 或 `All` |
| 单一事实源 | `refresh()` | 面板永远从 DSP/HID 反读，不缓存 UI 状态 |
| Idle 守卫 | `guardIdle()` | Idle 下外部解除静音会被立刻压回 |
| HID 静音同步 | `syncHostMute()` | `Timer.CallAfter` 去抖 1.5 s，避免和 Teams/Zoom 打架 |
| 幂等模式键 | `selectMode()` | 重复按当前模式只刷新反馈，不重发显示/音频命令 |

**改造点**：

- `DEFAULT_VOLUME / MIN_VOLUME / MAX_VOLUME / VOLUME_STEP` 四个常量
- `setDisplayPower()` 目前是 `print` 占位，接实际投影/显示器驱动
- HID 控件名按 Core 的 `HID Conferencing` placeable 实际引脚改

---

## 案例 3：`boardroom_runtime_test.py` —— QRC 测试骨架

**用途**：验证状态机、静音/增益联动、UI 与 DSP 一致性。
**前置**：Designer 已在仿真该设计（先 `emulate_design`），且 `qsys_mcp` 可导入（MCP 同款 Python 环境）。

```powershell
python examples\boardroom_runtime_test.py full Boardroom
python examples\boardroom_runtime_test.py production Boardroom report.txt
```

- `full`：测试副本，所有块对 QRC 可见
- `production`：原文件，只有 `ROOM_MODE` 是 `External`，验证“Script Access 足够让 Lua 驱动内部块”
- `Boardroom` 是 `qrc_status` 报的 `DesignName`（文件名去 `.qsys`）

**可复用的断言层次**：

1. QRC 可达、`State=Active`、`DesignName` 对
2. 组件存在 + 类名对（`AEC_01 == acoustic_echo_canceler_simd`）
3. Core Flex 通道方向（1–4 in / 5–8 out）
4. 存储初值（HPF 100 Hz、limiter −10 dB、mixer −6 dB）
5. 状态机全路径 + 每步 `SETTLE=0.4`
6. UI 值 == DSP 值 == LED，且只有一个模式灯亮
7. `script_error_count == 0`
8. HID 不可模拟 → `BLOCKED` / `NOT TESTED`，不伪造 PASS

**改造点**：`expected` 组件清单、`stored` 初值表、`dsp_state()/ui_state()` 字段。

---

## 案例 4：`showcase-prompt.md` —— 大工程压测模板

**用途**：不是“案例答案”，而是一份**验收级 brief**：三可分宴会厅（A/B/C + 两道活动墙）、16 路麦克风、AES67 分区扩声、房间合并四态、投影/灯光/摄像/切换器驱动、6 种模式、触摸屏 + 技术员 UCI，约 220 组件。

它的四条规则值得抄进任何生成任务：

1. 先列工具能力；做不到就**明说并记 gap**，不许假装建成
2. 只存新文件，绝不覆盖/改名/删除已有 `.qsys`
3. 不确定类名/控件名就 `probe_components`，不许猜
4. 静态检查 / 运行时检查 / 无音频或硬件无法测，**分开报告**

**用法**：把 fenced 代码块整段粘给带 MCP 的会话；输出路径改成自己的测试目录。

---

## 实测校验记录

| 项 | 结果 |
|---|---|
| `boardroom.json` JSON 解析 | ✅ |
| `build_design`（10.3） | ✅ 30 组件 / 51 线 / 45,902 B / 0 warning / 0 未确认值 |
| `read_design` | ✅ 30 组件 / 51 线 / 1 页 UCI |
| `check_design` 裸跑 | 2 passed / 1 failed（空余引脚） |
| `check_design` + `allow_unconnected` | ✅ 3 passed / 0 failed |
| `boardroom_runtime_test.py` 语法 | ✅ `py_compile` 通过 |
| 运行时实测 | 需先 `emulate_design`，本轮未起 Designer |

> 构建产物不放进 skill，避免二进制膨胀；`boardroom.json` 是唯一事实源，随时可重建。
