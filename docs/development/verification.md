# Verification record — 2026-11-13

Development host: Windows 11 AMD64. Final runtime: isolated CPython 3.13.18,
PySide6-Essentials/shiboken6 6.11.3. Not a Raspberry Pi verification record.

## Executed checks

- Pytest: 35 tests, including pure services, persistence, controllers, platform helpers,
  CLI mode rejection, navigation and real Qt pointer/touch events.
- Ruff lint and format checks pass. Mypy passes for all 15 application Python modules.
- Native Windows smoke launch with a three-second timed exit succeeds with no QML warnings.
- Capture tool renders 19 views: six pages each at 1280×800, 1024×600 and 800×480,
  plus a light-theme Home view. Representative captures inspected visually; all
  pages loaded without captured QML diagnostics. The Windows scale factor affects
  physical PNG dimensions; filenames indicate logical viewport sizes.
- Wheel and source distribution build succeeds. Wheel contains all 18 QML files and
  qmldir; source distribution excludes local environments and caches.
- Doctor executes on Windows, reports the real OS/runtime and correctly skips Linux
  probes. Its timeout/error/allowlist behavior is unit-tested with process doubles.
- Pi session XML parses and configuration safeguards are tested. This is not systemd,
  labwc or hardware execution evidence.

Commands are in README.md. Test temp data uses `.local/pytest` in this sandbox;
generated captures/packages remain ignored under `artifacts/` and `dist/`.

## First-milestone acceptance evidence

| Brief criterion | Evidence |
|---|---|
| 1 launch command | `headunit --mode simulation`; actual native smoke launch |
| 2 coherent visual design | Shared Theme/components, generated vector artwork, dark/light renders |
| 3–4 navigation / six screens | Qt pointer-navigation tests at three sizes |
| 5–6 media / volume vertical slices | Source capability tests, pointer/touch transport, volume signal/state tests |
| 7–8 changing telemetry / reactive gauges | Real QTimer publication test, normalized snapshots and QML bindings |
| 9 CarPlay simulation | Lifecycle, crash/retry and removal during connection tests |
| 10 application abstraction | WindowManager protocol, explicit registry and simulated external implementation |
| 11 persistence | Atomic-write/readback, restarted controller, malformed files and failed replacement tests |
| 12 availability | Audio/media failure injection, stale/offline vehicle states, unavailable receiver |
| 13–14 executed tests/lint | Pytest, Ruff and mypy runs, not merely generated tests |
| 15 documentation | README, AGENTS, ADR, research, deployment, checklist and roadmap |
| 16–17 simulation separation | Simulation-only CLI; hardware-mode rejection; visible indicators and pending hardware record |

## Defects found and resolved

- Host Anaconda Qt DLL-load failure: use clean CPython 3.13 environment.
- Qt native crash on QML wrapper creation: minimal reproduction isolated inherited
  notify signals in a base class with multiple signals. Local notify declarations
  resolve it. This appeared on both tested clean 3.13 and 3.14 before the code fix;
  the final verified runtime is 3.13. No upstream bug resolution is claimed.
- Invalid Flow implicitHeight assignments and initial QML syntax errors corrected.
- Settings rail button overlapped footer at 1024×600: compact navigation threshold fixed.
- Light-theme accent foreground was invalid due to the `onAccent` token name:
  renamed `accentText`; an explicit valid-white-foreground test now covers it.
- Switching media sources could restore a failed service: now rejected while unavailable.

The standalone qmlformat executable did not complete usefully in this Windows
environment; no QML formatter/static-linter pass is claimed. Runtime QML warnings
are instead collected and rejected by the UI tests and capture tool.

## Pending / limits

Physical touch, real audio/capture, Pi GPU/latency/performance, ARM64 install,
labwc/systemd execution, Bluetooth, CarPlay, CAN, GPIO, power and boot remain pending.
Short screens use a vertically scrollable content area with a persistent rail/footer;
target display scale and arm's-length usability require physical evaluation. No frame
rate, boot-time, call-quality or uninterrupted-media-across-crash guarantee is asserted.

Simulation is in-process and silent. Recovery tests cover simulated state failures,
not the death of an independent OS service. Settings assume one writer and do not
make an electrical power-loss guarantee. Future real service adapters must add IPC,
permissions, discovery, deadlines and reconnection evidence before being enabled.
