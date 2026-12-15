# Aperture — automotive Linux environment

A native Qt Quick / PySide6 shell for a Raspberry Pi 4 head unit, beginning with a
fully usable desktop **simulation**. Aperture is a working name, not a hardware product.

## Current status

Phase 1 is implemented: Home, Media, Vehicle, CarPlay, Applications and Settings;
persistent navigation/media controls; day/night themes; volume/mute; simulated playback
and source capabilities; live generated telemetry; stale/offline states; CarPlay state
transitions and failure recovery; preferences; structured logs; and automated UI tests.

**No real audio is played. No phone, CAN interface, GPIO or vehicle is controlled.**
Terminal launch is simulated. The executable accepts only `--mode simulation`.
Independent hardware services, real app launching and the appliance boot experience
remain future work. This is not ready for in-vehicle installation.

## Run on this development computer

From this repository in PowerShell:

```powershell
.\.venv\Scripts\headunit.exe --mode simulation --settings .local\preferences.json
```

The environment is already installed. This command keeps development preferences
inside the workspace. Use `--fullscreen` or F11 for fullscreen;
Escape or Alt+Home returns to Home while the shell has focus. Scroll the content
area on smaller displays. These shortcuts do not control other applications.

## Fresh development setup

Use [uv](https://docs.astral.sh/uv/) and Python 3.13. The lockfile includes exact
versions and artifact hashes. Qt is supplied by `PySide6-Essentials` (the official
PySide6 subset containing the modules this application uses); no compiler, web server,
Node.js or database server is required.

```sh
uv sync --locked
uv run --locked headunit --mode simulation
```

Tested here: Windows x64, CPython 3.13.18, PySide6/Qt 6.11.3. The package permits
Python 3.11–3.14; other combinations need verification. Use an isolated CPython
environment: the host Anaconda Python 3.11 failed to load the Qt DLLs in this session.
Linux ARM64 installation is prepared but not physically verified. See
[Pi deployment](docs/deployment/raspberry-pi.md) before choosing an OS image.

## Try the vertical slices

1. Play, pause, skip tracks and move the volume slider. Controls update services,
   immutable state and reactive QML bindings. Mute preserves the volume setting.
2. Media → Demo radio: seeking and track skipping disappear because this source
   does not advertise those capabilities.
3. Vehicle → Freeze feed: after 1.5 seconds, readings become stale and display `—`.
   Disconnect shows unavailable values; Live demo restores the feed.
4. CarPlay → Add adapter → Pair demo phone. Watch initialization, pairing and
   connection states. Inject a receiver crash, retry, or remove the adapter.
5. Settings → Simulation lab: fail/restore audio or media independently.
6. Change theme, units and volume, then close/reopen. Preferences persist. A simulated
   maintenance session enables the terminal-launch demonstration and resets on exit.

These examples do not establish real playback, pairing, parked detection or device health.

## Development checks

```sh
uv run --locked pytest -q
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy
uv run --locked python tools/capture_ui.py
uv run --locked headunit --quit-after 3 --settings .local/smoke.json
```

On this sandboxed Windows host, use the writable temporary directory:

```powershell
.\.venv\Scripts\python.exe -m pytest -q --basetemp .local\pytest
```

Pytest owns and clears its `--basetemp` directory; use a disposable location.
UI tests use Qt's offscreen backend, real pointer/touch events and QML bindings.
The capture script renders through the native windowing backend, creating screenshots
under `artifacts/ui/` at 1280×800, 1024×600 and 800×480 logical pixels. These are
development viewport sizes, not assumptions about the physical touchscreen.

## Architecture

```text
QML screens/components → QObject controllers → typed semantic service contracts
                                               ↓
                               deterministic simulation implementations
```

- `src/headunit/core/`: immutable state, protocols, app registry, validated preferences.
- `src/headunit/services/`: simulation implementations; no hardware imports or sockets.
- `src/headunit/ui/`: Qt adapters, simulation composition and state publication.
- `src/headunit/qml/`: centralized theme, reusable controls and six screens.
- `src/headunit/platform/`: read-only system diagnostics.
- `platform/raspberry-pi/`: uninstalled labwc and systemd bench-session templates.
- `tests/`, `tools/`, `docs/`: verification, source bundling and project decisions.

Simulation runs in-process at 10 Hz. Future fault-prone hardware/media services must
run separately with asynchronous, versioned IPC. The present build does not promise
continued playback across shell crashes. Preferences use small atomic JSON files,
serialized on a worker; SQLite is reserved for structured data when a feature needs it.

Preferences default to Qt's per-user application configuration directory. `--settings`
overrides this for testing. Writes are debounced for 400 ms and flushed on normal exit.
Invalid files produce a visible warning and defaults; the original is preserved until
the user changes a preference. One shell instance should own a preferences file.

Logs are JSON on stderr; Qt diagnostics are included. No network listener is opened.

## Raspberry Pi next step

```sh
uv run --locked headunit-doctor --probes
uv run --locked python tools/stage_pi.py
```

The first command collects a read-only report; the second makes a source ZIP with a
SHA-256 manifest, without connecting to or installing on a device. Review reports
before sharing: USB/audio device names may be identifying.

Read the [architecture decisions](docs/decisions/001-foundation.md),
[receiver investigation](docs/research/carplay.md), [roadmap](docs/roadmap.md),
[verification record](docs/development/verification.md) and
[hardware checklist](docs/hardware/checklist.md). The full supplied specification is
preserved in [project brief](docs/project-brief.md).
