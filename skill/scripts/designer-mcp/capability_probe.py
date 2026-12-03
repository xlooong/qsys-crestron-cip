"""Capability probe: what UCI elements and Text Controller control types does the builder accept?

Builds a throwaway 2-page UCI and reads it back, so we know whether page navigation can be
expressed in a spec before designing the real boardroom.
"""
from __future__ import annotations

import json
import pathlib

from mcp_client import McpStdioClient, McpError

VERSION = "10.3"
HERE = pathlib.Path(__file__).parent
OUT = HERE / "capability_probe.qsys"

LUA = '''
Controls.BtnA.EventHandler = function()
  Controls.TxtA.String = "clicked " .. tostring(Controls.BtnA.Boolean)
end
'''

spec = {
    "core": {"model": "Core 110f", "name": "Core-1"},
    "pages": ["Audio"],
    "components": [
        {"name": "SYS", "class": "device_controller_script", "x": 100, "y": 100, "script_access": "All",
         "text_controller": {
             "controls": [
                 {"name": "BtnA", "type": "button", "button_type": "toggle"},
                 {"name": "TxtA", "type": "status_text"},
                 {"name": "LedA", "type": "led"},
                 {"name": "KnobA", "type": "knob", "unit": "Percent", "min": 0, "max": 100},
                 {"name": "ArrA", "type": "button", "button_type": "trigger", "count": 4},
             ],
             "lua": LUA,
         }},
    ],
    "wires": [],
    "ucis": [{
        "name": "Probe",
        "pages": [
            {"name": "Home", "color": "#FF1C1D21", "elements": [
                {"type": "text", "text": "HOME", "x": 40, "y": 40, "w": 300, "h": 40,
                 "color": "#FFFFFFFF", "font_size": 22, "align": "Left"},
                {"type": "control", "component": "SYS", "control": "BtnA", "x": 40, "y": 100,
                 "w": 300, "h": 100, "label": "TO AUDIO", "style": "Button"},
                # is there a page-change element? try the two plausible spellings
                {"type": "page", "target": "Audio", "label": "PAGE TYPE", "x": 40, "y": 240, "w": 300, "h": 80},
                {"type": "control", "component": "SYS", "control": "BtnA", "x": 40, "y": 340,
                 "w": 300, "h": 80, "label": "ACTION KEY", "style": "Button", "action": "page", "target": "Audio"},
            ]},
            {"name": "Audio", "color": "#FF1C1D21", "elements": [
                {"type": "text", "text": "AUDIO", "x": 40, "y": 40, "w": 300, "h": 40,
                 "color": "#FFFFFFFF", "font_size": 22, "align": "Left"},
                {"type": "control", "component": "SYS", "control": "KnobA", "x": 40, "y": 120,
                 "w": 120, "h": 400, "style": "Fader"},
                {"type": "control", "component": "SYS", "control": "LedA", "x": 200, "y": 120,
                 "w": 60, "h": 60, "style": "Led"},
                {"type": "control", "component": "SYS", "control": "TxtA", "x": 200, "y": 220,
                 "w": 300, "h": 60, "style": "Text"},
                {"type": "control", "component": "SYS", "control": "ArrA[2]", "x": 200, "y": 320,
                 "w": 120, "h": 60, "label": "ARR2", "style": "Button"},
            ]},
        ],
    }],
}

with McpStdioClient() as c:
    c.initialize()
    print("== build_design (probe) ==")
    try:
        built = c.call("build_design", {"spec": spec, "path": str(OUT), "overwrite": True,
                                        "designer_version": VERSION})
        print(json.dumps(built, indent=1, ensure_ascii=False)[:1500])
    except McpError as e:
        print("build failed:", str(e)[:800])
        raise SystemExit(1)

    print("\n== read_design: what did the UCI actually keep? ==")
    read = c.call("read_design", {"path": str(OUT), "sections": ["ucis"]})
    print(json.dumps(read.get("ucis"), indent=1, ensure_ascii=False)[:4000])

    print("\n== read_design: Text Controller controls (count / led / knob) ==")
    comps = c.read_resource if False else None
    rd = c.call("read_design", {"path": str(OUT), "components": ["SYS"]})
    print(json.dumps(rd.get("components"), indent=1, ensure_ascii=False)[:1500])
