"""Probe each questionable capability separately, so one failure doesn't hide the rest."""
from __future__ import annotations

import copy
import json
import pathlib

from mcp_client import McpStdioClient, McpError

VERSION = "10.3"
HERE = pathlib.Path(__file__).parent
TMP = HERE / "_probe.qsys"

LUA = 'Controls.BtnA.EventHandler = function() end\n'

BASE = {
    "core": {"model": "Core 110f", "name": "Core-1"},
    "pages": ["Audio"],
    "components": [
        {"name": "SYS", "class": "device_controller_script", "x": 100, "y": 100, "script_access": "All",
         "text_controller": {"controls": [], "lua": LUA}},
    ],
    "wires": [],
    "ucis": [{"name": "Probe", "pages": [
        {"name": "Home", "color": "#FF1C1D21", "elements": []},
        {"name": "Audio", "color": "#FF1C1D21", "elements": []},
    ]}],
}

CONTROLS = [
    ("toggle button", {"name": "BtnA", "type": "button", "button_type": "toggle"}),
    ("led", {"name": "LedA", "type": "led"}),
    ("knob Percent", {"name": "KnobA", "type": "knob", "unit": "Percent", "min": 0, "max": 100}),
    ("status_text", {"name": "TxtA", "type": "status_text"}),
    ("count array", {"name": "ArrA", "type": "button", "button_type": "trigger", "count": 4}),
]

ELEMENTS = [
    ("plain button", {"type": "control", "component": "SYS", "control": "BtnA",
                      "x": 40, "y": 100, "w": 200, "h": 80, "label": "X", "style": "Button"}),
    ("button + page key", {"type": "control", "component": "SYS", "control": "BtnA",
                           "x": 40, "y": 100, "w": 200, "h": 80, "label": "X", "style": "Button",
                           "page": "Audio"}),
    ("button + target key", {"type": "control", "component": "SYS", "control": "BtnA",
                             "x": 40, "y": 100, "w": 200, "h": 80, "label": "X", "style": "Button",
                             "target": "Audio"}),
    ("button + action key", {"type": "control", "component": "SYS", "control": "BtnA",
                             "x": 40, "y": 100, "w": 200, "h": 80, "label": "X", "style": "Button",
                             "action": "page", "target": "Audio"}),
]


def try_build(c, label, spec):
    try:
        c.call("build_design", {"spec": spec, "path": str(TMP), "overwrite": True,
                                "designer_version": VERSION})
        print(f"  [OK]   {label}")
        return True
    except McpError as e:
        print(f"  [FAIL] {label}: {str(e).splitlines()[0][:180]}")
        return False


with McpStdioClient() as c:
    c.initialize()

    print("== Text Controller control types ==")
    for label, ctrl in CONTROLS:
        spec = copy.deepcopy(BASE)
        spec["components"][0]["text_controller"]["controls"] = [ctrl]
        SYS = "SYS"
        spec["ucis"][0]["pages"][0]["elements"] = [
            {"type": "control", "component": "SYS", "control": ctrl["name"],
             "x": 40, "y": 100, "w": 200, "h": 80, "style": "Button"}]
        try_build(c, label, spec)

    print("\n== UCI element keys ==")
    for label, el in ELEMENTS:
        spec = copy.deepcopy(BASE)
        spec["components"][0]["text_controller"]["controls"] = [CONTROLS[0][1]]
        spec["ucis"][0]["pages"][0]["elements"] = [el]
        try_build(c, label, spec)

    print("\n== array control reference in UCI (ArrA[2]) ==")
    spec = copy.deepcopy(BASE)
    spec["components"][0]["text_controller"]["controls"] = [CONTROLS[4][1]]
    spec["ucis"][0]["pages"][0]["elements"] = [
        {"type": "control", "component": "SYS", "control": "ArrA[2]",
         "x": 40, "y": 100, "w": 200, "h": 80, "style": "Button"}]
    try_build(c, "ArrA[2]", spec)

    print("\n== which page did elements land on? ==")
    spec = copy.deepcopy(BASE)
    spec["components"][0]["text_controller"]["controls"] = [CONTROLS[0][1]]
    spec["ucis"][0]["pages"][0]["elements"] = []          # Home empty
    spec["ucis"][0]["pages"][1]["elements"] = [ELEMENTS[0][1]]  # Audio has one
    if try_build(c, "element on 2nd UCI page", spec):
        rd = c.call("read_design", {"path": str(TMP), "sections": ["ucis", "pages"]})
        print("   pages:", rd.get("pages"))
        print("   ucis:", json.dumps(rd.get("ucis"), ensure_ascii=False)[:1200])
