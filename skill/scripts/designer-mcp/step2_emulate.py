"""Step 2: run the design and test it live over QRC.

emulate_design makes a test copy (in %LOCALAPPDATA%\\qsys-designer-mcp\\test-copies) with every
block's Script Access set to All, opens it in the Designer version that saved it and starts the
emulator. The qrc_* tools then read and write controls on the running engine, which is the only
way to prove the control logic actually works.

Cleanup only ever touches this demo's own scratch windows - a design you opened yourself is
left alone and the script stops instead.
"""
from __future__ import annotations

import base64
import json
import pathlib
import subprocess
import time

from mcp_client import McpStdioClient, McpError

HERE = pathlib.Path(__file__).parent
DESIGN = HERE / "room_demo.qsys"
SHOT = HERE / "designer_window.png"
OURS = "room_demo"


def brief(obj, n=400):
    return json.dumps(obj, ensure_ascii=False)[:n]


def kill_designer(pid: int):
    subprocess.run(["taskkill", "/PID", str(pid), "/F"], capture_output=True)


def scratch_pids():
    """PIDs of Designer windows showing this demo's scratch designs."""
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


with McpStdioClient() as c:
    c.initialize()

    print("== designer_status (before) ==")
    st = c.call("designer_status", {})
    print("  ", brief(st, 600))
    if st.get("running"):
        if str(st.get("design", "")).startswith(OURS):
            pids = scratch_pids()
            print("   killing our own scratch window(s):", pids)
            for p in pids:
                kill_designer(p)
            time.sleep(3)
        else:
            raise SystemExit(f"Refusing to touch a design you opened: {st.get('title')}")

    print("\n== emulate_design (test copy, Script Access all set to All) ==")
    emu = None
    for attempt in (1, 2):
        try:
            emu = c.call("emulate_design", {"path": str(DESIGN), "test_copy": True}, timeout=600)
            break
        except McpError as e:
            print(f"   attempt {attempt} failed: {str(e).splitlines()[0][:200]}")
            for p in scratch_pids():
                kill_designer(p)
            time.sleep(3)
            if attempt == 2:
                raise
    print("  ", brief(emu, 900))

    print("\n== list_dialogs ==")
    print("  ", brief(c.call("list_dialogs", {}), 400))

    print("\n== qrc_status ==")
    print("  ", brief(c.call("qrc_status", {}), 600))

    print("\n== qrc_list_components ==")
    print("  ", brief(c.call("qrc_list_components", {}), 800))

    print("\n== qrc_get_controls(VOL_ZONE) ==")
    print("  ", brief(c.call("qrc_get_controls", {"component": "VOL_ZONE"}), 700))

    print("\n== qrc_set_control(VOL_ZONE.gain = -18), then read it back ==")
    c.call("qrc_set_control", {"component": "VOL_ZONE", "control": "gain", "value": -18})
    print("   read back:", brief(c.call("qrc_get_controls", {"component": "VOL_ZONE",
                                                            "controls": ["gain"]}), 300))

    print("\n== Text Controller: RoomMode = true should make the script write 'MEETING' ==")
    print("   before:", brief(c.call("qrc_get_controls", {"component": "ROOM_MODE",
                                                         "controls": ["RoomMode", "RoomModeText"]}), 400))
    c.call("qrc_set_control", {"component": "ROOM_MODE", "control": "RoomMode", "value": True})
    print("   after :", brief(c.call("qrc_get_controls", {"component": "ROOM_MODE",
                                                         "controls": ["RoomMode", "RoomModeText"]}), 400))

    print("\n== and back: RoomMode = false -> 'PRESENTATION' ==")
    c.call("qrc_set_control", {"component": "ROOM_MODE", "control": "RoomMode", "value": False})
    print("   after :", brief(c.call("qrc_get_controls", {"component": "ROOM_MODE",
                                                         "controls": ["RoomMode", "RoomModeText"]}), 400))

    print("\n== qrc_watch(ROOM_MODE.RoomMode, 1.5 s) ==")
    print("  ", brief(c.call("qrc_watch", {"component": "ROOM_MODE", "controls": ["RoomMode"],
                                           "seconds": 1.5, "interval": 0.5}), 500))

    print("\n== screenshot of the emulating Designer window ==")
    try:
        res = c.request("tools/call", {"name": "screenshot", "arguments": {}}, timeout=120)
        for item in res.get("content", []):
            if item.get("type") == "image":
                SHOT.write_bytes(base64.b64decode(item["data"]))
                print("   saved", SHOT.name, SHOT.stat().st_size, "bytes")
                break
        else:
            print("   no image:", brief(res, 300))
    except McpError as e:
        print("   screenshot failed:", e)

    print("\n== stop_emulation ==")
    print("  ", brief(c.call("stop_emulation", {}), 400))

print("\n== cleanup: close this demo's scratch Designer ==")
for p in scratch_pids():
    kill_designer(p)
print("   remaining Designer processes:",
      len([1 for _ in [0] if scratch_pids()]))
