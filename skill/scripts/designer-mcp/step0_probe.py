"""Step 0: learn what this Designer install offers, and whether the classes we plan to use exist."""
from __future__ import annotations

import json

from mcp_client import McpStdioClient, McpError

VERSION = "10.3"

CANDIDATES = [
    {"class": "gain"},
    {"class": "mixer"},
    {"class": "acoustic_echo_canceler_simd"},
    {"class": "device_controller_script"},
    {"class": "standard_peak_limiter"},
    {"class": "graphic_equalizer"},
    {"class": "delay"},
]

with McpStdioClient() as c:
    info = c.initialize()
    print("server:", info["serverInfo"]["name"], "protocol:", info["protocolVersion"])

    v = c.call("designer_versions", {"version": VERSION})
    print("\n== installed designers ==")
    for i in v.get("installed", []):
        print("  ", i["version"], i["runtime"], i["folder"])
    print("chosen:", v.get("version"), "| designer:", v.get("designer"))

    print("\n== placeables (Core 110f, 1 USB card) ==")
    p = c.call("probe_components", {
        "core_model": "Core 110f",
        "usb_sound_cards": 1,
        "include_placeables": True,
        "include_controls": False,
        "designer_version": VERSION,
    })
    for pl in p.get("placeables", []):
        pins = pl.get("pins", [])
        print(f"   {pl.get('name')}: {len(pins)} pins ->", [f"{x.get('number')}:{x.get('name')}" for x in pins][:8])

    print("\n== classes ==")
    for spec in CANDIDATES:
        try:
            out = c.call("probe_components", {"classes": [spec], "include_controls": True,
                                              "designer_version": VERSION})
            cls = (out.get("classes") or [{}])[0]
            props = cls.get("properties", {})
            pins = cls.get("pins", [])
            ctrls = cls.get("controls", [])
            print(f"   OK  {spec['class']}: {len(pins)} pins, {len(ctrls)} controls")
            print("        props:", json.dumps(props)[:300])
            print("        pins :", [f"{x.get('number')}:{x.get('name')}" for x in pins][:10])
            print("        ctrl :", [x.get("id") for x in ctrls][:12])
        except McpError as e:
            print(f"   FAIL {spec['class']}: {str(e).splitlines()[0][:160]}")
