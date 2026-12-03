"""Step 1: build the demo design headlessly, read it back, and run static signal-flow checks.

The design is a small conferencing room on a Core 110f:
  mic 1/2 -> one AEC each -> mixers -> zone volume -> line out to the speakers
  far end (USB from the PC) feeds the AEC references and the speaker mix,
  but must never come back to the far-end transmit (mix-minus).

Two builds are made on purpose:
  room_demo_broken.qsys  one 3x2 matrix doing both directions, so the far end feeds its own transmit
  room_demo.qsys         split into two mixers (to speakers / to far end), which is the real fix
The static check behaves like a wiring graph: a mixer passes every input to every output, so
pulling a crosspoint down to -100 dB does NOT count as breaking the path. Only the structure does.
"""
from __future__ import annotations

import copy
import json
import os
import pathlib

from mcp_client import McpStdioClient

VERSION = "10.3"
HERE = pathlib.Path(__file__).parent
BROKEN = HERE / "room_demo_broken.qsys"
GOOD = HERE / "room_demo.qsys"
SPEC_OUT = HERE / "room_spec.json"

LUA = '''-- Room mode: Meeting / Presentation
Controls.RoomMode.EventHandler = function()
  if Controls.RoomMode.Boolean then
    Controls.RoomModeText.String = "MEETING"
  else
    Controls.RoomModeText.String = "PRESENTATION"
  end
end
'''

COMMON_COMPONENTS = [
    {"name": "MIC_IN", "inventory": "Mic/Line In", "page": "Audio", "x": 60, "y": 120},
    {"name": "USB_RX", "inventory": "USB Sound Card 1 In", "page": "Audio", "x": 60, "y": 460},
    {"name": "AEC_01", "class": "acoustic_echo_canceler_simd", "page": "Audio", "x": 380, "y": 100,
     "properties": {"channel_count": 1}, "script_access": "All"},
    {"name": "AEC_02", "class": "acoustic_echo_canceler_simd", "page": "Audio", "x": 380, "y": 280,
     "properties": {"channel_count": 1}, "script_access": "All"},
    {"name": "VOL_ZONE", "class": "gain", "page": "Audio", "x": 1000, "y": 160,
     "script_access": "All", "values": {"gain": -6, "mute": False}},
    {"name": "SPK_OUT", "inventory": "Line Out", "page": "Audio", "x": 1260, "y": 160},
    {"name": "USB_TX", "inventory": "USB Sound Card 1 Out", "page": "Audio", "x": 1000, "y": 460},
    {"name": "ROOM_MODE", "class": "device_controller_script", "page": "Control", "x": 100, "y": 120,
     "script_access": "All",
     "text_controller": {
         "controls": [
             {"name": "RoomMode", "type": "button", "button_type": "toggle"},
             {"name": "RoomModeText", "type": "status_text"},
         ],
         "lua": LUA,
     }},
]

UCI = {
    "name": "Touch Panel",
    "pages": [{"name": "Main", "color": "#FF1C1D21", "elements": [
        {"type": "text", "text": "ROOM VOLUME", "x": 40, "y": 40, "w": 400, "h": 40,
         "color": "#FFFFFFFF", "font_size": 20, "align": "Left"},
        {"type": "control", "component": "VOL_ZONE", "control": "gain", "x": 60, "y": 100,
         "w": 120, "h": 460, "style": "Fader", "color": "#FFD6D9DE"},
        {"type": "control", "component": "ROOM_MODE", "control": "RoomMode", "x": 240, "y": 100,
         "w": 300, "h": 120, "label": "MEETING MODE", "color": "#FF2E7D32",
         "off_color": "#FF3A3B40", "text_color": "#FFFFFFFF", "font_size": 20, "corner_radius": 10},
        {"type": "control", "component": "ROOM_MODE", "control": "RoomModeText", "x": 240, "y": 250,
         "w": 300, "h": 60, "style": "Text", "text_color": "#FFD6D9DE", "font_size": 18},
    ]}],
}

AEC_REF_WIRES = [
    ["MIC_IN.out.1", "AEC_01.in.Microphone"],
    ["MIC_IN.out.2", "AEC_02.in.Microphone"],
    ["USB_RX.out.1", "AEC_01.in.Reference"],
    ["USB_RX.out.1", "AEC_02.in.Reference"],
]

BROKEN_SPEC = {
    "core": {"model": "Core 110f", "name": "Core-1"},
    "usb_sound_cards": 1,
    "pages": ["Audio", "Control"],
    "components": copy.deepcopy(COMMON_COMPONENTS) + [
        {"name": "MIX_01", "class": "mixer", "page": "Audio", "x": 700, "y": 160,
         "properties": {"n_inputs": 3, "n_outputs": 2}, "script_access": "All"},
    ],
    "wires": AEC_REF_WIRES + [
        ["USB_RX.out.1", "MIX_01.in.1"],
        ["AEC_01.out.Conference", "MIX_01.in.2"],
        ["AEC_02.out.Conference", "MIX_01.in.3"],
        ["MIX_01.out.1", "VOL_ZONE.in.1"],
        ["VOL_ZONE.out.1", "SPK_OUT.in.1"],
        ["MIX_01.out.2", "USB_TX.in.1"],
    ],
    "ucis": [copy.deepcopy(UCI)],
}

