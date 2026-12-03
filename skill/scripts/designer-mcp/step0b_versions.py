"""Step 0b: which Designer installs actually work with the helper?"""
from __future__ import annotations

import json

from mcp_client import McpStdioClient, McpError

with McpStdioClient() as c:
    c.initialize()
    for ver in ["10.5", "10.3", "9.13", None]:
        try:
            v = c.call("designer_versions", {} if ver is None else {"version": ver})
            cores = v.get("core_models")
            inv = v.get("inventory_types")
            print(f"[OK]   v={ver or 'default'} -> chosen {v.get('version')}, cores={cores}, inventory={inv}")
            break
        except McpError as e:
            print(f"[FAIL] v={ver or 'default'}: {str(e).splitlines()[0][:200]}")
