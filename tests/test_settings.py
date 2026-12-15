import json
from dataclasses import replace

import pytest

from headunit.core.settings import Preferences, SettingsStore


@pytest.mark.parametrize(
    "changes",
    [
        {"volume": -1},
        {"volume": True},
        {"volume": 101},
        {"theme": "auto"},
        {"units": "furlongs"},
        {"version": 2},
        {"animations": "yes"},
    ],
)
def test_invalid_preferences(changes):
    with pytest.raises(ValueError):
        Preferences(**changes)


def test_atomic_serialized_persistence(tmp_path):
    path = tmp_path / "nested" / "preferences.json"
    store = SettingsStore(path)
    assert store.load() == Preferences()
    for volume in range(10):
        store.save(replace(Preferences(), volume=volume, theme="light", units="imperial"))
    store.close()
    restored = SettingsStore(path)
    assert restored.load() == Preferences(volume=9, theme="light", units="imperial")
    restored.close()
    assert json.loads(path.read_text())["volume"] == 9
    assert not list(path.parent.glob(".preferences-*"))


@pytest.mark.parametrize("contents", ["{broken", "[]", '{"volume": 200}', '{"unknown": 1}'])
def test_invalid_file_preserved_and_error_reported(tmp_path, contents):
    path = tmp_path / "preferences.json"
    path.write_text(contents)
    store = SettingsStore(path)
    assert store.load() == Preferences()
    assert "could not be loaded" in store.error
    store.close()
    assert path.read_text() == contents


def test_write_failure_keeps_previous_file(tmp_path, monkeypatch):
    path = tmp_path / "preferences.json"
    path.write_text('{"volume": 20}')
    store = SettingsStore(path)

    def fail(*args):
        raise PermissionError("test denied")

    monkeypatch.setattr("headunit.core.settings.os.replace", fail)
    store.save(Preferences(volume=90))
    store.close()
    assert "could not be saved" in store.error
    assert json.loads(path.read_text())["volume"] == 20
    assert not list(tmp_path.glob(".preferences-*"))