GOOD_SPEC = {
    "core": {"model": "Core 110f", "name": "Core-1"},
    "usb_sound_cards": 1,
    "pages": ["Audio", "Control"],
    "components": copy.deepcopy(COMMON_COMPONENTS) + [
        {"name": "MIX_SPK", "class": "mixer", "label": "Speaker Mix", "page": "Audio", "x": 700, "y": 120,
         "properties": {"n_inputs": 3, "n_outputs": 1}, "script_access": "All"},
        {"name": "MIX_TX", "class": "mixer", "label": "Far-End Mix", "page": "Audio", "x": 700, "y": 420,
         "properties": {"n_inputs": 2, "n_outputs": 1}, "script_access": "All"},
    ],
    "wires": AEC_REF_WIRES + [
        ["USB_RX.out.1", "MIX_SPK.in.1"],
        ["AEC_01.out.Conference", "MIX_SPK.in.2"],
        ["AEC_02.out.Conference", "MIX_SPK.in.3"],
        ["MIX_SPK.out.1", "VOL_ZONE.in.1"],
        ["VOL_ZONE.out.1", "SPK_OUT.in.1"],
        ["AEC_01.out.Conference", "MIX_TX.in.1"],
        ["AEC_02.out.Conference", "MIX_TX.in.2"],
        ["MIX_TX.out.1", "USB_TX.in.1"],
    ],
    "ucis": [copy.deepcopy(UCI)],
}

PATH_RULES = [
    {"name": "mic 1 reaches the far end", "from": "MIC_IN.out.1", "to": "USB_TX", "expect": True},
    {"name": "far end does NOT return to the far end", "from": "USB_RX.out.1", "to": "USB_TX", "expect": False},
    {"name": "far end reaches the speakers", "from": "USB_RX.out.1", "to": "SPK_OUT", "expect": True},
    {"name": "mic 1 reaches the speakers", "from": "MIC_IN.out.1", "to": "SPK_OUT", "expect": True},
]

SPARE = ["MIC_IN", "SPK_OUT", "USB_RX", "USB_TX"]


def show_check(label: str, chk: dict):
    print(f"\n-- {label}: passed={chk.get('passed')} failed={chk.get('failed')}")
    for r in chk.get("results", []):
        mark = "PASS" if r.get("pass") else "FAIL"
        extra = "" if r.get("pass") else f"  <- {json.dumps(r.get('detail'))}"
        print(f"   [{mark}] {r.get('check')}{extra}")


with McpStdioClient() as c:
    c.initialize()

    print("== lua_check (the Text Controller's Lua) ==")
    print("  ", json.dumps(c.call("lua_check", {"code": LUA}), ensure_ascii=False))

    print("\n== build_design #1 (one matrix for both directions) ==")
    built = c.call("build_design", {"spec": BROKEN_SPEC, "path": str(BROKEN),
                                    "overwrite": True, "designer_version": VERSION})
    print(f"   {built['components']} components, {built['wires']} wires, {built['bytes']} bytes, "
          f"written by Designer {built['designer_version']}")
    chk = c.call("check_design", {"path": str(BROKEN), "paths": PATH_RULES, "allow_unconnected": SPARE})
    show_check("room_demo_broken.qsys", chk)

    SPEC_OUT.write_text(json.dumps(GOOD_SPEC, indent=2, ensure_ascii=False), encoding="utf-8")

    print("\n== build_design #2 (split mixers: to speakers / to far end) ==")
    built = c.call("build_design", {"spec": GOOD_SPEC, "path": str(GOOD),
                                    "overwrite": True, "designer_version": VERSION})
    print(f"   {built['components']} components, {built['wires']} wires, {built['bytes']} bytes")
    print("   stored values:", [(v["component"], v["control"], v["value"], v["source"]) for v in built["values"]])
    print("   unconfirmed (taper assumed):", built.get("unconfirmed_values") or "none")
    print("   warnings:", built.get("warnings") or "none")
    print("   spec: room_spec.json | qsys:", os.path.getsize(GOOD), "bytes")

    print("\n== read_design ==")
    read = c.call("read_design", {"path": str(GOOD)})
    print("   components:", [x.get("name") for x in read.get("components", [])])
    print("   wires:", len(read.get("wires") or []), "| pages:", read.get("pages"),
          "| ucis:", [u.get("name") for u in (read.get("ucis") or [])])

    chk = c.call("check_design", {"path": str(GOOD), "paths": PATH_RULES, "allow_unconnected": SPARE})
    show_check("room_demo.qsys", chk)
