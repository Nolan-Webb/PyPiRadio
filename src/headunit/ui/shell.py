import logging
import time
from dataclasses import asdict
from pathlib import Path

from PySide6.QtCore import Property, QObject, QTimer, Signal, Slot

from headunit.core.applications import APPLICATIONS, application
from headunit.core.contracts import WindowManager
from headunit.core.settings import SettingsStore
from headunit.core.state import ServiceError
from headunit.services.simulation import (
    SimulatedAudio,
    SimulatedCarPlay,
    SimulatedMedia,
    SimulatedVehicle,
    SimulatedWindowManager,
)
from headunit.ui.controllers import (
    AudioController,
    CarPlayController,
    Controller,
    MediaController,
    PreferencesController,
    VehicleController,
)

logger = logging.getLogger(__name__)


class ShellController(Controller):
    changed = Signal()
    pageChanged = Signal()
    noticeChanged = Signal()
    maintenanceChanged = Signal()

    def __init__(self, settings_path: Path, *, start_timer: bool = True) -> None:
        super().__init__()
        self._page = "Home"
        self._notice = ""
        self._maintenance = False
        self.store = SettingsStore(settings_path)
        self._preferences = PreferencesController(self.store, self)
        self.audio_service = SimulatedAudio(self._preferences.preferences.volume)
        self.media_service = SimulatedMedia()
        self.vehicle_service = SimulatedVehicle()
        self.carplay_service = SimulatedCarPlay()
        self.windows: WindowManager = SimulatedWindowManager()
        self._audio = AudioController(self.audio_service, self)
        self._media = MediaController(self.media_service, self)
        self._vehicle = VehicleController(self.vehicle_service, self._preferences, self)
        self._carplay = CarPlayController(self.carplay_service, self)
        for controller in (
            self,
            self._audio,
            self._media,
            self._vehicle,
            self._carplay,
            self._preferences,
        ):
            controller.error.connect(self.notify)
        self.audio_service.subscribe(self._persist_volume)
        self._last_tick = time.monotonic()
        self._elapsed = 0.0
        self._reported_store_error = ""
        self.vehicle_service.tick(0)
        self.timer = QTimer(self)
        self.timer.setInterval(100)
        self.timer.timeout.connect(self._tick)
        if start_timer:
            self.timer.start()
        if self.store.error:
            self.notify(self.store.error)

    @Property(QObject, constant=True)
    def audio(self) -> QObject:
        return self._audio

    @Property(QObject, constant=True)
    def media(self) -> QObject:
        return self._media

    @Property(QObject, constant=True)
    def vehicle(self) -> QObject:
        return self._vehicle

    @Property(QObject, constant=True)
    def carplay(self) -> QObject:
        return self._carplay

    @Property(QObject, constant=True)
    def preferences(self) -> QObject:
        return self._preferences

    @Property(list, constant=True)
    def applications(self) -> list[dict[str, object]]:
        return [asdict(entry) for entry in APPLICATIONS]

    @Property(str, notify=pageChanged)
    def page(self) -> str:
        return self._page

    @Property(str, notify=noticeChanged)
    def notice(self) -> str:
        return self._notice

    @Property(bool, notify=maintenanceChanged)
    def maintenance(self) -> bool:
        return self._maintenance

    @Property(str, notify=changed)
    def telemetryMode(self) -> str:
        return self.vehicle_service.mode

    @Slot(str)
    def navigate(self, page: str) -> None:
        if page not in {entry.page for entry in APPLICATIONS if entry.page}:
            self.notify("That page is not registered.")
            return
        if self._page != page:
            self._page = page
            self.pageChanged.emit()

    @Slot(str)
    def launch(self, app_id: str) -> None:
        try:
            entry = application(app_id)
            if entry.kind == "qml":
                self.navigate(entry.page)
            else:
                self.notify(self.windows.launch(app_id, maintenance=self._maintenance))
        except (ValueError, ServiceError) as exc:
            self.notify(str(exc))

    @Slot()
    def home(self) -> None:
        try:
            self.windows.home()
            self.navigate("Home")
        except ServiceError as exc:
            self.notify(str(exc))

    @Slot(bool)
    def setMaintenance(self, enabled: bool) -> None:
        self._maintenance = enabled
        self.maintenanceChanged.emit()

    @Slot(str)
    def setTelemetryMode(self, mode: str) -> None:
        self.perform(lambda: self.vehicle_service.set_mode(mode))
        self.vehicle_service.tick(self._elapsed)
        self.changed.emit()

    @Slot(str)
    def carplayScenario(self, scenario: str) -> None:
        actions = {
            "attach": self.carplay_service.attach,
            "detach": self.carplay_service.detach,
            "fail": self.carplay_service.fail,
        }
        if scenario in actions:
            self.perform(actions[scenario])
        else:
            self.notify("Unknown CarPlay scenario.")

    @Slot(str, bool)
    def setServiceAvailable(self, service: str, available: bool) -> None:
        if service == "audio":
            self.audio_service.set_available(available)
        elif service == "media":
            self.media_service.set_available(available)
        else:
            self.notify("Unknown service.")

    @Slot(str)
    def notify(self, message: str) -> None:
        self._notice = message
        self.noticeChanged.emit()
        if message:
            logger.info("shell_notice: %s", message)

    def _persist_volume(self) -> None:
        self._preferences.update(volume=self.audio_service.state.volume)

    def advance(self, elapsed: float) -> None:
        """Explicit clock advancement also enables deterministic integration tests."""
        self._elapsed += elapsed
        self._vehicle.now = self._elapsed
        self.media_service.tick(elapsed)
        self.vehicle_service.tick(self._elapsed)
        self._vehicle.refresh(self._elapsed)
        self.carplay_service.tick(elapsed)
        error = self.store.poll()
        if error and error != self._reported_store_error:
            self._reported_store_error = error
            self.notify(error)

    def _tick(self) -> None:
        now = time.monotonic()
        self.advance(now - self._last_tick)
        self._last_tick = now

    def close(self) -> None:
        self.timer.stop()
        self._preferences.flush()
        self.store.close()
        if self.store.error:
            logger.error(self.store.error)
