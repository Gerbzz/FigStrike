"""Exercise a real FigStrike desktop session, keyboard edit, save, and reopen."""

from __future__ import annotations

import json
from pathlib import Path
import sys

from native_editor import NativeEditor


APP = Path(sys.argv[1]).resolve()
OUT = Path(sys.argv[2]).resolve()
OUT.mkdir(parents=True, exist_ok=True)
DOCUMENT = OUT / "native-edited.figcraft"
SCREENSHOT = OUT / "native-edited.png"


assert APP.is_file(), APP
desktop = NativeEditor(APP, OUT, None, "native-first-launch.log")
try:
    desktop.command("file.new", {"name": "Windows native edit proof"})
    desktop.call("ui.set", {"home": False, "focusRegion": "canvas"})
    frame_id = desktop.command("frame.create", {"x": 0, "y": 0, "width": 640, "height": 420, "name": "Proof frame"})["id"]
    rect_id = desktop.command(
        "shape.rectangle",
        {"parent": frame_id, "x": 50, "y": 60, "width": 140, "height": 90, "name": "Keyboard-nudged rectangle"},
    )["id"]
    before = desktop.call("node.get", {"id": rect_id})
    assert before["x"] == 50 and before["y"] == 60 and before["width"] == 140, before
    # This goes through the native UI shortcut handler and current canvas selection.
    desktop.call("ui.key", {"key": "ArrowRight"})
    edited = desktop.call("node.get", {"id": rect_id})
    assert edited["x"] > before["x"] and edited["y"] == before["y"], (before, edited)
    saved = desktop.command("file.saveAs", {"path": str(DOCUMENT)})
    assert DOCUMENT.is_file() and saved["bytes"] == DOCUMENT.stat().st_size, saved
finally:
    desktop.close()

reopened = NativeEditor(APP, OUT, DOCUMENT, "native-reopen.log")
try:
    restored = reopened.call("node.get", {"id": rect_id})
    assert restored["name"] == edited["name"], (edited, restored)
    for key in ("x", "y", "width", "height"):
        assert restored[key] == edited[key], (key, edited, restored)
    ui = reopened.call("ui.inspect")
    assert ui, "the reopened native editor did not provide UI state"
    shot = reopened.call("ui.screenshot", {"path": str(SCREENSHOT)})
    assert SCREENSHOT.is_file() and SCREENSHOT.stat().st_size > 1000, shot
    report = {
        "platform": sys.platform,
        "method": "native desktop control channel with UI keyboard shortcut",
        "file": DOCUMENT.name,
        "fileBytes": DOCUMENT.stat().st_size,
        "frameId": frame_id,
        "rectangleId": rect_id,
        "before": before,
        "edited": edited,
        "reopened": restored,
        "screenshot": {"width": shot["width"], "height": shot["height"], "bytes": SCREENSHOT.stat().st_size},
    }
    (OUT / "native-edit-verification.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))
finally:
    reopened.close()
