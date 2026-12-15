"""Deterministic simulation. No sockets, devices, subprocesses or hardware fallback."""

import math
from dataclasses import replace

from headunit.core.applications import application
from headunit.core.state import (
    AudioState,
    CarPlayState,
    CarPlayStatus,
    MediaState,
    Observable,
    ServiceError,
    Track,
    VehicleSignal,
)

TRACKS = (
    Track("Coastline", "Aperture Sessions", 224),
    Track("After the rain", "The Midnight Route", 198),
    Track("Open horizon", "Parallel Lines", 247),
)


class SimulatedAudio(Observable[AudioState]):
    def __init__(self, volume: int = 35) -> None:
        super().__init__(AudioState(volume=volume))

    def set_volume(self, volume: int) -> None:
        if not self.state.available:
            raise ServiceError("Audio service is unavailable. Restore it in Settings.")
        if type(volume) is not int or not 0 <= volume <= 100:
            raise ServiceError("Volume must be from 0 to 100.")
        self.publish(replace(self.state, volume=volume))

    def toggle_mute(self) -> None:
        if not self.state.available:
            raise ServiceError("Audio service is unavailable.")
        self.publish(replace(self.state, muted=not self.state.muted))

    def set_available(self, available: bool) -> None:
        self.publish(replace(self.state, available=available))


class SimulatedMedia(Observable[MediaState]):
    def __init__(self) -> None:
        self._index = 0
        super().__init__(MediaState("library", TRACKS[0], frozenset({"play", "skip", "seek"})))

    def _require(self, capability: str) -> None:
        if not self.state.available:
            raise ServiceError("Media service is unavailable. Restore it in Settings.")
        if capability not in self.state.capabilities:
            raise ServiceError("This source does not support that control.")

    def toggle_play(self) -> None:
        self._require("play")
        self.publish(replace(self.state, playing=not self.state.playing))

    def next(self) -> None:
        self._skip(1)

    def previous(self) -> None:
        self._skip(-1)

    def _skip(self, offset: int) -> None:
        self._require("skip")
        self._index = (self._index + offset) % len(TRACKS)
        self.publish(replace(self.state, track=TRACKS[self._index], position=0))

    def seek(self, position: float) -> None:
        self._require("seek")
        if not math.isfinite(position):
            raise ServiceError("Invalid playback position.")
        self.publish(replace(self.state, position=max(0, min(position, self.state.track.duration))))

    def select_source(self, source: str) -> None:
        self._require("play")
        if source == "library":
            self.publish(
                MediaState(source, TRACKS[self._index], frozenset({"play", "skip", "seek"}))
            )
        elif source == "radio":
            self.publish(
                MediaState(
                    source, Track("Night drive radio", "Demo live stream", 0), frozenset({"play"})
                )
            )
        else:
            raise ServiceError("Unknown media source.")

    def tick(self, elapsed: float) -> None:
        if self.state.available and self.state.playing:
            position = self.state.position + max(0, elapsed)
            if self.state.track.duration and position >= self.state.track.duration:
                self.next()
            else:
                self.publish(replace(self.state, position=position))

    def set_available(self, available: bool) -> None:
        self.publish(replace(self.state, available=available, playing=False))


class SimulatedVehicle(Observable[tuple[VehicleSignal, ...]]):
    def __init__(self) -> None:
        super().__init__(())
        self.mode = "live"

    def set_mode(self, mode: str) -> None:
        if mode not in {"live", "frozen", "offline"}:
            raise ServiceError("Unknown telemetry scenario.")
        self.mode = mode

    def tick(self, now: float) -> None:
        if self.mode == "frozen":
            return
        values = (
            ("speed", 68 + 24 * math.sin(now / 8), "km/h"),
            ("rpm", 2400 + 1100 * math.sin(now / 5), "rpm"),
            ("coolant", 88 + 3 * math.sin(now / 30), "°C"),
            ("battery", 14.1 + 0.2 * math.sin(now / 11), "V"),
        )
        self.publish(
            tuple(
                VehicleSignal(
                    key,
                    value if self.mode == "live" else None,
                    unit,
                    now,
                    available=self.mode == "live",
                )
                for key, value, unit in values
            )
        )


class SimulatedCarPlay(Observable[CarPlayStatus]):
    _progression = {
        CarPlayState.INITIALIZING: CarPlayState.READY,
        CarPlayState.PAIRING: CarPlayState.CONNECTING,
        CarPlayState.CONNECTING: CarPlayState.CONNECTED,
        CarPlayState.RECONNECTING: CarPlayState.CONNECTING,
    }

    def __init__(self) -> None:
        super().__init__(CarPlayStatus())
        self._elapsed = 0.0

    def _set(self, state: CarPlayState, detail: str = "") -> None:
        self._elapsed = 0
        self.publish(
            CarPlayStatus(
                state,
                detail
                or {
                    CarPlayState.READY: "Simulated adapter ready. Pair a demo phone.",
                    CarPlayState.CONNECTED: "Demo phone connected. No real CarPlay video or audio.",
                    CarPlayState.UNAVAILABLE: (
                        "Simulated adapter removed. The rest of the shell stays available."
                    ),
                    CarPlayState.ERROR: "Simulated receiver failure. Retry to reconnect.",
                }.get(state, f"Simulated receiver: {state.value}."),
            )
        )

    def attach(self) -> None:
        self._set(CarPlayState.INITIALIZING)

    def detach(self) -> None:
        self._set(CarPlayState.UNAVAILABLE)

    def connect(self) -> None:
        if self.state.state == CarPlayState.READY:
            self._set(CarPlayState.PAIRING)
        elif self.state.state in {CarPlayState.DISCONNECTED, CarPlayState.ERROR}:
            self._set(CarPlayState.RECONNECTING)
        else:
            raise ServiceError("Add an adapter and wait until it is ready before pairing.")

    def disconnect(self) -> None:
        if self.state.state == CarPlayState.UNAVAILABLE:
            raise ServiceError("No adapter is present.")
        self._set(CarPlayState.DISCONNECTED)

    def fail(self) -> None:
        if self.state.state == CarPlayState.UNAVAILABLE:
            raise ServiceError("Add a simulated adapter first.")
        self._set(CarPlayState.ERROR)

    def tick(self, elapsed: float) -> None:
        self._elapsed += max(0, elapsed)
        if self._elapsed >= 1 and self.state.state in self._progression:
            self._set(self._progression[self.state.state])


class SimulatedWindowManager:
    def launch(self, app_id: str, *, maintenance: bool) -> str:
        try:
            entry = application(app_id)
        except ValueError as exc:
            raise ServiceError(str(exc)) from exc
        if entry.maintenance and not maintenance:
            raise ServiceError("Enable the simulation maintenance session in Settings first.")
        if entry.kind != "external":
            raise ServiceError("This application is managed by shell navigation.")
        return f"Simulated launch: {entry.name}. No external process was started."

    def home(self) -> str:
        return "Returned to the simulation shell."
