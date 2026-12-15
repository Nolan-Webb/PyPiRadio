import math

import pytest

from headunit.core.applications import APPLICATIONS
from headunit.core.state import CarPlayState, Quality, ServiceError, VehicleSignal
from headunit.services.simulation import (
    SimulatedAudio,
    SimulatedCarPlay,
    SimulatedMedia,
    SimulatedVehicle,
    SimulatedWindowManager,
)


def test_volume_subscription_and_outage():
    service = SimulatedAudio()
    observed = []
    unsubscribe = service.subscribe(lambda: observed.append(service.state.volume))
    service.set_volume(72)
    service.set_volume(72)
    assert observed == [72]
    service.toggle_mute()
    assert service.state.muted
    service.set_available(False)
    with pytest.raises(ServiceError):
        service.set_volume(90)
    assert service.state.volume == 72
    service.set_available(True)
    service.set_volume(30)
    unsubscribe()
    service.set_volume(31)
    assert observed[-1] == 30


@pytest.mark.parametrize("value", [-1, 101, True, 1.5])
def test_invalid_volume_rejected(value):
    with pytest.raises(ServiceError):
        SimulatedAudio().set_volume(value)


def test_playback_clock_transport_and_radio_capabilities():
    media = SimulatedMedia()
    media.tick(20)
    assert media.state.position == 0
    media.toggle_play()
    media.tick(4)
    assert media.state.position == 4
    original = media.state.track
    media.next()
    assert media.state.track != original
    media.previous()
    assert media.state.track == original
    media.seek(999)
    assert media.state.position == media.state.track.duration
    media.tick(1)
    assert media.state.track != original
    with pytest.raises(ServiceError):
        media.seek(math.nan)
    media.select_source("radio")
    assert media.state.capabilities == {"play"}
    with pytest.raises(ServiceError):
        media.next()
    with pytest.raises(ServiceError):
        media.seek(20)


def test_media_outage_stops_playback_and_recovers():
    media = SimulatedMedia()
    media.toggle_play()
    media.tick(2)
    media.set_available(False)
    media.tick(10)
    assert media.state.position == 2
    assert not media.state.playing
    with pytest.raises(ServiceError):
        media.toggle_play()
    with pytest.raises(ServiceError):
        media.select_source("radio")
    media.set_available(True)
    media.toggle_play()
    media.tick(1)
    assert media.state.position == 3


def test_telemetry_fresh_stale_and_missing_are_distinct():
    vehicle = SimulatedVehicle()
    vehicle.tick(0)
    first = vehicle.state[0]
    vehicle.tick(1)
    assert vehicle.state[0].value != first.value
    vehicle.set_mode("frozen")
    vehicle.tick(5)
    assert vehicle.state[0].timestamp == 1
    assert vehicle.state[0].quality(5) == Quality.STALE
    vehicle.set_mode("offline")
    vehicle.tick(6)
    assert vehicle.state[0].value is None
    assert vehicle.state[0].quality(6) == Quality.UNAVAILABLE
    vehicle.set_mode("live")
    vehicle.tick(7)
    assert vehicle.state[0].quality(7) == Quality.SIMULATED
    assert VehicleSignal("test", None, "", 0).quality(0) == Quality.INVALID
    assert VehicleSignal("test", 0, "", 0).quality(0) == Quality.SIMULATED


def test_carplay_full_lifecycle_and_removal_cancels_pending_connection():
    carplay = SimulatedCarPlay()
    with pytest.raises(ServiceError):
        carplay.connect()
    carplay.attach()
    assert carplay.state.state == CarPlayState.INITIALIZING
    carplay.tick(1)
    assert carplay.state.state == CarPlayState.READY
    carplay.connect()
    assert carplay.state.state == CarPlayState.PAIRING
    carplay.tick(1)
    assert carplay.state.state == CarPlayState.CONNECTING
    carplay.tick(1)
    assert carplay.state.state == CarPlayState.CONNECTED
    carplay.fail()
    assert carplay.state.state == CarPlayState.ERROR
    carplay.connect()
    assert carplay.state.state == CarPlayState.RECONNECTING
    carplay.tick(1)
    carplay.tick(1)
    carplay.disconnect()
    assert carplay.state.state == CarPlayState.DISCONNECTED
    carplay.connect()
    carplay.detach()
    carplay.tick(10)
    assert carplay.state.state == CarPlayState.UNAVAILABLE


def test_registry_and_maintenance_gate():
    assert len({a.id for a in APPLICATIONS}) == len(APPLICATIONS)
    windows = SimulatedWindowManager()
    with pytest.raises(ServiceError, match="maintenance"):
        windows.launch("terminal", maintenance=False)
    assert "No external process" in windows.launch("terminal", maintenance=True)
    with pytest.raises(ServiceError):
        windows.launch("cmd /c anything", maintenance=True)
