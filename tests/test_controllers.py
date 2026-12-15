from PySide6.QtTest import QSignalSpy, QTest

from headunit.ui.shell import ShellController


def test_volume_vertical_slice_and_restart(qt_app, tmp_path):
    path = tmp_path / "preferences.json"
    shell = ShellController(path, start_timer=False)
    spy = QSignalSpy(shell._audio.changed)
    shell._audio.setVolume(67)
    assert shell.audio_service.state.volume == 67
    assert shell._audio.state["volume"] == 67
    assert spy.count() == 1
    shell._preferences.setTheme("light")
    shell.setMaintenance(True)
    shell.close()
    restored = ShellController(path, start_timer=False)
    assert restored._audio.state["volume"] == 67
    assert restored._preferences.state["theme"] == "light"
    assert not restored.maintenance
    restored.close()


def test_shell_fault_isolation_and_freshness(qt_app, tmp_path):
    shell = ShellController(tmp_path / "preferences.json", start_timer=False)
    shell._media.togglePlay()
    shell.carplayScenario("attach")
    shell.advance(1)
    shell.carplayScenario("fail")
    shell.advance(1)
    assert shell.media_service.state.position == 2
    assert shell.carplay_service.state.state == "error"
    shell.setTelemetryMode("frozen")
    shell.advance(2)
    assert shell._vehicle.state["speed"]["display"] == "—"
    shell.setTelemetryMode("offline")
    assert shell._vehicle.state["speed"]["quality"] == "unavailable"
    shell.setTelemetryMode("live")
    shell._preferences.setUnits("imperial")
    assert shell._vehicle.state["speed"]["unit"] == "mph"
    assert shell._vehicle.state["coolant"]["unit"] == "°F"
    shell.setServiceAvailable("audio", False)
    shell._audio.setVolume(80)
    assert "unavailable" in shell.notice
    assert shell._audio.state["volume"] == 35
    shell.close()


def test_live_timer_publishes_without_manual_advancement(qt_app, tmp_path):
    shell = ShellController(tmp_path / "preferences.json")
    initial = shell.vehicle_service.state[0]
    shell._media.togglePlay()
    QTest.qWait(350)
    assert shell.vehicle_service.state[0].timestamp > initial.timestamp
    assert shell.vehicle_service.state[0].value != initial.value
    assert shell.media_service.state.position > 0
    shell.close()
