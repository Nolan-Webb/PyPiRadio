import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

import pytest

from headunit.platform.doctor import collect, probe


def test_doctor_does_not_probe_by_default(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("Unexpected subprocess")

    monkeypatch.setattr("headunit.platform.doctor.probe", forbidden)
    report = collect()
    assert report["hardware_verification"] == "pending"
    assert "probes" not in report


def test_probe_timeout_and_allowlist(monkeypatch):
    monkeypatch.setattr("shutil.which", lambda name: name)

    def timeout(*args, **kwargs):
        assert kwargs["shell"] is False
        assert kwargs["timeout"] == 5
        raise subprocess.TimeoutExpired(args[0], 5)

    monkeypatch.setattr(subprocess, "run", timeout)
    assert probe("compositor") == {"status": "error", "reason": "TimeoutExpired"}
    with pytest.raises(KeyError):
        probe("arbitrary command")


def test_session_template_well_formed_and_simulation_only():
    root = Path(__file__).resolve().parents[1] / "platform" / "raspberry-pi"
    config = ET.parse(root / "labwc" / "rc.xml")
    assert config.find(".//query").attrib["identifier"] == "aperture-headunit"
    service = (root / "systemd" / "aperture-shell.service").read_text()
    assert "--mode simulation" in service
    assert "StartLimitBurst=3" in service
    assert "User=root" not in service
