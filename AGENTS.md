# Working on Aperture

Read README.md, docs/roadmap.md and docs/decisions/001-foundation.md before changing architecture.
The original product requirements are in docs/project-brief.md.

## Boundaries

- Native Qt 6 Quick/QML with PySide6, Python services, no web-shell replacement.
- QML only renders and invokes semantic controller methods. No subprocesses,
  blocking I/O, decoding, CAN frame handling or privilege logic in the UI.
- Core contracts/state have no Qt dependency. Keep services testable without hardware.
- All current services are explicit simulation. Never silently fall back from a
  requested real profile to simulated measurements. Unsupported profiles fail closed.
- Keep independent microphone and output concepts. The DAC is output-only.
- Simulation currently shares the UI process; do not claim process fault isolation.
  Future receiver, power and vehicle services require their own supervised lifetimes.
- Prefer D-Bus for Linux APIs, PipeWire/WirePlumber, BlueZ, NetworkManager, SocketCAN,
  UDisks2 and MPRIS. New IPC needs timeouts, availability and reconnection tests.
- Window management remains behind a platform interface. A normal Wayland client
  cannot embed arbitrary windows or overlay every fullscreen app.

## Safety and scope

- Do not invent CAN IDs, payloads, vehicle profiles, GPIO wiring or device support.
- No steering/braking/throttle/safety-system or immobilizer controls.
- Real vehicle integration starts passive/listen-only where supported. Diagnostic
  reads can transmit too; approved, verified allowlists are required before transmission.
- Do not give the UI raw CAN send or arbitrary command execution methods.
- Do not change OS configuration on the development host. Pi templates are staged,
  not installed. No root graphical shell, broad sudo policy, hidden access or secrets.
- Maintenance is currently a simulation gate, not verified parked detection or a
  security boundary for real execution. Preserve that distinction.
- Hardware testing is pending until physically performed. Do not mark simulation as
  proof of real audio, touch hardware, CarPlay, boot, CAN or automotive power safety.
- Do not publish, push or select an open-source project license without authorization.

## Implementation and testing

- Use typed Python, frozen snapshots, small QML components and centralized Theme tokens.
- Declare property notify signals locally in each QObject subclass. In this Qt 6.11.3
  environment, inherited notify metadata with multiple base signals caused a native
  QML crash. UI-load tests protect this boundary.
- Add meaningful behavioral tests for new service behavior, errors and UI interactions.
- After a change run `uv run --locked pytest`, `ruff check .`, `ruff format --check .`
  and `mypy` through uv. In the current Windows workspace, `.venv/Scripts/python.exe`
  and the corresponding tool executables also work. Use `.local/pytest` as disposable
  pytest basetemp if the sandbox temporary directory is inaccessible.
- After visual changes run `uv run --locked python tools/capture_ui.py`, inspect
  representative renders at all supported sizes, and reject QML warnings.
- Never use screenshots as evidence that a service works. Run real command/state tests.
- Keep uv.lock current and use `uv sync --locked`. Do not bundle .venv or caches.
- Record decisions, actual test evidence, known limits and the next milestone in docs.

