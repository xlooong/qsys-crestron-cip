"""Step 0c: dump raw shapes so field names are known rather than guessed."""
from __future__ import annotations

import json

from mcp_client import McpStdioClient

VERSION = "10.3"

with McpStdioClient() as c:
    c.initialize()
    p = c.call("probe_components", {"core_model": "Core 110f", "usb_sound_cards": 1,
                                    "include_placeables": True, "include_controls": False,
                                    "designer_version": VERSION})
    print("top-level keys:", list(p.keys()))
    print("\nplaceable[1]:\n", json.dumps(p["placeables"][1], indent=1)[:1200])
    names = [pl.get("name") or pl.get("placeable") or pl.get("type") for pl in p["placeables"]]
    print("\nplaceable names:", names)

    a = c.call("probe_components", {"classes": [{"class": "acoustic_echo_canceler_simd"}],
                                    "include_controls": True, "designer_version": VERSION})
    print("\naec pins raw:\n", json.dumps(a["classes"][0]["pins"], indent=1)[:900])
