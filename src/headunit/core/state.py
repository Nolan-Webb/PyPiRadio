"""Immutable service state and a small synchronous subscription contract.

Simulation publishes on the Qt event loop. Future IPC adapters must marshal received
state onto that thread; observers must not perform I/O or long-running work.
"""

from collections.abc import Callable
from dataclasses import dataclass
from enum import StrEnum
from typing import Generic, TypeVar

T = TypeVar("T")


class Observable(Generic[T]):
    def __init__(self, state: T) -> None:
        self._state = state
        self._listeners: list[Callable[[], None]] = []

    @property
    def state(self) -> T:
        return self._state

    def subscribe(self, listener: Callable[[], None]) -> Callable[[], None]:
        self._listeners.append(listener)
        return lambda: self._listeners.remove(listener)

    def publish(self, state: T) -> None:
        if state != self._state:
            self._state = state
            for listener in tuple(self._listeners):
                listener()


class ServiceError(RuntimeError):
    """An expected user-facing service failure."""


@dataclass(frozen=True)
class AudioState:
    volume: int = 35
    muted: bool = False
    available: bool = True
    output: str = "Simulated DAC"
    input: str = "Simulated microphone"


@dataclass(frozen=True)
class Track:
    title: str
    artist: str
    duration: float


@dataclass(frozen=True)
class MediaState:
    source: str
    track: Track
    capabilities: frozenset[str]
    playing: bool = False
    position: float = 0
    available: bool = True


class Quality(StrEnum):
    SIMULATED = "simulated"
    STALE = "stale"
    UNAVAILABLE = "unavailable"
    INVALID = "invalid"


@dataclass(frozen=True)
class VehicleSignal:
    id: str
    value: float | None
    unit: str
    timestamp: float
    source: str = "simulation"
    valid: bool = True
    available: bool = True

    def quality(self, now: float, stale_after: float = 1.5) -> Quality:
        if not self.available:
            return Quality.UNAVAILABLE
        if not self.valid or self.value is None:
            return Quality.INVALID
        if now - self.timestamp > stale_after:
            return Quality.STALE
        return Quality.SIMULATED


class CarPlayState(StrEnum):
    UNAVAILABLE = "unavailable"
    INITIALIZING = "initializing"
    READY = "ready"
    PAIRING = "pairing"
    CONNECTING = "connecting"
    CONNECTED = "connected"
    DISCONNECTED = "disconnected"
    RECONNECTING = "reconnecting"
    ERROR = "error"


@dataclass(frozen=True)
class CarPlayStatus:
    state: CarPlayState = CarPlayState.UNAVAILABLE
    detail: str = "No simulated adapter. Add one to explore the connection flow."
