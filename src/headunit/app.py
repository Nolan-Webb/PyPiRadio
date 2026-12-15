import argparse
import logging
import signal
import sys
from pathlib import Path

from PySide6.QtCore import QStandardPaths, QTimer, QUrl, qInstallMessageHandler
from PySide6.QtGui import QGuiApplication, QWindow
from PySide6.QtQml import QQmlApplicationEngine
from PySide6.QtQuickControls2 import QQuickStyle

from headunit.core.logging import configure_logging
from headunit.ui.shell import ShellController


def create_engine(controller: ShellController) -> QQmlApplicationEngine:
    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty("shell", controller)
    engine.load(QUrl.fromLocalFile(str(Path(__file__).parent / "qml" / "Main.qml")))
    return engine


def main() -> int:
    parser = argparse.ArgumentParser(description="Aperture automotive shell (simulation only)")
    parser.add_argument("--mode", choices=["simulation"], default="simulation")
    parser.add_argument("--fullscreen", action="store_true")
    parser.add_argument("--settings", type=Path, help="Override the platform preferences path")
    parser.add_argument("--quit-after", type=float, help="Exit after N seconds for smoke checks")
    args = parser.parse_args()
    configure_logging()
    qInstallMessageHandler(lambda kind, context, message: logging.getLogger("qt").warning(message))
    app = QGuiApplication(sys.argv[:1])
    app.setOrganizationName("Aperture")
    app.setApplicationName("Headunit")
    app.setDesktopFileName("aperture-headunit")
    QQuickStyle.setStyle("Basic")
    path = (
        args.settings
        or Path(QStandardPaths.writableLocation(QStandardPaths.StandardLocation.AppConfigLocation))
        / "preferences.json"
    )
    controller = ShellController(path)
    engine = create_engine(controller)
    if not engine.rootObjects():
        controller.close()
        return 1
    root = engine.rootObjects()[0]
    if args.fullscreen:
        root.setProperty("visibility", QWindow.Visibility.FullScreen)
    if args.quit_after is not None:
        QTimer.singleShot(max(1, int(args.quit_after * 1000)), app.quit)
    logging.getLogger(__name__).info(
        "shell_started mode=simulation qt_platform=%s", app.platformName()
    )
    previous_handlers = {
        signum: signal.signal(signum, lambda number, frame: app.quit())
        for signum in (signal.SIGINT, signal.SIGTERM)
    }
    result = app.exec()
    for signum, handler in previous_handlers.items():
        signal.signal(signum, handler)
    controller.close()
    del engine  # Destroy bindings while the context object still exists.
    return result


if __name__ == "__main__":
    raise SystemExit(main())
