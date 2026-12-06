#!/usr/bin/env python3
"""Minimal QEMU QMP helper for capturing screenshots and sending test keys."""

import json
import socket
import sys
import time


class QMPClient:
    def __init__(self, host: str = "127.0.0.1", port: int = 4444) -> None:
        self.sock = socket.create_connection((host, port), timeout=10)
        self.f = self.sock.makefile("rw", encoding="utf-8")
        greeting = self.f.readline()
        self.cmd("qmp_capabilities")

    def cmd(self, execute: str, arguments: dict | None = None) -> dict:
        payload = {"execute": execute}
        if arguments:
            payload["arguments"] = arguments
        self.f.write(json.dumps(payload) + "\n")
        self.f.flush()
        while True:
            line = self.f.readline()
            if not line:
                raise RuntimeError("QMP connection closed")
            msg = json.loads(line)
            if "return" in msg or "error" in msg:
                return msg

    def screendump(self, filename: str) -> dict:
        return self.cmd("screendump", {"filename": filename})

    def send_keys(self, keys: list[str]) -> dict:
        qkeys = [{"type": "qcode", "data": k} for k in keys]
        return self.cmd("send-key", {"keys": qkeys})

    def type_text(self, text: str) -> None:
        special = {
            " ": "spc", "-": "minus", "_": ["shift", "minus"], "/": "slash",
            ".": "dot", ":": ["shift", "semicolon"], ";": "semicolon",
            "&": ["shift", "7"], "|": ["shift", "backslash"], ">": ["shift", "dot"],
            "=": "equal", "\n": "ret",
        }
        for ch in text:
            if ch in special:
                val = special[ch]
                self.send_keys(val if isinstance(val, list) else [val])
            elif ch.isupper():
                self.send_keys(["shift", ch.lower()])
            else:
                self.send_keys([ch])
            time.sleep(0.03)

    def click(self, x_norm: float, y_norm: float) -> dict:
        ax = int(max(0.0, min(1.0, x_norm)) * 32767)
        ay = int(max(0.0, min(1.0, y_norm)) * 32767)
        self.cmd(
            "input-send-event",
            {
                "events": [
                    {"type": "abs", "data": {"axis": "x", "value": ax}},
                    {"type": "abs", "data": {"axis": "y", "value": ay}},
                ]
            },
        )
        time.sleep(0.1)
        self.cmd("input-send-event", {"events": [{"type": "btn", "data": {"down": True, "button": "left"}}]})
        time.sleep(0.08)
        return self.cmd("input-send-event", {"events": [{"type": "btn", "data": {"down": False, "button": "left"}}]})

    def close(self) -> None:
        self.sock.close()


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: qmp-helper.py screendump <path.ppm> | sendkey <k1> [k2...] | click <x_norm> <y_norm>")
        sys.exit(1)
    qmp = QMPClient()
    action = sys.argv[1]
    if action == "screendump":
        print(qmp.screendump(sys.argv[2]))
    elif action == "sendkey":
        print(qmp.send_keys(sys.argv[2:]))
    elif action == "type":
        qmp.type_text(" ".join(sys.argv[2:]) + "\n")
    elif action == "click":
        print(qmp.click(float(sys.argv[2]), float(sys.argv[3])))
    qmp.close()
