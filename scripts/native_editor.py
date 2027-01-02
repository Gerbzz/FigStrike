"""One authenticated, isolated FigStrike process for native smoke tests."""

from __future__ import annotations

import json
import os
from pathlib import Path
import secrets
import socket
import subprocess
import time


class NativeEditor:
    def __init__(self, executable: Path, output: Path, project: Path | None = None, log_name: str = "native.log"):
        with socket.socket() as probe:
            probe.bind(("127.0.0.1", 0))
            port = probe.getsockname()[1]
        self.output = output
        (output / "config").mkdir(parents=True, exist_ok=True)
        self.log = (output / log_name).open("wb")
        self.token = secrets.token_hex(32)
        env = dict(
            os.environ,
            FIGCRAFT_CONTROL_TOKEN=self.token,
            FIGSTRIKE_CONFIG_DIR=str(output / "config"),
            FIGCRAFT_CONTROL_DIR=str(output / "control"),
        )
        argv = [str(executable), "--fresh", "--control", str(port)]
        if project is not None:
            argv.append(str(project))
        try:
            self.process = subprocess.Popen(argv, env=env, stdout=self.log, stderr=subprocess.STDOUT)
        except OSError:
            self.log.close()
            raise
        self.connection = None
        self.stream = None
        self.next_id = 0
        try:
            for _ in range(60):
                if self.process.poll() is not None:
                    raise RuntimeError(f"native editor exited: {self.process.returncode}")
                try:
                    self.connection = socket.create_connection(("127.0.0.1", port), timeout=2)
                    self.connection.settimeout(65)
                    self.stream = self.connection.makefile("rwb")
                    self.call("ui.inspect")
                    self.call("ui.set", {"theme": "dark"})
                    break
                except OSError:
                    self.disconnect()
                    time.sleep(1)
            else:
                raise RuntimeError("native editor did not become ready")
        except BaseException:
            self.close()
            raise

    def call(self, method: str, params: dict | None = None):
        request_id = self.next_id
        self.next_id += 1
        request = {"id": request_id, "method": method, "params": params or {}, "token": self.token}
        self.stream.write((json.dumps(request) + "\n").encode())
        self.stream.flush()
        line = self.stream.readline()
        if not line:
            raise ConnectionError(f"native editor closed the control channel during {method}")
        reply = json.loads(line)
        if reply.get("id") != request_id or not reply.get("ok"):
            raise RuntimeError(f"{method}: {reply}")
        return reply["result"]

    def command(self, command: str, params: dict | None = None):
        return self.call("engine.execute", {"command": command, "params": params or {}})

    def node(self, node_id: int, depth: int = 1):
        return self.call("node.get", {"id": node_id, "depth": depth})

    def disconnect(self):
        if self.stream is not None:
            self.stream.close()
            self.stream = None
        if self.connection is not None:
            self.connection.close()
            self.connection = None

    def close(self):
        self.disconnect()
        if self.process.poll() is None:
            self.process.terminate()
            try:
                self.process.wait(timeout=10)
            except subprocess.TimeoutExpired:
                self.process.kill()
                self.process.wait(timeout=10)
        self.log.close()
