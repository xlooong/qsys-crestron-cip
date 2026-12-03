"""Minimal MCP stdio client for testing qsys-designer-mcp without any SDK.

Spawns the server as a subprocess, speaks newline-delimited JSON-RPC 2.0,
and returns each call's result (or raises on a JSON-RPC error).
"""
from __future__ import annotations

import json
import os
import queue
import subprocess
import threading
import time

DEFAULT_EXE = os.path.expandvars(r"%USERPROFILE%\.local\bin\qsys-designer-mcp.exe")


class McpError(RuntimeError):
    pass


class McpStdioClient:
    def __init__(self, exe: str = DEFAULT_EXE, cwd: str | None = None, env: dict | None = None):
        full_env = {**os.environ, **(env or {})}
        self.proc = subprocess.Popen(
            [exe],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=cwd,
            env=full_env,
            text=True,
            encoding="utf-8",
            bufsize=1,
        )
        self._lines: queue.Queue = queue.Queue()
        self._stderr: list[str] = []
        self._next_id = 0
        threading.Thread(target=self._pump, daemon=True).start()
        threading.Thread(target=self._pump_err, daemon=True).start()

    def _pump(self):
        for line in self.proc.stdout:
            self._lines.put(line.rstrip("\n"))

    def _pump_err(self):
        for line in self.proc.stderr:
            self._stderr.append(line.rstrip("\n"))

    # -- protocol -----------------------------------------------------------
    def _send(self, payload: dict):
        self.proc.stdin.write(json.dumps(payload) + "\n")
        self.proc.stdin.flush()

    def notify(self, method: str, params: dict | None = None):
        self._send({"jsonrpc": "2.0", "method": method, **({"params": params} if params else {})})

    def request(self, method: str, params: dict | None = None, timeout: float = 120.0):
        self._next_id += 1
        rid = self._next_id
        self._send({"jsonrpc": "2.0", "id": rid, "method": method, **({"params": params} if params else {})})
        deadline = time.time() + timeout
        while True:
            remaining = deadline - time.time()
            if remaining <= 0:
                raise McpError(f"timeout waiting for {method}")
            try:
                line = self._lines.get(timeout=remaining)
            except queue.Empty:
                raise McpError(f"timeout waiting for {method}") from None
            try:
                msg = json.loads(line)
            except json.JSONDecodeError:
                continue  # stray non-JSON noise
            if msg.get("id") != rid:
                continue
            if "error" in msg:
                err = msg["error"]
                raise McpError(f"{err.get('message')} (code {err.get('code')})")
            return msg.get("result")

    # -- convenience --------------------------------------------------------
    def initialize(self):
        res = self.request("initialize", {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "qsys-demo-client", "version": "1.0"},
        })
        self.notify("notifications/initialized")
        return res

    def call(self, name: str, arguments: dict | None = None, timeout: float = 180.0):
        """Call a tool and return its structured payload."""
        res = self.request("tools/call", {"name": name, "arguments": arguments or {}}, timeout=timeout)
        if res.get("isError"):
            text = " ".join(c.get("text", "") for c in res.get("content", []))
            raise McpError(text)
        self._last_content = res.get("content")
        if res.get("structuredContent") is not None:
            return res["structuredContent"]
        # Fall back to parsing the single text content block.
        texts = [c.get("text", "") for c in res.get("content", []) if c.get("type") == "text"]
        if len(texts) == 1:
            try:
                return json.loads(texts[0])
            except json.JSONDecodeError:
                return texts[0]
        return res.get("content")

    def read_resource(self, uri: str):
        res = self.request("resources/read", {"uri": uri})
        return "".join(c.get("text", "") for c in res.get("contents", []))

    def close(self):
        try:
            self.proc.stdin.close()
        except Exception:
            pass
        try:
            self.proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            self.proc.kill()

    @property
    def stderr_text(self) -> str:
        return "\n".join(self._stderr)

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
