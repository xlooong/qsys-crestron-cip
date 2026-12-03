"""Step 1b: find the mixer crosspoint control names so mix-minus can be enforced in the spec."""
from __future__ import annotations

import json

from mcp_client import McpStdioClient

VERSION = "10.3"

with McpStdioClient() as c:
    c.initialize()
    out = c.call("probe_components", {
        "classes": [{"class": "mixer", "properties": {"n_inputs": 3, "n_outputs": 2}}],
        "designer_version": VERSION,
    })
    cls = out["classes"][0]
    print("resolved props:", json.dumps(cls.get("properties"), indent=1))
    ids = [x.get("id") for x in cls.get("controls", [])]
    print("\ntotal controls:", len(ids))
    for i in ids:
        if "crosspoint" in i or ("gain" in i and "input_1" in i) or "out" in i:
            print("  ", i)
