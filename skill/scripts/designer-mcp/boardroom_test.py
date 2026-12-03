"""运行时验证：仿真这个工程，用 QRC 逐条确认 Lua 逻辑真的生效。"""
from __future__ import annotations

import base64
import json
import pathlib
import subprocess
import time

from mcp_client import McpStdioClient, McpError

HERE = pathlib.Path(__file__).parent
DESIGN = HERE / "boardroom.qsys"
SHOT = HERE / "boardroom_panel.png"
OURS = "boardroom"


def brief(o, n=300):
    return json.dumps(o, ensure_ascii=False)[:n]


def scratch_pids():
    out = subprocess.run(["powershell", "-NoProfile", "-Command",
                          "Get-Process -Name 'Q-Sys Designer' -ErrorAction SilentlyContinue | "
                          "Select-Object Id,MainWindowTitle | ConvertTo-Json -Compress"],
                         capture_output=True, text=True)
    if not out.stdout.strip():
        return []
    data = json.loads(out.stdout)
    if isinstance(data, dict):
        data = [data]
    return [d["Id"] for d in data if str(d.get("MainWindowTitle", "")).startswith(OURS)]


def kill(pid):
    subprocess.run(["taskkill", "/PID", str(pid), "/F"], capture_output=True)


def _one(c, comp, name):
    got = c.call("qrc_get_controls", {"component": comp, "controls": [name]})
    cs = got.get("Controls") or []
    return cs[0] if cs else {}


def val(c, comp, name):
    """数值 / 布尔控件取值。"""
    return _one(c, comp, name).get("Value")


def txt(c, comp, name):
    """文本控件取显示串。"""
    return _one(c, comp, name).get("String")


def same(actual, expected):
    if isinstance(expected, bool):
        return bool(actual) is expected
    if isinstance(expected, (int, float)):
        try:
            return abs(float(actual) - float(expected)) < 0.05
        except (TypeError, ValueError):
            return False
    return str(actual) == str(expected)


RESULTS = []


def check(label, actual, expected):
    ok = same(actual, expected)
    print(f"   [{'OK  ' if ok else 'FAIL'}] {label}: {actual!r}" + ("" if ok else f" (期望 {expected!r})"))
    RESULTS.append(ok)
    return ok


