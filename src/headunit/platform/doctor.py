"""Read-only platform report. It neither configures devices nor opens a CAN socket."""

import argparse
import json
import os
import platform
import shutil
import subprocess
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

PROBES: dict[str, tuple[str, ...]] = {
    "compositor": ("labwc", "--version"),
    "audio_graph": ("wpctl", "status"),
    "pipewire": ("systemctl", "--user", "is-active", "pipewire"),
    "wireplumber": ("systemctl", "--user", "is-active", "wireplumber"),
    "network": ("nmcli", "-t", "-f", "STATE,CONNECTIVITY", "general"),
    "bluetooth": ("systemctl", "is-active", "bluetooth"),
    "usb": ("lsusb",),
    "graphics": ("ls", "-l", "/dev/dri"),
}


def probe(name: str) -> dict[str, object]:
    """Only developer-defined read-only argv lists can be executed."""
    command = PROBES[name]
    executable = shutil.which(command[0])
    if executable is None:
        return {"status": "missing", "tool": command[0]}
    try:
        result = subprocess.run(
            [executable, *command[1:]],
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
            shell=False,
        )
        return {
            "status": "ok" if result.returncode == 0 else "unavailable",
            "returncode": result.returncode,
            "output": result.stdout.strip()[:12000],
            "error": result.stderr.strip()[:2000],
        }
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"status": "error", "reason": type(exc).__name__}


def collect(*, include_probes: bool = False) -> dict[str, object]:
    try:
        qt_version = version("PySide6-Essentials")
    except PackageNotFoundError:
        qt_version = "not installed"
    report: dict[str, object] = {
        "schema": 1,
        "os": platform.system(),
        "release": platform.release(),
        "architecture": platform.machine(),
        "python": platform.python_version(),
        "libc": platform.libc_ver(),
        "pyside6_essentials": qt_version,
        "session": {
            "type": os.environ.get("XDG_SESSION_TYPE", "unknown"),
            "wayland_display_present": bool(os.environ.get("WAYLAND_DISPLAY")),
            "session_bus_present": bool(os.environ.get("DBUS_SESSION_BUS_ADDRESS")),
        },
        "hardware_verification": "pending",
        "note": "Installed tools and available device nodes do not prove functional hardware.",
    }
    if platform.system() == "Linux":
        for key, path in {
            "os_release": "/etc/os-release",
            "model": "/proc/device-tree/model",
            "temperature_millidegrees": "/sys/class/thermal/thermal_zone0/temp",
        }.items():
            try:
                report[key] = Path(path).read_text().strip("\x00\n")
            except OSError:
                report[key] = "unavailable"
        if include_probes:
            report["probes"] = {name: probe(name) for name in PROBES}
    elif include_probes:
        report["probes"] = {"status": "not applicable on this OS"}
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probes", action="store_true", help="Run bounded read-only Linux probes")
    args = parser.parse_args()
    print(json.dumps(collect(include_probes=args.probes), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
