"""Render all pages through the real Qt scene graph; no reference mockups."""

import argparse
from pathlib import Path

from PySide6.QtCore import QCoreApplication, QEvent, qInstallMessageHandler
from PySide6.QtGui import QGuiApplication
from PySide6.QtQuickControls2 import QQuickStyle
from PySide6.QtTest import QTest

from headunit.app import create_engine
from headunit.ui.shell import ShellController

parser = argparse.ArgumentParser()
parser.add_argument("--output", type=Path, default=Path("artifacts/ui"))
args = parser.parse_args()
args.output.mkdir(parents=True, exist_ok=True)
messages = []
qInstallMessageHandler(lambda kind, context, message: messages.append(message))
app = QGuiApplication([])
QQuickStyle.setStyle("Basic")
shell = ShellController(args.output / "capture-preferences.json", start_timer=False)
shell._preferences.setTheme("dark")
shell._preferences.setAnimations(False)
engine = create_engine(shell)
if not engine.rootObjects():
    raise RuntimeError(messages)
window = engine.rootObjects()[0]
for width, height in [(1280, 800), (1024, 600), (800, 480)]:
    window.resize(width, height)
    for page in ["Home", "Media", "Vehicle", "CarPlay", "Applications", "Settings"]:
        shell.navigate(page)
        QTest.qWait(150)
        image = window.grabWindow()
        if image.isNull():
            raise RuntimeError("Qt did not render a frame")
        image.save(str(args.output / f"{page.lower()}-{width}x{height}.png"))
shell._preferences.setTheme("light")
window.resize(1280, 800)
shell.home()
QTest.qWait(150)
window.grabWindow().save(str(args.output / "home-light.png"))
window.close()
engine.deleteLater()
QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
shell.close()
if messages:
    raise RuntimeError("\n".join(messages))
print(f"Captured 19 views in {args.output.resolve()}")
