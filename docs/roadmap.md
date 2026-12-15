# Implementation plan

The immediate deliverable is Phase 1: a usable desktop shell in explicit simulation mode.
No in-vehicle release is implied by this milestone.

1. Inspect environment and research Qt, ARM64, labwc, audio and receiver candidates.
2. Build typed domain services, deterministic simulation and validated persistence.
3. Connect QObject controllers to reusable QML components and six navigable pages.
4. Exercise service failures, telemetry freshness, media capabilities and state transitions.
5. Run automated tests, lint, type checking and rendered UI checks; fix defects.
6. Prepare read-only Pi diagnostics and a reversible session/deployment foundation.
7. Reconcile documentation and report measured results and unresolved hardware gates.

## Completed in the initial implementation

- Phase 0: empty repository and Windows environment inspected; supported wheel tags,
  Linux interface choices and receiver candidates investigated. Source/license and
  physical compatibility unknowns are recorded, not treated as verified.
- Phase 1: six screens, navigation, coherent shared design system, dark/light themes,
  media capabilities, reactive volume pipeline, timer-driven telemetry, freshness,
  CarPlay state simulation, maintenance-gated simulated app launch, persistent
  settings, structured logs and behavioral/UI tests implemented.
- Initial validation: actual native Windows launch; 19 rendered views across three
  logical sizes and light theme; tests/lint/type checks; built wheel and source archive.
- Phase 2 preparation: bounded read-only doctor, source bundle/manifest generator and
  separate non-root labwc/systemd bench-session templates. No OS changes installed.

## Current milestone: verify the foundation on Pi 4

Dependency: access to the actual Pi, OS release and display/touch details.
Acceptance: install the locked ARM64 environment; launch all six screens under Wayland;
record the actual accelerated Qt backend; verify touch, fullscreen, session start/stop,
restart limits and compositor return binding; measure resource use and startup.
Use docs/hardware/checklist.md. All physical results remain pending.

## Next milestones

| Phase | Next usable deliverable | Dependencies / acceptance |
|---|---|---|
| 2 | Dedicated graphical session and deployment | Bench checks above, recovery via SSH/VT; then explicit autologin/branding configuration |
| 3 | Real Linux volume and independent audio device selection | Verified PipeWire/WirePlumber and DAC/microphone; asynchronous adapter, updates/reconnect tests, real sound/capture evidence |
| 4 | Supervised external CarPlay receiver | Exact CCPA firmware + iPhone; license and maintained revision audit; pass receiver bench matrix, crash recovery and return-to-shell |
| 5 | Persistent media service and multiple real sources | MPRIS/Bluetooth/local backend selection; media survives shell restart, capabilities and focus policy validated |
| 6 | Native app environment | XDG-compliant discovery/launch, OS maintenance access control and tested compositor lifecycle; no arbitrary Exec-string shell parsing |
| 7 | Passive vehicle telemetry | Confirmed vehicle, networks and adapter; vcan/decoder tests, verified definitions, passive reception; diagnostic TX separately approved |
| 8 | Automotive power integration | Confirmed electrical design and independent supervisor; cancellation, flush/mute, safe cutoff and brownout recovery bench tests |
| 9 | Advanced compositor and integrations | Only after earlier milestones; overlay/embedded-surface proof, cameras, GPS, updates/rollback based on demonstrated need |

Electrical safety and reliable shutdown are prerequisites to sustained in-vehicle use,
even though Phase 8 follows earlier software development. No physical release criterion
has been marked complete. Simulation remains a supported profile as adapters are added.

## Deliberate deferrals

No D-Bus service daemon, receiver binary, CAN decoder, GPIO driver, audio decoder,
SQLite database, dynamic plugin loader or native-app parser exists without a feature
that needs it. Real network/Bluetooth settings, reboot/shutdown controls and display
hardware settings are unavailable. Multi-process survival, single-instance settings
ownership and privileged authorization require implementation before production use.

