# Receiver investigation — 2026-11-13

Decision: defer receiver selection until a bench comparison with the actual
CPC200-CCPA, firmware, iPhone and Pi 4. None is installed or bundled. The service
contract and simulator deliberately do not depend on a candidate's protocol.

These are upstream claims, not our physical verification. All four repositories
were reachable. Current commit/release maintenance dates could not be confirmed
through the available GitHub API responses; audit pinned revisions before adoption.

| Candidate | Evidence reviewed | Assessment / open questions |
|---|---|---|
| [react-carplay](https://github.com/rhysmorgan134/react-carplay) | README names CCPA/CCPM and an ARM64 AppImage; microphone selection. package.json identifies Electron/React and ARM packaging. | Closest named-adapter starting point. License not verified: no license field in inspected package.json and LICENSE fetch failed. Review runtime/dependency age, source, license and video acceleration before use. |
| [node-CarPlay](https://github.com/rhysmorgan134/node-CarPlay) | README: MIT, Node/WebUSB adapter driver, AutoKit/CCPA class devices, H.264/PCM streams; browser example includes microphone/touch. | A library rather than a complete supervised Linux receiver. Would require a rendering/audio host. Exact firmware, ARM64 native USB build and reconnect behavior need testing. |
| [FastCarPlay](https://github.com/niellun/FastCarPlay) | README: C++/SDL2/FFmpeg/libusb, Pi Zero 2 W hardware decode goal, Autobox/CCPM, microphone/call/Siri and basic touch claims. LICENSE is GPLv3. | Lightweight bench candidate. README reports no wireless-device selection/autoconnect-list editor. CCPA firmware, Pi 4 decode path, Wayland and packaging remain unverified. |
| [LIVI](https://github.com/f-io/LIVI) | Current README describes Rust/Slint with GStreamer, native connectivity and MFi hardware or LIVI Link authentication routes. LICENSE is GPLv3. | Current architecture is not evidence that the owned CCPA is supported. Treat as a distinct authentication/integration path; do not assume historical dongle compatibility or bypass authentication. |

Sources: each repository's README; [react package metadata](https://raw.githubusercontent.com/rhysmorgan134/react-carplay/main/package.json),
[FastCarPlay license](https://raw.githubusercontent.com/niellun/FastCarPlay/main/LICENSE),
[LIVI license](https://raw.githubusercontent.com/f-io/LIVI/main/LICENSE).

## Required bench matrix

Record candidate commit/build, license inventory, OS/kernel, adapter USB IDs and firmware,
iOS version, display geometry and audio endpoints. For each candidate test:

- ARM64 clean build/package launch and maintained release path.
- Wired first connection, wireless first pairing and repeated automatic reconnect.
- Hardware decoder actually selected; CPU, frame drops, latency and thermal load on Pi 4.
- Touch scaling/aspect ratio and orientation across the actual display.
- HiFiBerry output, independent external microphone, Siri and bidirectional calls.
- Music/navigation/call interruption policy, ducking, echo and resumption.
- Metadata availability and session status API.
- Adapter removal, receiver crash/restart, phone absence and repeated ignition cycles.
- Wayland/XWayland behavior, fullscreen exit and compositor return to the shell.

Every item is pending. Initially launch the chosen receiver as a supervised external
application. Keep video/audio in native pipelines. Embedding, zero-copy claims and
independent session persistence require separate proof. Do not run candidate setup
scripts unreviewed: some configure CAN or broader system access.
