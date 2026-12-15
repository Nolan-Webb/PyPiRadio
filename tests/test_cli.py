import pytest

from headunit.app import main


def test_hardware_mode_cannot_silently_select_simulation(monkeypatch):
    monkeypatch.setattr("sys.argv", ["headunit", "--mode", "hardware"])
    with pytest.raises(SystemExit) as result:
        main()
    assert result.value.code == 2