with McpStdioClient() as c:
    c.initialize()
    for p in scratch_pids():
        kill(p)
    time.sleep(2)

    print("== emulate_design ==")
    emu = c.call("emulate_design", {"path": str(DESIGN), "test_copy": True}, timeout=600)
    print("   emulating:", emu.get("emulating"), "| platform:", (emu.get("qrc") or {}).get("Platform"))

    print("\n== 启动即会议模式（存储值 vs 脚本初值是否一致） ==")
    check("ModeStatus", txt(c, "SYS", "ModeStatus"), "会议模式")
    check("MIC_TRIM.gain", val(c, "MIC_TRIM", "gain"), -12)
    check("VOL_PROG.gain", val(c, "VOL_PROG", "gain"), -6)
    check("MicGain 推子位置同步", val(c, "SYS", "MicGain"), -12)

    print("\n== 切到演示模式 ==")
    c.call("qrc_set_control", {"component": "SYS", "control": "ModePresentation", "value": True})
    time.sleep(0.6)
    check("ModeStatus", txt(c, "SYS", "ModeStatus"), "演示模式")
    check("MIC_TRIM.gain → -18", val(c, "MIC_TRIM", "gain"), -18)
    check("VOL_PROG.gain → -20", val(c, "VOL_PROG", "gain"), -20)
    check("Disp1Text", txt(c, "SYS", "Disp1Text"), "已开启")
    check("Disp2Text", txt(c, "SYS", "Disp2Text"), "已关闭")
    check("Z1Light → 30", val(c, "SYS", "Z1Light"), 30)
    check("MtxRow1 → IN2", txt(c, "SYS", "MtxRow1"), "OUT1     ←     IN2")
    check("Meeting 钮已自动弹起", val(c, "SYS", "ModeMeeting"), False)

    print("\n== 音频推子直连 DSP（MicGain = -33） ==")
    c.call("qrc_set_control", {"component": "SYS", "control": "MicGain", "value": -33})
    time.sleep(0.5)
    check("MIC_TRIM.gain 跟随", val(c, "MIC_TRIM", "gain"), -33)

    print("\n== 麦克风静音 → 增益块 mute，且 LED 灭 ==")
    c.call("qrc_set_control", {"component": "SYS", "control": "MicMute", "value": True})
    time.sleep(0.5)
    check("MIC_TRIM.mute", val(c, "MIC_TRIM", "mute"), True)
    check("MicLed", val(c, "SYS", "MicLed"), False)

    print("\n== 矩阵：选中 OUT3 → 点 IN5 ==")
    c.call("qrc_set_control", {"component": "SYS", "control": "MtxOut3", "value": True})
    time.sleep(0.4)
    check("MtxHint", txt(c, "SYS", "MtxHint"), "正在编辑 OUT3 · 点右侧信源即切换")
    c.call("qrc_set_control", {"component": "SYS", "control": "MtxIn5", "value": True})
    time.sleep(0.4)
    check("MtxRow3", txt(c, "SYS", "MtxRow3"), "OUT3     ←     IN5")
    check("MtxRow1 未受影响", txt(c, "SYS", "MtxRow1"), "OUT1     ←     IN2")

    print("\n== 显示器 / 窗帘单点 ==")
    c.call("qrc_set_control", {"component": "SYS", "control": "Disp1Off", "value": True})
    time.sleep(0.4)
    check("Disp1Text", txt(c, "SYS", "Disp1Text"), "已关闭")
    check("Disp1Led", val(c, "SYS", "Disp1Led"), False)
    c.call("qrc_set_control", {"component": "SYS", "control": "Z1CurtainOpen", "value": True})
    time.sleep(0.4)
    check("Z1CurtainText", txt(c, "SYS", "Z1CurtainText"), "打开")

    print("\n== 区域二灯光关 ==")
    c.call("qrc_set_control", {"component": "SYS", "control": "Z2LightOff", "value": True})
    time.sleep(0.4)
    check("Z2Light → 0", val(c, "SYS", "Z2Light"), 0)
    check("Z2LightLed 灭", val(c, "SYS", "Z2LightLed"), False)

    print("\n== 全部关闭 ==")
    c.call("qrc_set_control", {"component": "SYS", "control": "ModeAllOff", "value": True})
    time.sleep(0.6)
    check("ModeStatus", txt(c, "SYS", "ModeStatus"), "全部关闭")
    check("Disp2Text", txt(c, "SYS", "Disp2Text"), "已关闭")
    check("MIC_TRIM.mute 仍为静音", val(c, "MIC_TRIM", "mute"), True)
    check("三个模式钮都弹起",
          [bool(val(c, "SYS", n)) for n in ("ModeMeeting", "ModePresentation", "ModeAV")],
          [False, False, False])

    print("\n== 脚本错误计数 ==")
    err = val(c, "SYS", "script_error_count")
    print("   script_error_count:", err)

    print("\n== 截图 ==")
    try:
        res = c.request("tools/call", {"name": "screenshot", "arguments": {}}, timeout=120)
        for item in res.get("content", []):
            if item.get("type") == "image":
                SHOT.write_bytes(base64.b64decode(item["data"]))
                print("   saved", SHOT.name, SHOT.stat().st_size, "bytes")
                break
    except McpError as e:
        print("   screenshot failed:", e)

    try:
        print("\n   stop_emulation ->", brief(c.call("stop_emulation", {}), 200))
    except McpError as e:
        print("\n   stop_emulation 失败（不影响验证）：", str(e)[:120])

print(f"\n== 汇总：{sum(RESULTS)}/{len(RESULTS)} 条断言通过 ==")
for p in scratch_pids():
    kill(p)
