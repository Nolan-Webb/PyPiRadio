"""Reactive Qt adapters. Commands cross typed service interfaces, never a shell."""

from collections.abc import Callable
from dataclasses import asdict, replace
from typing import TypedDict, Unpack

from PySide6.QtCore import Property, QObject, QTimer, Signal, Slot

from headunit.core.contracts import AudioService, CarPlayService, MediaService, VehicleService
from headunit.core.settings import SettingsStore
from headunit.core.state import Quality, ServiceError


class PreferenceChanges(TypedDict, total=False):
    theme: str
    volume: int
    units: str
    animations: bool


class Controller(QObject):
    error = Signal(str)

    def perform(self, command: Callable[[], None]) -> None:
        try:
            command()
        except ServiceError as exc:
            self.error.emit(str(exc))


class AudioController(Controller):
    changed = Signal()

    def __init__(self, service: AudioService, parent: QObject) -> None:
        super().__init__(parent)
        self.service = service
        service.subscribe(self.changed.emit)

    @Property(dict, notify=changed)
    def state(self) -> dict[str, object]:
        return asdict(self.service.state)

    @Slot(int)
    def setVolume(self, volume: int) -> None:
        self.perform(lambda: self.service.set_volume(volume))

    @Slot()
    def toggleMute(self) -> None:
        self.perform(self.service.toggle_mute)


class MediaController(Controller):
    changed = Signal()

    def __init__(self, service: MediaService, parent: QObject) -> None:
        super().__init__(parent)
        self.service = service
        service.subscribe(self.changed.emit)

    @Property(dict, notify=changed)
    def state(self) -> dict[str, object]:
        current = self.service.state
        return {
            "title": current.track.title,
            "artist": current.track.artist,
            "duration": current.track.duration,
            "position": current.position,
            "source": current.source,
            "playing": current.playing,
            "available": current.available,
            "canPlay": "play" in current.capabilities,
            "canSkip": "skip" in current.capabilities,
            "canSeek": "seek" in current.capabilities,
        }

    @Slot()
    def togglePlay(self) -> None:
        self.perform(self.service.toggle_play)

    @Slot()
    def next(self) -> None:
        self.perform(self.service.next)

    @Slot()
    def previous(self) -> None:
        self.perform(self.service.previous)

    @Slot(float)
    def seek(self, position: float) -> None:
        self.perform(lambda: self.service.seek(position))

    @Slot(str)
    def selectSource(self, source: str) -> None:
        self.perform(lambda: self.service.select_source(source))


class PreferencesController(Controller):
    changed = Signal()

    def __init__(self, store: SettingsStore, parent: QObject) -> None:
        super().__init__(parent)
        self.store = store
        self.preferences = store.load()
        self._dirty = False
        self._debounce = QTimer(self)
        self._debounce.setSingleShot(True)
        self._debounce.setInterval(400)
        self._debounce.timeout.connect(self.flush)

    @Property(dict, notify=changed)
    def state(self) -> dict[str, object]:
        return asdict(self.preferences)

    def update(self, **changes: Unpack[PreferenceChanges]) -> None:
        try:
            updated = replace(self.preferences, **changes)
        except (ValueError, TypeError) as exc:
            self.error.emit(str(exc))
            return
        if self.preferences != updated:
            self.preferences = updated
            self._dirty = True
            self.changed.emit()
            self._debounce.start()

    @Slot(str)
    def setTheme(self, theme: str) -> None:
        self.update(theme=theme)

    @Slot(str)
    def setUnits(self, units: str) -> None:
        self.update(units=units)

    @Slot(bool)
    def setAnimations(self, enabled: bool) -> None:
        self.update(animations=enabled)

    def flush(self) -> None:
        self._debounce.stop()
        if self._dirty:
            self.store.save(self.preferences)
            self._dirty = False


class VehicleController(Controller):
    changed = Signal()

    def __init__(
        self, service: VehicleService, preferences: PreferencesController, parent: QObject
    ) -> None:
        super().__init__(parent)
        self.service = service
        self.preferences = preferences
        self.now = 0.0
        preferences.changed.connect(self.changed.emit)
        service.subscribe(self.changed.emit)

    @Property(dict, notify=changed)
    def state(self) -> dict[str, object]:
        result: dict[str, object] = {}
        for signal in self.service.state:
            quality = signal.quality(self.now)
            value = signal.value
            unit = signal.unit
            if self.preferences.preferences.units == "imperial" and value is not None:
                if signal.id == "speed":
                    value /= 1.609344
                    unit = "mph"
                elif signal.id == "coolant":
                    value = value * 9 / 5 + 32
                    unit = "°F"
            result[signal.id] = {
                "value": value,
                "display": (f"{value:.1f}" if signal.id == "battery" else f"{value:.0f}")
                if value is not None and quality == Quality.SIMULATED
                else "—",
                "unit": unit,
                "quality": quality.value,
                "source": signal.source,
                "timestamp": signal.timestamp,
            }
        return result

    def refresh(self, now: float) -> None:
        self.now = now
        self.changed.emit()


class CarPlayController(Controller):
    changed = Signal()

    def __init__(self, service: CarPlayService, parent: QObject) -> None:
        super().__init__(parent)
        self.service = service
        service.subscribe(self.changed.emit)

    @Property(dict, notify=changed)
    def state(self) -> dict[str, object]:
        current = self.service.state
        return {"status": current.state.value, "detail": current.detail}

    @Slot()
    def connectPhone(self) -> None:
        self.perform(self.service.connect)

    @Slot()
    def disconnectPhone(self) -> None:
        self.perform(self.service.disconnect)
