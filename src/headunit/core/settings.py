"""Validated preferences with atomic, serialized writes off the UI thread."""

import json
import os
import tempfile
from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass(frozen=True)
class Preferences:
    version: int = 1
    theme: str = "dark"
    volume: int = 35
    units: str = "metric"
    animations: bool = True

    def __post_init__(self) -> None:
        if type(self.version) is not int or self.version != 1:
            raise ValueError("Unsupported preferences version")
        if self.theme not in ("dark", "light"):
            raise ValueError("Theme must be dark or light")
        if type(self.volume) is not int or not 0 <= self.volume <= 100:
            raise ValueError("Volume must be an integer from 0 to 100")
        if self.units not in ("metric", "imperial"):
            raise ValueError("Units must be metric or imperial")
        if type(self.animations) is not bool:
            raise ValueError("Animations must be boolean")


class SettingsStore:
    def __init__(self, path: Path) -> None:
        self.path = path
        self.error = ""
        self._executor = ThreadPoolExecutor(max_workers=1, thread_name_prefix="preferences")
        self._pending: list[Future[None]] = []

    def load(self) -> Preferences:
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                raise ValueError("Preferences must be an object")
            return Preferences(**data)
        except FileNotFoundError:
            return Preferences()
        except (OSError, ValueError, TypeError) as exc:
            self.error = f"Preferences could not be loaded; using defaults ({type(exc).__name__})."
            return Preferences()

    def save(self, preferences: Preferences) -> None:
        self._pending.append(self._executor.submit(self._write, preferences))

    def poll(self) -> str:
        pending = []
        for future in self._pending:
            if future.done():
                try:
                    future.result()
                except OSError as exc:
                    self.error = f"Preferences could not be saved ({type(exc).__name__})."
            else:
                pending.append(future)
        self._pending = pending
        return self.error

    def _write(self, preferences: Preferences) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        descriptor, temporary = tempfile.mkstemp(prefix=".preferences-", dir=self.path.parent)
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
                json.dump(asdict(preferences), stream, indent=2)
                stream.write("\n")
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temporary, self.path)
        finally:
            Path(temporary).unlink(missing_ok=True)

    def close(self) -> None:
        self._executor.shutdown(wait=True)
        self.poll()
