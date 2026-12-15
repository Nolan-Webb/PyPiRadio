# Raspberry Pi bench deployment

Status: source bundle and templates prepared; **not run on a Raspberry Pi**.
This guide is a bench procedure, not an automotive power or permanent-install guide.

## Compatibility gate

Use a 64-bit OS and confirm `uname -m` reports `aarch64`. The current official
[Raspberry Pi OS documentation](https://www.raspberrypi.com/documentation/computers/os.html)
identifies Trixie as the latest base. The locked Qt ARM64 wheels require glibc 2.39
or newer; check `ldd --version`. Do not assume Bookworm's glibc can run them, or
upgrade glibc manually. Choose a compatible OS or separately qualify a supported
distro Qt/PySide build with its own lock/dependency policy.

Prefer an existing desktop image for the first graphics/audio tests. A later dedicated
non-root automotive account/session can replace the visible desktop without modifying
the bootloader. Keep SSH and a working alternate console throughout development.

## Install the staged sources

On the development host run `python tools/stage_pi.py`. Transfer the resulting ZIP by
your normal SSH/SCP workflow; do not transfer a Windows `.venv`. Extract it into a new,
empty `~/.local/opt/aperture` directory on the Pi. Verify entries against the included
`MANIFEST.sha256.json` before installation. No device address has been assumed.

Minimum OS dependencies to check through the OS package manager are Python 3.13 with
venv support, labwc, a working D-Bus user session, Mesa EGL/OpenGL/DRM, libxkbcommon,
and installed fonts. PipeWire, WirePlumber, NetworkManager and BlueZ are later
integration prerequisites. On the selected OS first inspect package availability:

```sh
apt-cache policy python3-venv labwc dbus-user-session libegl1 libopengl0 libxkbcommon0 fonts-dejavu-core
apt-cache policy pipewire wireplumber network-manager bluez
```

Package installation requires administrator privileges on the Pi. Install only the
missing prerequisites after checking that report. No privileged installation script
is included or executed on the development machine.

Within the source directory, install uv by an approved package method, then:

```sh
uv sync --locked --no-dev
uv run --locked --no-dev headunit-doctor --probes > bench-report.json
uv run --locked --no-dev headunit --mode simulation
```

From SSH, run diagnostics there; launch the GUI within the local user's active
graphical session. Do not guess `WAYLAND_DISPLAY` or copy another user's bus address.
The doctor reports environment, versions and bounded read-only device/service probes.
It does not infer hardware readiness from the presence of a tool.

## Stage a separate labwc session

Only after the shell renders in the existing graphical session, install the supplied
user-level templates on the Pi, using new directories and reviewing any existing files:

```sh
mkdir -p ~/.config/aperture-labwc ~/.config/systemd/user
cp -i platform/raspberry-pi/labwc/* ~/.config/aperture-labwc/
cp -i platform/raspberry-pi/systemd/* ~/.config/systemd/user/
chmod +x ~/.config/aperture-labwc/autostart ~/.config/aperture-labwc/shutdown
systemctl --user daemon-reload
systemd-analyze --user verify ~/.config/systemd/user/aperture-shell.service ~/.config/systemd/user/aperture-session.target
```

From a local non-root login on an unused VT, with a working user bus:

```sh
labwc -C ~/.config/aperture-labwc
```

The autostart imports the compositor environment before starting the application
target. Shutdown stops that target. These templates do not enable boot autologin,
change the normal desktop configuration, install a display manager, modify firmware,
or configure power/GPIO. Check the installed labwc version against its own manual.
[Session lifecycle reference](https://labwc.github.io/labwc.1.html).

The template binds Super+H to focus/raise the shell by app ID and Alt+Tab to window
switching. It returns to the shell's current page; use its Home button afterward.
Super+Shift+Escape exits this labwc bench session. No terminal shortcut is installed.
External-app return, minimized-window behavior and multi-display behavior must be
verified physically before calling return-to-home reliable. No overlay is provided.

## Logs and recovery

```sh
systemctl --user status aperture-shell.service
journalctl --user -u aperture-shell.service -b
systemctl --user stop aperture-session.target
systemctl --user reset-failed aperture-shell.service
```

The shell has a three-start/60-second restart limit and a three-second restart delay.
Fix a persistent failure before resetting the limit. Stop the session target from SSH
if the UI fails; return to the original desktop/VT. Templates were not enabled under
the default target, so a regular login does not start them automatically.

Next, measure `QSG_INFO=1` renderer output, touch mapping, frame timing, CPU/memory,
temperature/throttling and startup time. Do not force the software renderer for normal
use. Record results in the hardware checklist. Boot branding/autologin and real audio
are gated on those results and a confirmed power/shutdown design.
