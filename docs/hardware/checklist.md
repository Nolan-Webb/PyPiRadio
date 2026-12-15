# Hardware verification record

All items below are **PENDING — no target hardware was available** as of 2026-11-13.
Record date, tester, hardware/firmware, software revision, steps, evidence and result
for each test. A simulator or successful package install is not a hardware pass.

| Area | Required confirmation / test |
|---|---|
| Pi / storage | Pi 4 8 GB, ARM64 OS/glibc/kernel, USB SSD boot and recovery |
| Display | Exact model, interface, native resolution, refresh, scaling and orientation |
| Touch | Controller, input mapping, edge targets, scroll/drag, multi-touch if needed |
| Graphics | Actual Mesa/Qt backend, GPU acceleration, frame timing and thermal load |
| Audio out | Exact HiFiBerry model/revision/overlay, amplifier interface, volume/mute, latency |
| Audio in | External USB/input hardware, capture endpoint, gain, silence/noise and echo |
| Bluetooth | Discovery/pairing, A2DP sink and metadata; calls as a separate qualification |
| Network | NetworkManager state, offline operation, reconnect and credential handling |
| CarPlay | CCPA label/USB IDs/firmware, iPhone/iOS, candidate bench matrix in research doc |
| Native apps | XDG discovery, failure states, terminal gate, compositor return while fullscreen |
| Vehicle | Make/model/year/trim, networks, compatible isolated adapter/transceiver, verified DBC |
| CAN | Passive/listen-only reception; no transmission until separately approved and verified |
| GPIO | Confirmed wiring, levels, pin assignments, isolation and peripheral behavior |
| Power | Automotive supply/transient protection, ignition sensing, cranking/brownout handling |
| Shutdown | Independent supervisor, graceful flush, cancellation, amplifier sequence, safe cut |
| Recovery | Interrupted-power bench tests, filesystem recovery, shell crash/restart, SSH/VT access |
| Boot | Dedicated non-root session, no exposed stock desktop, startup measurements |

Never connect vehicle 12 V directly to GPIO. Do not select pin levels, relay states or
vehicle commands from guesses. Power engineering is a prerequisite to sustained
in-vehicle use even though its software milestone comes later.

First next session: provide the Pi OS release and display specifications, run the doctor
on the Pi, then verify the simulation shell with actual acceleration and touchscreen.
No vehicle identification is needed for that bench milestone.
