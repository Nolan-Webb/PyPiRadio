# ADR 001 — Desktop foundation and Linux integration boundaries

Status: accepted for Phase 1; hardware choices remain conditional. Date: 2026-11-13.

## UI and runtime

Context: native touch graphics on Pi 4, maintained by a Python/TypeScript developer.
Considered: a web kiosk, all-C++ Qt, Python/Qt Quick. Decision: PySide6 with QML and
Qt Quick Controls; Python owns state and semantic commands. Essentials avoids unused
Qt Addons. uv locks the complete environment. Python 3.13 is the development baseline.
Tradeoff: binding metadata and QML need actual runtime tests, not just Python typing.
Reconsider native components only after profiling or an integration requires them.

The lock resolves Qt 6.11.3. Its PyPI ARM64 wheels require `manylinux_2_39_aarch64`;
inspect the target's glibc before installation. Qt's ARM desktop reference is Pi 5,
not a blanket guarantee for Pi 4. [Qt platform documentation](https://doc.qt.io/qtforpython-6/overviews/qtdoc-supported-platforms.html).

## Process and IPC boundaries

Context: no hardware services yet, but future receivers must survive shell navigation
and fail independently. Considered: immediate microservices, embedded hardware logic,
and typed in-process simulation. Decision: protocols with immutable snapshots and
subscriptions now; separate long-running real integrations later. Future D-Bus adapters
marshal updates to Qt, use versioned interfaces, explicit availability, deadlines and
bounded reconnect backoff. No HTTP server or network privileged API is needed.
Tradeoff: current simulation is not process-isolated. Reconsider at the first real
receiver/media/power integration, before promising persistence across shell restarts.

## Window management

Context: a lightweight dedicated session must launch external apps and return to the
shell. Considered: labwc, Qt Wayland Compositor and Qt Application Manager. Decision:
evaluate labwc first, retain a `WindowManager` protocol; only simulation implements it
today. A bench template provides app-ID matching and a compositor return binding.
Tradeoff: no persistent navigation over external windows or embedding. Reconsider a
custom compositor only after an on-Pi surface/overlay proof of concept.
[labwc documentation](https://labwc.github.io/), [actions](https://labwc.github.io/labwc-actions.5.html).

## Persistence and rates

Context: a few preferences, no media database yet. Considered: QSettings, JSON, SQLite.
Decision: validated versioned JSON, atomic replacement, single writer off the Qt
thread, debounce and shutdown flush. No server database. Introduce SQLite with the
first structured history/library feature. Current settings assume one writer process;
atomic replacement is not an automotive power-loss guarantee.

Simulation publishes at 10 Hz using elapsed monotonic time. UI interpolates gauge bars;
stale readings disappear after 1.5 seconds. Real reception, decoding, publication,
rendering and logging rates must be separated and measured on the target.

## Audio, vehicle and privilege boundaries

Decision: PipeWire/WirePlumber for system audio, independent capture and playback
device selection. WirePlumber exposes control and inspection through wpctl; a future
adapter must subscribe to changes and keep all blocking work outside QML.
[WirePlumber reference](https://pipewire.pages.freedesktop.org/wireplumber/man/wpctl.html).

SocketCAN is the planned transport, with profile-based decoding and normalized signal
state above it. No CAN socket or sender exists now. Diagnostics are a separate future
capability because reads can require transmission. No arbitrary vehicle commands.
[Kernel SocketCAN reference](https://www.kernel.org/doc/html/latest/networking/can.html).

The shell runs unprivileged. Power supervision will be an independent service plus
confirmed external hardware; its architecture is not implemented by a UI timer.
Reconsider privilege grants only for individually specified, tested operations.
