import pytest
from PySide6.QtCore import QCoreApplication, QEvent, QPointF, Qt, qInstallMessageHandler
from PySide6.QtTest import QTest

from headunit.app import create_engine
from headunit.ui.shell import ShellController


@pytest.fixture
def scene(qt_app, tmp_path):
    messages = []
    old_handler = qInstallMessageHandler(lambda kind, context, message: messages.append(message))
    shell = ShellController(tmp_path / "preferences.json", start_timer=False)
    engine = create_engine(shell)
    assert engine.rootObjects(), messages
    window = engine.rootObjects()[0]
    QTest.qWait(80)
    yield shell, engine, window, messages
    window.close()
    engine.deleteLater()
    QCoreApplication.sendPostedEvents(None, QEvent.Type.DeferredDelete)
    shell.close()
    qInstallMessageHandler(old_handler)


def find_item(item, name):
    if item.objectName() == name:
        return item
    for child in item.childItems():
        found = find_item(child, name)
        if found is not None:
            return found
    return None


def click(window, item):
    assert item is not None
    assert item.isVisible() and item.isEnabled()
    center = item.mapToScene(QPointF(item.width() / 2, item.height() / 2)).toPoint()
    QTest.mouseClick(window, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, center)
    QTest.qWait(25)


@pytest.mark.parametrize("size", [(1280, 800), (1024, 600), (800, 480)])
def test_every_screen_loads_at_supported_sizes(scene, size):
    shell, engine, window, messages = scene
    window.resize(*size)
    for page in ("Home", "Media", "Vehicle", "CarPlay", "Applications", "Settings"):
        click(window, find_item(window.contentItem(), "nav" + page))
        assert shell.page == page
        loader = find_item(window.contentItem(), "pageLoader")
        assert loader.property("item") is not None, messages
        assert loader.width() > 0 and loader.height() > 0
    assert not messages


def test_pointer_media_volume_theme_and_home_shortcut(scene):
    shell, engine, window, messages = scene
    click(window, find_item(window.contentItem(), "playButton"))
    assert shell.media_service.state.playing
    slider = find_item(window.contentItem(), "volumeSlider")
    point = slider.mapToScene(QPointF(slider.width() * 0.8, slider.height() / 2)).toPoint()
    QTest.mouseClick(window, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, point)
    assert 70 <= shell.audio_service.state.volume <= 90
    click(window, find_item(window.contentItem(), "navSettings"))
    click(window, find_item(window.contentItem(), "lightThemeButton"))
    assert shell._preferences.state["theme"] == "light"
    play = find_item(window.contentItem(), "playButton")
    icon = play.property("contentItem").childItems()[0]
    assert icon.property("color").isValid()
    assert icon.property("color").name() == "#ffffff"
    QTest.keyClick(window, Qt.Key.Key_Home, Qt.KeyboardModifier.AltModifier)
    QTest.qWait(25)
    assert shell.page == "Home"
    assert not messages


def test_touch_play_and_reactive_telemetry(scene):
    shell, engine, window, messages = scene
    button = find_item(window.contentItem(), "playButton")
    point = button.mapToScene(QPointF(button.width() / 2, button.height() / 2)).toPoint()
    device = QTest.createTouchDevice()
    QTest.touchEvent(window, device).press(0, point, window).commit()
    QTest.touchEvent(window, device).release(0, point, window).commit()
    QTest.qWait(30)
    assert shell.media_service.state.playing
    first = shell._vehicle.state["speed"]["display"]
    shell.advance(3)
    assert shell._vehicle.state["speed"]["display"] != first
    assert not messages
