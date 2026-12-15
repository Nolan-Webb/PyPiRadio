# PROJECT: Custom Raspberry Pi Automotive Head Unit & Linux Operating Environment

## 1. Your role

You are acting as the lead software architect, senior embedded Linux engineer, full-stack developer, UI/UX engineer, and technical project lead for a completely new automotive infotainment project.

You have no prior context about this project. Everything you need to understand the product vision, technical direction, hardware, and implementation expectations is contained in this document.

We are starting completely from scratch in an empty repository. There is no existing codebase to migrate, maintain, or remain compatible with.

Your objective is to design and progressively implement a production-quality, extensible automotive infotainment environment running on a Raspberry Pi 4.

This is not simply a music player, a Raspberry Pi dashboard, a website in kiosk mode, or an Apple CarPlay clone.

The ultimate goal is to create a complete custom automotive user environment on top of Linux. It should feel like a purpose-built, modern car infotainment operating system, while retaining the flexibility of a general-purpose Linux computer underneath.

You are responsible for establishing the architecture, implementing features, testing functionality, documenting technical decisions, and maintaining a coherent development roadmap.

I will be responsible for providing the physical hardware, testing features in the vehicle, providing vehicle-specific information, and performing tasks that require physical access.

Do not assume that I want to manually implement pieces of code you could implement yourself. When you have access to the repository, terminal, and development tools, perform the implementation work directly.

---

# 2. About the project owner

The project owner is an experienced professional full-stack software developer.

Primary technical experience includes:

- TypeScript
- JavaScript
- React
- Next.js
- Node.js
- Python
- FastAPI
- SQL databases
- Docker
- Linux
- Git
- GitHub
- Modern frontend development and application architecture

The owner also has some familiarity with C++, Qt, and QML, but is not particularly comfortable with C++ syntax, memory management, build systems, and the surrounding development ecosystem.

The architecture should therefore prioritize maintainability, developer productivity, and established programming languages that the owner can comfortably extend.

C++ is acceptable when it provides a meaningful technical benefit, particularly for graphics, video processing, Wayland compositor integration, hardware-specific libraries, or performance-critical components.

However, do not require the entire application to be written in C++ merely because it is an embedded system.

The hardware is sufficiently capable to run Python-based application logic, native Linux services, and a hardware-accelerated user interface.

---

# 3. Hardware specifications

The target platform is:

## Main computer

- Raspberry Pi 4 Model B
- 8 GB RAM
- ARM64 architecture
- USB-connected SSD, approximately 200 GB
- Raspberry Pi OS 64-bit
- USB peripherals
- GPIO connectivity
- Wi-Fi and Bluetooth

## Display

- Approximately 9-inch automotive touchscreen
- Actual display resolution, connection type, refresh rate, and touchscreen controller must be identified or confirmed during hardware setup.
- Landscape orientation is expected.
- The UI should support multiple resolutions without being rewritten.
- Touch is the primary method of interaction.
- Physical controls, rotary encoders, steering wheel controls, keyboard, and mouse may be supported.

Do not hardcode an unconfirmed display resolution.

## Audio

- HiFiBerry DAC HD
- External automotive amplifier
- Vehicle speakers
- External microphone for voice commands, phone calls, and CarPlay
- Optional USB audio adapter or USB microphone

The HiFiBerry DAC HD is an output device. Microphone input will be provided through a separate compatible audio input device.

The software should support independent selection of input and output devices.

## Phone connectivity

- Apple iPhone
- Carlinkit CPC200-CCPA AutoKit-style CarPlay adapter
- The adapter should support wireless Apple CarPlay.
- The built-in microphone version may be purchased, but an external microphone connected to the Raspberry Pi is preferred for permanent installation.

The exact adapter model, firmware, and Linux receiver compatibility must be verified before implementing hardware-specific assumptions.

Android Auto support is desirable but secondary to Apple CarPlay.

## Vehicle integration

The system will eventually communicate with the vehicle through:

- A Linux-compatible CAN bus adapter.
- An appropriate automotive CAN transceiver.
- GPIO peripherals.
- Ignition sensing hardware.
- Relays or a dedicated automotive power controller.
- Potential manufacturer-specific diagnostic interfaces.

The exact vehicle make, model, year, trim, ECU configuration, CAN networks, adapter hardware, message definitions, and supported control functions are not yet provided.

Do not invent vehicle-specific CAN IDs, payloads, scaling factors, diagnostic commands, or control sequences.

The architecture must allow those details to be supplied later without redesigning the entire software platform.

## Potential future hardware

- RP2040 or similar microcontroller for power supervision.
- Reverse camera.
- Additional cameras.
- GPS receiver.
- Rotary encoder and physical buttons.
- Steering wheel control interface.
- Additional temperature or pressure sensors.
- TPMS receiver.
- Optional cellular modem.
- Raspberry Pi 5 or more powerful hardware as a future upgrade.

Do not make these future devices mandatory for the initial implementation.

---

# 4. Product vision

Build an automotive operating environment that replaces the normal visible Raspberry Pi desktop experience.

When the vehicle starts, the Raspberry Pi should boot into a branded automotive interface.

The user should not see:

- The standard Raspberry Pi desktop.
- A normal desktop taskbar.
- A conventional login screen.
- Unnecessary Linux boot text.
- Desktop icons.
- A browser address bar.
- A terminal window during normal operation.

Instead, the user should see a coherent, polished automotive interface with:

- A home screen.
- Application launcher.
- Persistent system navigation.
- Media controls.
- Apple CarPlay.
- Vehicle gauges.
- Diagnostics.
- System settings.
- Connectivity settings.
- Notifications.
- Native Linux applications.
- Developer and maintenance functionality.

The Raspberry Pi should remain a fully functional Linux system underneath this interface.

The software should behave as a custom desktop environment or system shell, not merely an application running on top of a desktop.

Think of the product as a combination of:

- Modern OEM automotive infotainment.
- Android Automotive-style application management.
- A custom Linux desktop shell.
- An automotive diagnostic and telemetry system.
- Apple CarPlay integration.
- A local media center.

Use those products as conceptual inspiration, not as designs to copy.

---

# 5. Primary architectural decisions

Use the following as the preferred starting architecture.

## Operating system

Raspberry Pi OS 64-bit, preferably a lightweight installation with only the graphical components and services needed by the head unit.

A desktop-based Raspberry Pi OS installation is acceptable during early development if it simplifies graphics, hardware, or audio testing.

The final deployment should use a dedicated automotive graphical session that does not expose the stock desktop.

Do not create a custom Linux distribution, modify the Raspberry Pi firmware, or replace the bootloader unnecessarily.

## User interface

Use:

- Qt 6
- Qt Quick
- QML
- Qt Quick Controls
- PySide6

Qt Quick/QML should be responsible for:

- Rendering the main interface.
- Touchscreen interactions.
- Animations and transitions.
- Navigation.
- Reusable visual components.
- Vehicle gauges.
- Themes.
- Application pages.
- Status indicators.
- Media controls.

Python/PySide6 should be responsible for:

- Application lifecycle.
- QObject-based application controllers.
- Reactive properties and signals.
- Connecting the UI to backend services.
- System state.
- Configuration.
- Application discovery.
- UI-facing service interfaces.

QML rendering should remain hardware accelerated.

Do not perform expensive image processing, audio decoding, video decoding, CAN polling, or blocking I/O inside the QML UI thread.

## Backend

Use Python for most first-party services.

Recommended Python tooling:

- A modern, stable Python release supported on the target OS.
- `pyproject.toml` for project configuration.
- Explicit, reproducible dependency management.
- Type hints.
- Ruff for linting and formatting.
- Pytest for testing.
- A suitable static type checker.

Use asynchronous or event-driven architectures where appropriate.

Node.js/TypeScript may be used for a specific service if an existing high-quality library makes it the most practical choice. CarPlay integration is a potential example.

C++ may be used for specialized native components where necessary.

Do not introduce multiple programming languages, databases, runtimes, or frameworks without a concrete benefit.

## Window management

Use Wayland as the preferred graphical protocol.

Initially evaluate labwc as the lightweight Wayland compositor.

The first implementation should support:

- Starting the automotive shell automatically.
- Launching native applications.
- Opening a terminal.
- Switching between native applications and the automotive shell.
- Returning home reliably.
- Configuring fullscreen or undecorated applications.

The long-term architecture should support:

- Persistent automotive navigation surrounding application content.
- Embedded application surfaces.
- Controlled window placement.
- Split-screen applications.
- Application transitions.
- Application lifecycle management.
- Virtual keyboard integration.
- XWayland compatibility where necessary.

Qt Wayland Compositor and Qt Application Manager should be evaluated when deeper integration is required.

Do not assume that ordinary Wayland clients can directly embed or manipulate arbitrary application windows.

Do not assume that a fullscreen Qt application can display a persistent navigation bar over every other fullscreen application without compositor or shell-protocol support.

Implement window management behind a dedicated abstraction so that the initial compositor can eventually be replaced.

## Linux services

Prefer native, established Linux interfaces:

- PipeWire and WirePlumber for audio.
- BlueZ for Bluetooth.
- NetworkManager for network management.
- SocketCAN for CAN bus communication.
- libgpiod or an appropriate GPIO library.
- systemd for service management.
- D-Bus for system integration.
- UDisks2 for storage devices.
- MPRIS for media interoperability.
- DRM/KMS and Mesa for graphics.
- XDG desktop entries for application discovery.

Do not reimplement operating system functionality that Linux already provides.

## Inter-process communication

Prefer local D-Bus interfaces or another carefully selected local IPC mechanism for communication between the shell and independent services.

The communication layer should support:

- Commands.
- State updates.
- Events.
- Availability.
- Error reporting.
- Service reconnection.
- Request timeouts.
- Versioned interfaces where appropriate.

A local HTTP/WebSocket API may be appropriate for a future companion interface or development tools.

Do not expose privileged vehicle or system controls to the network by default.

Do not make a web server a mandatory dependency of the graphical interface unless the architecture demonstrably benefits from it.

## Storage

Use SQLite where structured persistent data is required.

Use appropriate configuration files or platform-specific settings storage for simple configuration.

Potential persistent data includes:

- User preferences.
- Audio settings.
- Application layout.
- Theme configuration.
- Vehicle profiles.
- Saved diagnostic sessions.
- Telemetry logs.
- Media metadata.
- Application registry information.

Do not introduce PostgreSQL, Redis, or other server databases without a demonstrated need.

---

# 6. Architecture and component boundaries

Design the project around independent responsibilities.

The conceptual architecture is:

    Automotive System Shell
        |
        |-- Application Navigation
        |-- Home Screen
        |-- Media Interface
        |-- CarPlay Interface
        |-- Vehicle Interface
        |-- Diagnostics Interface
        |-- Settings
        |-- Application Launcher
        |-- Notifications
        |
    Application & Window Management
        |
    UI-Facing Service Interfaces
        |
        |-- Media Service
        |-- CarPlay Service
        |-- Vehicle Service
        |-- Diagnostics Service
        |-- Audio Service
        |-- Bluetooth Service
        |-- Network Service
        |-- GPIO/Power Service
        |-- Storage Service
        |-- Application Service
        |-- System Service
        |
    Native Linux & Hardware Integrations
        |
        |-- Wayland
        |-- PipeWire
        |-- BlueZ
        |-- SocketCAN
        |-- NetworkManager
        |-- systemd
        |-- GPIO
        |-- CarPlay USB Adapter
        |-- HiFiBerry DAC

The shell should consume well-defined service interfaces rather than depending directly on hardware-specific implementations.

Examples:

- The media page should not know how a USB CarPlay dongle is implemented.
- The vehicle dashboard should not know how raw CAN frames are decoded.
- The volume slider should not execute arbitrary shell commands.
- The app launcher should not depend directly on a particular Wayland compositor.
- The power controller should remain functional even if the graphical shell crashes.

Where practical, use separate processes for long-running or failure-prone services.

A crash in CarPlay should not terminate the entire shell.

A failure in the vehicle integration service should not stop music playback.

A graphical shell restart should not unnecessarily interrupt independently managed audio playback.

Implement appropriate fault handling and recovery rather than merely assuming these properties will emerge from the architecture.

---

# 7. Suggested repository structure

Create a clean, maintainable repository.

The following is an architectural starting point, not an inflexible requirement:

    headunit/
      apps/
        shell/
          main.py
          controllers/
          models/
          qml/
            Main.qml
            components/
            screens/
            layouts/
            themes/
            assets/

      services/
        audio/
        media/
        carplay/
        vehicle/
        diagnostics/
        bluetooth/
        network/
        power/
        applications/
        system/

      core/
        contracts/
        events/
        configuration/
        logging/
        platform/
        service_registry/

      adapters/
        linux/
        simulation/
        carlinkit/
        socketcan/
        gpio/
        pipewire/
        bluez/

      native/
        optional_native_components/

      config/
        defaults/
        profiles/
        vehicles/
        display/
        hardware/

      platform/
        raspberry-pi/
          systemd/
          wayland/
          plymouth/
          install/
          scripts/

      tools/
        simulator/
        diagnostics/
        development/

      tests/
        unit/
        integration/
        hardware/
        ui/

      docs/
        architecture/
        decisions/
        hardware/
        deployment/
        development/
        roadmap/

      README.md
      AGENTS.md
      pyproject.toml
      LICENSE

You may simplify this structure if creating every directory immediately would introduce unnecessary abstraction or boilerplate.

Do not populate the repository with empty modules that create the appearance of progress.

Create modules when they have a real responsibility and a usable implementation.

Use explicit architectural boundaries without overengineering the initial application.

---

# 8. UI/UX and design direction

The interface should look like a premium, modern automotive infotainment system.

It should not look like:

- A generic desktop application.
- A traditional Windows utility.
- A poorly scaled website.
- A Raspberry Pi hobby-project dashboard.
- A collection of default Qt controls.
- A cluttered diagnostic scanner.
- A direct copy of Tesla or Apple CarPlay.

## Visual style

Prefer:

- Dark-first automotive styling.
- Refined typography.
- Clear hierarchy.
- Spacious layouts.
- Large touch targets.
- Carefully designed cards and panels.
- Consistent iconography.
- Purposeful animations.
- High contrast.
- Minimal visual clutter.
- A polished, integrated system appearance.

Support both dark and light themes, with automatic day/night selection eventually available.

Create a centralized design system containing:

- Color tokens.
- Typography.
- Spacing.
- Corner radii.
- Elevation.
- Animation durations.
- Icon sizes.
- Touch-target sizing.
- Component states.

Ensure all visual components use the design system.

## Main layout

Design the primary shell around:

### Persistent navigation

A configurable navigation rail or bottom navigation area containing essential destinations:

- Home.
- CarPlay.
- Media.
- Vehicle.
- Applications.
- Settings.

The user must always have a predictable way to return home.

The initial implementation may use an ordinary fullscreen shell with compositor-controlled app switching. Do not claim to provide persistent overlays over external applications until that behavior actually works.

### Status area

Show relevant system information:

- Time.
- Phone connection status.
- Bluetooth status.
- Wi-Fi status.
- CarPlay availability.
- System notifications.
- Optional vehicle status.

### Main content area

Display the active application or page.

The architecture should eventually accommodate:

- Native QML pages.
- CarPlay surfaces.
- External Linux applications.
- Split-screen layouts.
- Widgets.

### Persistent media controls

Provide:

- Current media source.
- Track title and artist.
- Album artwork when available.
- Play/pause.
- Previous and next.
- Volume.
- Mute.

Only display controls supported by the active media source.

### Home screen

Create a genuinely useful automotive home screen.

Potential widgets:

- CarPlay launch card.
- Now playing.
- Vehicle information.
- Speed.
- RPM.
- Boost.
- Coolant temperature.
- Favorite applications.
- Connectivity.

Unavailable vehicle data must be clearly distinguished from real measurements.

Never substitute fabricated sensor readings in production mode.

## Automotive usability

The interface should be:

- Comfortable to use at arm's length.
- Readable in daylight and darkness.
- Responsive to touch.
- Consistent across screens.
- Usable without a keyboard.
- Accessible with appropriately sized controls.

Avoid unnecessarily complex interactions while driving.

Developer tools, terminal access, complex diagnostics, system modifications, and other distracting functionality should be restricted to a parked or maintenance context.

Do not claim the system can determine whether the vehicle is parked until a reliable vehicle signal or equivalent mechanism has been implemented.

---

# 9. Apple CarPlay integration

Apple CarPlay is a primary product feature.

The owner uses an iPhone and wants access to connected applications without purchasing a dedicated SIM card or manually enabling a phone hotspot.

The system should support wireless CarPlay using a compatible Carlinkit CPC200-CCPA adapter.

The expected experience is:

1. The vehicle starts.
2. The Raspberry Pi boots into the automotive shell.
3. The CarPlay adapter initializes.
4. A previously paired iPhone connects automatically when possible.
5. CarPlay becomes available inside the head unit.
6. The user can access CarPlay-compatible applications using the iPhone's internet connection.

Supported use cases include:

- Apple Maps.
- Google Maps.
- Waze.
- Spotify.
- Apple Music.
- Phone calls.
- Siri.
- Messages through supported CarPlay interactions.
- Podcasts.
- Other compatible CarPlay applications.

CarPlay is not unrestricted iPhone screen mirroring.

Do not attempt to bypass Apple's application restrictions, DRM, or accessory authentication mechanisms.

## Receiver investigation

Before implementing the CarPlay subsystem, evaluate existing receiver software.

Candidate projects include:

- `https://github.com/rhysmorgan134/react-carplay`
- `https://github.com/rhysmorgan134/node-CarPlay`
- `https://github.com/niellun/FastCarPlay`
- `https://github.com/f-io/LIVI`

These are research candidates, not guaranteed dependencies.

Verify:

- Current repository availability.
- Maintenance status.
- License.
- Supported adapter models.
- Supported adapter firmware.
- ARM64 support.
- Raspberry Pi 4 compatibility.
- Wired and wireless connectivity.
- Hardware-accelerated video decoding.
- Audio playback.
- Microphone input.
- Call audio.
- Touchscreen input.
- Metadata availability.
- Wayland integration.
- Automatic reconnect.
- Build and packaging requirements.

Do not assume all of these projects support the same adapter or authentication method.

Choose the receiver based on actual compatibility, performance, and maintainability.

## CarPlay architecture

Create a CarPlay service interface responsible for:

- Adapter detection.
- Adapter availability.
- Connection state.
- Phone connection state.
- Receiver startup and shutdown.
- Reconnection.
- Session metadata.
- Receiver errors.
- Audio routing.
- User input forwarding where applicable.

Use explicit states such as:

- Unavailable.
- Initializing.
- Ready.
- Pairing.
- Connecting.
- Connected.
- Disconnected.
- Reconnecting.
- Error.

The rest of the application should not depend directly on a specific receiver implementation.

## Initial implementation

Initially run the selected CarPlay receiver as an independently managed application or service.

The shell should:

- Display connection status.
- Allow the user to open CarPlay.
- Return to the automotive home screen.
- Preserve the CarPlay session during navigation when supported.
- Recover from a receiver crash.
- Handle adapter removal and reconnection gracefully.

Do not begin by implementing Apple's entire CarPlay protocol from scratch.

## Long-term integration

Eventually investigate rendering CarPlay within the automotive shell's content area.

Potential approaches include:

- Compositor-managed application surfaces.
- A native hardware-accelerated video surface.
- GStreamer integration.
- A specialized native Qt component.

Avoid sending full decoded video frames through a Python loop or JSON IPC.

Preserve hardware-accelerated video decoding where possible.

Correctly handle:

- Video dimensions.
- Aspect ratio.
- Touch coordinates.
- Frame presentation timing.
- Audio/video synchronization.
- Audio source changes.
- Microphone input.
- Siri activation.
- Phone call audio.
- Media interruptions.
- Navigation prompts.
- Session resumption.

A CarPlay session should ideally remain active when the user navigates to another head-unit application, subject to receiver capabilities.

## Microphone support

Support an external microphone connected to the Raspberry Pi.

The permanent installation should allow the microphone to be mounted near the driver, such as the overhead console or rearview mirror area.

Support:

- Audio input device selection.
- Microphone gain.
- Microphone mute.
- Input testing.
- Optional noise suppression.
- Echo cancellation where supported.

Evaluate both the Carlinkit adapter's built-in microphone and the external Linux audio input.

Do not assume microphone routing, echo cancellation, or phone-call quality works until tested.

---

# 10. Internet connectivity strategy

The system must remain useful without its own cellular connection.

Use CarPlay as the primary source of connected phone applications.

CarPlay allows supported iPhone applications to use the iPhone's existing cellular connection.

However, CarPlay does not automatically provide general internet connectivity to the Raspberry Pi.

Maintain a clear distinction between:

- CarPlay connectivity.
- Linux internet connectivity.
- Local network connectivity.
- Bluetooth connectivity.

Provide a native network settings interface supporting:

- Wi-Fi discovery.
- Connecting to known Wi-Fi networks.
- Network status.
- Internet availability.
- Connection errors.
- Optional phone tethering.

Potential future connectivity options include:

- iPhone USB tethering.
- Personal Hotspot.
- External Wi-Fi.
- Cellular modem.
- A companion mobile application.

Do not require these for normal CarPlay use.

Do not assume wireless CarPlay and Personal Hotspot can operate simultaneously in every configuration. Verify the behavior on the actual phone, adapter, and Raspberry Pi.

Native online applications should detect whether Linux itself has internet access and provide useful offline states.

---

# 11. Media and Spotify

Media playback is a core feature.

The system should support multiple media sources through a unified interface.

## Primary media sources

- CarPlay Spotify and other CarPlay media applications.
- Bluetooth audio from a phone.
- Local audio files on the SSD.
- USB media.
- Optional native Linux media applications.

## Unified media architecture

Create a media abstraction with source capabilities.

A media source may provide:

- Connection status.
- Playback state.
- Track metadata.
- Artist.
- Album.
- Artwork.
- Duration.
- Current playback position.
- Queue.
- Play.
- Pause.
- Next.
- Previous.
- Seek.
- Source-specific settings.

Not every media source will support every capability.

The UI should dynamically adapt to the active source.

## Spotify

The preferred initial Spotify experience is the official Spotify application running through CarPlay.

This avoids unnecessary reliance on Spotify APIs and avoids requiring independent internet connectivity on the Pi.

A native Spotify interface may be added later if a stable, compatible, and appropriately licensed playback solution exists.

Evaluate current official Spotify developer offerings and supported playback mechanisms at the time of implementation.

Do not assume a Spotify Web API token allows unrestricted music streaming.

Do not attempt to bypass Spotify authentication or DRM.

## Bluetooth media

Use Linux Bluetooth audio integration to allow phones to stream audio to the head unit.

Evaluate BlueZ and PipeWire/WirePlumber capabilities.

Support AVRCP or other appropriate metadata and playback-control mechanisms when available.

Bluetooth calls and hands-free audio should be treated as a separate integration that requires verification rather than assumed to work automatically.

## Local media

Support playback of commonly used local audio formats using established native playback libraries.

Potential implementations:

- GStreamer.
- Qt Multimedia.
- mpv.

Choose a primary implementation based on reliability and integration requirements.

Support:

- Local music discovery.
- USB detection.
- Playback.
- Queues.
- Shuffle.
- Repeat.
- Metadata.
- Album artwork.

Do not decode audio manually in Python.

---

# 12. System audio

The head unit should control Linux audio as an integrated system.

Use PipeWire and WirePlumber as the preferred audio infrastructure.

Implement an audio service with:

- Master volume.
- Mute.
- Audio output selection.
- Audio input selection.
- Available device discovery.
- Device connection/disconnection handling.
- Source volume where appropriate.
- State change subscriptions.
- Audio source switching.

The primary output is the HiFiBerry DAC HD connected to the vehicle amplifier.

Support:

- CarPlay audio.
- Bluetooth audio.
- Local media.
- Native application audio.
- Navigation prompts.
- Phone calls.
- System sounds.

Develop an audio-focus strategy.

Example priorities:

1. Critical system alerts.
2. Phone calls and voice assistant.
3. Navigation prompts.
4. Music and general media.
5. Nonessential UI sounds.

Higher-priority sources should be able to pause, duck, or otherwise interrupt lower-priority sources when appropriate.

Do not assume that every external audio source exposes the information needed for perfect audio-focus behavior.

Define audio-focus capabilities and implement graceful fallback behavior.

Investigate:

- Audio latency.
- Volume synchronization.
- Sample rate compatibility.
- Amplifier startup/shutdown sequencing.
- Clipping.
- Startup pops.
- Microphone echo.

The shell should be able to restart without unnecessarily interrupting media services that can operate independently.

---

# 13. Native Linux application management

A major distinguishing feature is the ability to launch and eventually integrate ordinary installed Linux applications.

The automotive shell should provide an application launcher similar in concept to a normal operating system's application menu.

## Application discovery

Discover installed graphical applications using XDG desktop entries.

Support:

- Application name.
- Icon.
- Description.
- Executable information.
- Categories.
- Visibility rules.
- Favorites.
- Launch state where available.

Correctly handle:

- `Hidden`.
- `NoDisplay`.
- `OnlyShowIn`.
- `NotShowIn`.
- `TryExec`.
- Desktop entry field codes.
- Terminal applications.

Use established desktop-entry parsing and launching mechanisms instead of unsafe ad hoc command execution.

Never pass untrusted application launch strings into a shell interpreter unnecessarily.

## Initial application launching

Implement:

- Launching an application.
- Detecting launch failures.
- Returning to the automotive home screen.
- Tracking a launched application's process where feasible.
- Opening a terminal.
- Favorites and basic application organization.

Use an appropriate compositor or application-management integration.

Provide a reliable return-to-home mechanism even if an external application is fullscreen.

A hardware button or compositor binding may serve as an initial fallback.

## Long-term application embedding

Eventually support displaying native Linux applications inside the automotive content area while keeping system navigation accessible.

Research the actual compositor capabilities before implementing this.

External applications must be treated differently from QML-native applications.

Support for legacy X11 applications may require XWayland.

Not all Linux applications will be suitable for touch input or small automotive screens.

Do not promise universal compatibility.

## Terminal

Provide a developer terminal.

Initially use an installed Linux terminal emulator.

Future integration may include a native QML terminal component backed by a PTY.

Do not implement a complete terminal emulator from scratch if a suitable existing component is available.

The terminal should be restricted to a parked or maintenance context.

The shell itself must not run as root.

---

# 14. First-party application system and extensibility

Design an extensible system where first-party applications can be added without modifying the entire shell.

Potential built-in applications:

- Home.
- CarPlay.
- Media.
- Vehicle Dashboard.
- Diagnostics.
- Settings.
- Application Launcher.
- File Browser.
- Terminal.
- System Information.

Create an application registry.

An application descriptor may contain:

- Unique identifier.
- Display name.
- Icon.
- Description.
- Version.
- Entry point.
- Application type.
- Required capabilities.
- Availability.
- Permissions.
- Navigation behavior.
- Lifecycle information.

Possible application types:

- Native QML application.
- External Linux application.
- Managed service-backed application.
- CarPlay application surface.

Start with a simple explicit registration mechanism.

Avoid designing an elaborate plugin marketplace, custom package manager, or dynamic code-loading system before the application architecture is stable.

The architecture should eventually allow third-party modules, but untrusted modules must not automatically receive hardware access, system privileges, or unrestricted CAN transmission capabilities.

---

# 15. Vehicle CAN bus integration

Vehicle integration is a major long-term feature.

Use Linux SocketCAN with a compatible adapter.

Recommended libraries to evaluate:

- `python-can`
- `cantools`
- Linux CAN ISO-TP support
- Appropriate UDS diagnostic libraries

Python should be the default implementation language.

Do not assume that C++ is required merely because CAN networks operate at high bitrates.

Use kernel filtering, event-driven processing, batching, and other appropriate optimizations.

Only introduce native performance-critical code when actual profiling or hardware requirements justify it.

## CAN architecture

Separate vehicle communication into distinct responsibilities:

1. CAN transport.
2. Frame reception and transmission.
3. Signal decoding.
4. Signal state management.
5. Diagnostic requests.
6. Vehicle control commands.
7. Data logging.
8. Safety and permissions.

The UI should consume normalized vehicle signals rather than raw CAN frames.

## Vehicle profiles

Create a vehicle-specific configuration mechanism supporting:

- Vehicle identification.
- Available CAN networks.
- Adapter configuration.
- Bitrate.
- Standard or extended identifiers.
- CAN FD if applicable.
- DBC definitions.
- Supported signals.
- Diagnostic capabilities.
- Verified control commands.

Vehicle profiles should allow additional vehicles to be supported without rewriting the application.

Do not invent a profile for an unspecified vehicle.

## Passive telemetry

Potential signals include:

- Vehicle speed.
- Engine RPM.
- Throttle position.
- Accelerator pedal position.
- Boost pressure.
- Intake manifold pressure.
- Oil pressure.
- Oil temperature.
- Coolant temperature.
- Intake air temperature.
- Fuel level.
- Battery voltage.
- Gear.
- Steering wheel button events.
- Vehicle-specific information.

Only expose signals that are actually available through a verified source.

Create a normalized signal model including:

- Signal identifier.
- Value.
- Unit.
- Timestamp.
- Source.
- Validity.
- Availability.
- Stale state.
- Optional quality information.

The UI should clearly distinguish valid, stale, unavailable, and simulated data.

Never display zero as a replacement for an unknown signal.

## Update strategy

Separate:

- Raw frame reception rate.
- Signal decoding rate.
- Telemetry publication rate.
- UI rendering rate.
- Historical logging rate.

Use suitable update frequencies for each signal.

Potential UI publication targets:

- Speed: 10–20 Hz.
- RPM: 20–30 Hz.
- Boost: 10–30 Hz.
- Temperatures: 1–5 Hz.
- Fuel level: around 1 Hz.
- Steering wheel controls: event-driven.

These are suggested UI rates, not claims about vehicle broadcast rates or polling capabilities.

Use QML interpolation to keep gauges visually smooth without publishing every CAN frame directly to the UI.

## Diagnostics

Support diagnostic capabilities through verified interfaces.

Potential functionality:

- Reading diagnostic trouble codes.
- Displaying fault descriptions.
- Reading available live OBD-II data.
- Freeze-frame information.
- Vehicle identification information.
- Diagnostic session logging.
- Manufacturer-specific diagnostic extensions.

Use standard OBD-II or UDS implementations where appropriate.

Do not assume every diagnostic command is supported.

Some diagnostic requests involve transmitting data even when they only request information. Treat diagnostic access separately from completely passive monitoring.

Clearing trouble codes, changing coding, ECU programming, and other state-changing operations must not be enabled by default.

## Vehicle controls

The eventual system may support verified convenience functions such as:

- Climate settings.
- Lighting controls.
- Steering wheel control integration.
- Other manufacturer-supported comfort features.

The project may also investigate EcuTek-related integration or map-selection functionality if the vehicle and documented interfaces support it.

Do not invent vehicle control commands.

Do not bypass vehicle security mechanisms.

Do not implement steering, braking, throttle actuation, safety-system interference, immobilizer bypass, or other safety-critical vehicle control.

The infotainment system must not be responsible for essential vehicle operation.

Vehicle control commands must use explicit, verified, allowlisted operations.

For example, the UI may eventually invoke a supported semantic operation such as setting a verified convenience feature.

It must not receive a general-purpose interface for sending arbitrary raw CAN frames.

## CAN safety requirements

The default initial real-hardware mode must be passive/listen-only wherever the hardware and driver support it.

Before enabling transmission:

- Verify the target network.
- Verify the vehicle-specific command.
- Verify the adapter.
- Verify frame format and timing.
- Require explicit configuration.
- Apply allowlisting and rate limiting.
- Test using simulation or a controlled bench environment.
- Perform initial vehicle tests while stationary.
- Log relevant actions and errors.

A disconnected or crashed application must not leave uncontrolled periodic transmissions running.

Separate CAN privileges from the UI process.

## Simulation

Use Linux `vcan` and a simulated CAN adapter for development.

Provide tools to generate:

- Simulated engine RPM.
- Vehicle speed.
- Temperatures.
- Boost pressure.
- Steering wheel button events.
- Connection failures.
- Stale data.
- Diagnostic responses.

Simulation must never transmit to a real vehicle interface accidentally.

Use clearly separate configuration profiles and explicit simulation indicators.

---

# 16. Vehicle dashboard

Create a vehicle dashboard application displaying telemetry through the normalized vehicle service.

Potential widgets:

- Digital speed.
- Tachometer.
- Boost gauge.
- Coolant temperature.
- Oil pressure.
- Oil temperature.
- Battery voltage.
- Fuel level.
- Custom gauges.
- Historical charts.

Support user-configurable layouts eventually.

The initial dashboard should contain a small set of well-designed gauges with simulated data.

Gauge rendering must remain smooth and should not perform heavy computation in QML.

Provide meaningful unavailable states.

The dashboard should supplement, not replace, the vehicle's required factory instruments or safety indicators.

---

# 17. GPIO and automotive power management

Reliable automotive power management is essential.

The Raspberry Pi must not simply lose power every time the ignition is turned off.

## Initial design

Use an appropriate automotive power supply and power-control hardware.

Potential inputs:

- Ignition/accessory state.
- Power-good signal.
- Shutdown request.
- Reverse gear signal where appropriate.
- Physical buttons.

Potential outputs:

- Shutdown-complete signal.
- Amplifier enable.
- Display enable.
- Peripheral power control.

All electrical interfaces must be appropriate for automotive conditions.

Do not connect vehicle 12 V signals directly to Raspberry Pi GPIO pins.

Do not assume relay configurations, GPIO pin assignments, active levels, or voltage characteristics without hardware confirmation.

## Power service

Create a dedicated power-management interface with states such as:

- Off.
- Starting.
- Running.
- Ignition off.
- Shutdown pending.
- Shutting down.
- Safe to remove power.
- Fault.

Support:

- Ignition-state changes.
- Configurable shutdown delay.
- Cancellation if ignition returns before shutdown.
- Graceful shutdown.
- System service coordination.
- Audio muting.
- Persistent state flushing.
- Logging.

Investigate using an external microcontroller or dedicated automotive power controller for reliable power sequencing.

The external controller should be able to manage power independently if the Pi software crashes.

Account for:

- Vehicle cranking.
- Voltage drops.
- Brownouts.
- Electrical transients.
- Sudden power loss.
- Thermal conditions.
- Battery drain.

Do not rely on ordinary software alone as the sole protection against electrical faults.

---

# 18. Custom boot experience and deployment

The final system should feel like a dedicated appliance.

## Boot sequence

Target the following experience:

1. Ignition activates the automotive power controller.
2. The Raspberry Pi starts.
3. Unnecessary boot visuals are hidden.
4. A branded splash screen or boot animation is displayed.
5. Essential Linux services initialize.
6. The automotive Wayland session starts.
7. The shell displays the home screen.
8. Audio and connectivity become available.
9. CarPlay reconnects when possible.
10. Previously saved user settings are restored.

Use Plymouth or another appropriate Linux splash-screen mechanism.

Keep the stock Raspberry Pi bootloader unless there is a compelling verified requirement to replace it.

Do not confuse bootloader modification with custom boot branding.

## Dedicated session

Create a dedicated, non-root automotive user account.

Configure a graphical session that starts automatically.

Investigate the correct session startup mechanism for the selected OS and compositor.

Use systemd services and targets appropriately.

Session-dependent services must receive the correct display and D-Bus environment.

Do not launch graphical applications as root simply to avoid permissions problems.

The final normal operation should not expose the stock desktop.

## Service management

Use systemd for:

- Startup ordering.
- Dependency management.
- Restart policies.
- Logging.
- Service health.
- Failure recovery.
- Graceful shutdown.

Avoid infinite crash-restart loops.

Use sensible restart limits, delays, and error reporting.

## Deployment

Provide a reproducible installation and deployment process.

The eventual deployment should include:

- OS prerequisites.
- Dependency installation.
- Application installation.
- Configuration.
- Service installation.
- Graphical session configuration.
- Audio configuration.
- Device permissions.
- Boot branding.
- Recovery instructions.

Do not make destructive OS changes automatically on the development computer.

Separate development commands from Raspberry Pi deployment commands.

Document commands that require elevated privileges.

Do not disable SSH, emergency recovery, or maintenance access merely to make the system appear more appliance-like.

---

# 19. Settings and operating system controls

Build a native Settings application.

Potential sections:

## Appearance

- Theme.
- Brightness.
- Accent color.
- Display scaling.
- Night mode.
- Animation preferences.

## Audio

- Master volume.
- Output device.
- Input device.
- Microphone gain.
- Media volume.
- Navigation volume where supported.
- Audio test.

## Connectivity

- Wi-Fi.
- Bluetooth.
- Paired devices.
- CarPlay.
- Internet status.
- Network information.

## Display

- Resolution where supported.
- Rotation.
- Brightness.
- Display sleep.
- Touch calibration if needed.

## Vehicle

- Vehicle profile.
- CAN interface status.
- Available signals.
- Diagnostics.
- Logging.
- Verified integration settings.

## Applications

- Installed applications.
- Favorites.
- Default applications where appropriate.
- Application availability.

## System

- Software version.
- CPU usage.
- Memory usage.
- CPU temperature.
- Storage availability.
- Uptime.
- Network information.
- Reboot.
- Shutdown.

## Developer and maintenance

- Terminal.
- Service status.
- Logs.
- Simulation mode.
- Hardware testing.
- Update management.
- Recovery options.

Use established native Linux APIs.

Operations requiring elevated privileges must go through narrowly scoped privileged mechanisms rather than granting the graphical application unrestricted root permissions.

Do not install packages or modify privileged system settings based on arbitrary strings received from UI components.

---

# 20. Development environment

The project must be developer-friendly.

The owner primarily develops on a desktop computer and deploys to the Raspberry Pi.

Support:

- Windows development where practical.
- WSL2 or Linux development.
- Optional macOS development.
- VS Code.
- Git-based workflows.
- Direct development on the Raspberry Pi when required.

## Simulation-first workflow

The application must run on a development computer without requiring:

- A Raspberry Pi.
- A CarPlay adapter.
- A CAN interface.
- GPIO hardware.
- A HiFiBerry DAC.
- A vehicle.

Create simulated implementations of hardware services.

The simulator should provide useful state changes, not merely static placeholder screens.

Examples:

- Simulated media playback.
- Changing track metadata.
- Simulated volume.
- Vehicle telemetry that changes over time.
- Simulated Bluetooth device connection.
- Simulated network availability.
- Simulated CarPlay connection states.
- Ignition and shutdown events.
- Simulated hardware failures.

Use a clearly visible simulation indicator.

Real hardware integrations should be selected through configuration.

A developer should be able to run a predictable application command and immediately see the shell functioning.

A change to a QML screen should not require rebuilding the entire operating system.

## Hardware testing

Provide a separate process for target-device testing.

Use SSH or another appropriate deployment mechanism.

Document:

- How to install prerequisites.
- How to run the shell remotely.
- How to inspect logs.
- How to test audio.
- How to test CAN.
- How to test CarPlay.
- How to recover if the graphical session fails.

Do not report a hardware test as successful unless it was actually performed.

---

# 21. Performance requirements

The target device is a Raspberry Pi 4 with 8 GB RAM.

Design with its CPU, GPU, thermal limitations, USB bandwidth, and storage characteristics in mind.

Do not assume that 8 GB RAM guarantees good graphics performance.

## UI

- Target smooth animation and responsive navigation.
- Aim for 60 FPS when the display supports 60 Hz.
- Minimize dropped frames.
- Avoid blocking the UI thread.
- Use hardware-accelerated rendering.
- Avoid unnecessarily large textures and images.
- Keep scene complexity appropriate for the hardware.

## CarPlay

- Prefer hardware-accelerated video decoding.
- Measure touch-to-display responsiveness.
- Measure frame drops.
- Avoid unnecessary copies of video frames.
- Measure audio latency and synchronization.
- Verify reconnection behavior.

## Startup

- Measure total power-on-to-usable-interface time.
- Measure application startup separately from operating system startup.
- Start nonessential services lazily where appropriate.
- Avoid loading every application at boot.

Aim for an application that becomes usable quickly rather than presenting an unnecessarily long splash animation.

Do not invent guaranteed boot-time numbers.

Establish actual baseline measurements on the Pi before setting hard performance budgets.

## Resource usage

Measure:

- CPU usage.
- Memory usage.
- GPU behavior.
- CPU temperature.
- Thermal throttling.
- Storage usage.
- Disk writes.
- USB bandwidth where relevant.

Test with simultaneous workloads:

- CarPlay video.
- Audio playback.
- Vehicle telemetry.
- UI navigation.
- External Linux application activity.

Optimize based on profiling, not assumptions about programming languages.

---

# 22. Reliability, security, and error handling

Treat the application as a long-running embedded system.

Implement:

- Structured logging.
- Clear errors.
- Service health reporting.
- Reconnection.
- Hardware availability detection.
- Request timeouts.
- Graceful degradation.
- Configuration validation.
- Crash recovery.

Examples of expected behavior:

- If the phone is absent, CarPlay is unavailable but the shell works.
- If the CAN adapter is disconnected, gauges show unavailable states.
- If the microphone is absent, the user receives a meaningful status.
- If an external application fails to launch, the shell stays usable.
- If internet access is unavailable, local functionality continues.
- If a media source crashes, other features continue operating.
- If a service restarts, dependent controllers reconnect appropriately.

## Security

- Run normal services with minimum necessary privileges.
- Separate privileged vehicle communication from ordinary UI logic.
- Do not execute arbitrary commands from application data.
- Do not expose unrestricted system or CAN APIs over the network.
- Protect stored credentials.
- Avoid logging authentication tokens, private phone data, or secrets.
- Validate configuration.
- Use maintained dependencies.
- Document dependency licenses.
- Avoid untrusted installation scripts.
- Do not create hidden or undocumented maintenance backdoors.

Provide appropriate access controls for developer and maintenance functionality.

For dependencies such as Qt, external CarPlay implementations, and media integrations, verify licensing requirements before establishing redistribution plans.

The initial project is a personal head unit, but the architecture should not unnecessarily prevent responsible future distribution.

---

# 23. Testing strategy

Create meaningful automated tests.

Do not consider an attractive UI screenshot evidence that a backend feature works.

## Unit tests

Test:

- Configuration validation.
- State transitions.
- Vehicle signal decoding.
- Unit conversions.
- Stale telemetry detection.
- Application registry.
- Media source capabilities.
- Audio state.
- CarPlay connection states.
- Service error handling.
- Permission checks.
- Power-management logic.

## Integration tests

Test:

- Shell-to-service communication.
- Service reconnection.
- Simulated device events.
- Media source switching.
- Application launch behavior.
- SQLite persistence.
- CAN simulation.
- Diagnostic simulation.
- System state changes.

## UI tests

Test:

- Navigation.
- Settings changes.
- Responsive layouts.
- Touch interactions.
- Loading states.
- Error states.
- Unavailable states.
- Simulation indicators.

Use Qt's appropriate testing tools where useful.

## Physical hardware tests

Maintain a manual hardware test checklist for:

- Raspberry Pi boot.
- Display and touch input.
- HiFiBerry playback.
- Microphone.
- Bluetooth audio.
- CarPlay.
- Wireless reconnection.
- Native Linux applications.
- CAN reception.
- GPIO.
- Ignition shutdown.
- Recovery after interrupted power.

Hardware tests must be distinguished from simulation tests.

If hardware is unavailable, mark the test as pending rather than passing.

---

# 24. Documentation requirements

Maintain documentation throughout development.

Create and update:

## README.md

Include:

- Product overview.
- Current project status.
- Architecture summary.
- Quick start.
- Development dependencies.
- Commands to run the application.
- Simulation mode.
- Testing commands.
- Raspberry Pi deployment overview.
- Known limitations.

## AGENTS.md

Include persistent instructions for future coding agents.

Document:

- Architecture boundaries.
- Technology decisions.
- Coding conventions.
- Testing requirements.
- Hardware safety rules.
- Development commands.
- Expectations for adding features.
- Requirements for updating documentation.

## Architecture decision records

Record meaningful decisions, such as:

- Choosing Qt Quick/PySide6.
- Selecting the compositor.
- Selecting a CarPlay receiver.
- Choosing an IPC mechanism.
- Audio architecture.
- CAN transport architecture.
- Privilege separation.
- Deployment architecture.

For each decision, explain:

- Context.
- Options considered.
- Decision.
- Tradeoffs.
- Future reconsideration conditions.

## Roadmap

Maintain an actionable roadmap with:

- Completed work.
- Current work.
- Upcoming work.
- Dependencies.
- Blockers.
- Hardware verification status.
- Acceptance criteria.

Keep documentation aligned with actual implementation.

Do not document aspirational features as existing functionality.

---

# 25. Development and implementation roadmap

Execute the project incrementally.

Do not attempt to implement every subsystem in one unreviewed code-generation pass.

Each phase should produce a usable, testable improvement.

## Phase 0: Technical investigation and architecture

Before committing to implementation:

1. Inspect the development environment.
2. Verify the repository state.
3. Confirm supported Qt/PySide6 versions.
4. Investigate ARM64 and Raspberry Pi deployment compatibility.
5. Evaluate appropriate graphics and Wayland integration.
6. Investigate the CarPlay receiver candidates.
7. Confirm required Linux audio and device interfaces.
8. Identify unresolved hardware details.
9. Establish architectural boundaries.
10. Create the project roadmap.

Research authoritative documentation and actual source repositories when network access is available.

Do not fabricate dependency support.

Investigate enough to prevent architectural mistakes, but do not spend the entire development session writing research documents.

Proceed into implementation once the initial foundation is justified.

## Phase 1: Core shell and development foundation

Implement the first usable desktop application.

Include:

- Project configuration.
- Reproducible dependency setup.
- A working PySide6/QML entry point.
- Main application window.
- Design tokens.
- Navigation.
- Home screen.
- Media page.
- Vehicle dashboard.
- CarPlay page.
- Application launcher page.
- Settings page.
- Simulation services.
- Reactive service state.
- Basic persistence.
- Structured logging.
- Automated tests.

The first version should demonstrate at least one complete vertical slice:

    UI control
        -> Controller
        -> Service interface
        -> Simulated implementation
        -> State update
        -> Reactive UI refresh

Implement this with a real working volume control and media state.

Also implement simulated vehicle telemetry that updates continuously.

The foundation should already be usable without any physical hardware.

## Phase 2: Raspberry Pi platform foundation

Deploy the shell to the Pi.

Verify:

- ARM64 compatibility.
- Qt graphics.
- Touchscreen input.
- Display resolution.
- Hardware acceleration.
- Startup behavior.
- CPU and memory usage.
- Thermal performance.

Implement:

- Dedicated graphical session.
- Basic Wayland configuration.
- Raspberry Pi installation documentation.
- systemd service configuration.
- Development deployment tooling.
- Platform diagnostics.

Do not proceed with complex compositor customization until the main shell is stable on the actual hardware.

## Phase 3: Native Linux audio and system settings

Implement real Linux services for:

- Master volume.
- Audio device discovery.
- Output selection.
- Input selection.
- HiFiBerry integration.
- System information.
- Basic Wi-Fi state.
- Bluetooth state.
- Shutdown and reboot through appropriate permissions.

Replace simulated functionality incrementally.

Keep simulation support available.

## Phase 4: CarPlay

Select the compatible receiver.

Implement:

- Receiver installation and configuration.
- Adapter detection.
- Connection states.
- Application launching.
- Wireless pairing.
- Touchscreen interaction.
- Audio routing.
- Microphone support.
- Reconnection.
- Session recovery.
- Shell navigation integration.

Test on the actual Raspberry Pi and iPhone.

Record hardware results and unresolved issues.

A successful CarPlay prototype is a major project milestone.

## Phase 5: Media ecosystem

Implement:

- Unified media source model.
- CarPlay metadata where available.
- Bluetooth audio.
- Local media.
- USB media.
- Persistent media controls.
- Audio source selection.
- Audio-focus behavior.

Do not prioritize building a full native Spotify replacement unless CarPlay is insufficient for the desired experience.

## Phase 6: Native application environment

Implement:

- XDG application discovery.
- Application icons.
- Favorites.
- Native application launch.
- Terminal launch.
- External application return-to-home.
- Window management abstraction.

Evaluate whether the current compositor satisfies the long-term requirements.

Create a proof of concept for persistent navigation or embedded application surfaces before committing to a custom compositor.

## Phase 7: Vehicle integration

Implement:

- SocketCAN transport.
- Virtual CAN testing.
- Vehicle profiles.
- Verified signal decoding.
- Telemetry pipeline.
- Vehicle dashboard integration.
- Passive monitoring.
- Diagnostic requests through approved interfaces.
- Data logging.

Wait for confirmed vehicle-specific information before enabling any real transmission beyond explicitly approved and verified diagnostic operations.

## Phase 8: Automotive power and hardware integration

Implement:

- GPIO abstraction.
- Ignition-state integration.
- Shutdown sequencing.
- Power-controller communication.
- Hardware state monitoring.
- Amplifier sequencing.
- Graceful recovery.

Test with appropriate automotive power hardware before permanent installation.

Although this phase is listed later for software development, electrical power safety and a reliable shutdown strategy are prerequisites for sustained in-vehicle operation.

## Phase 9: Advanced system integration

Potential advanced features:

- Custom Qt Wayland compositor.
- Embedded native application surfaces.
- Split-screen.
- Persistent navigation over external applications.
- Configurable widgets.
- Enhanced notification system.
- Companion mobile application.
- Android Auto.
- Reverse camera.
- GPS integration.
- Verified vehicle convenience controls.
- Manufacturer-specific integrations.
- Reproducible OS image.
- Software updates and rollback.

Prioritize based on demonstrated user needs and performance.

---

# 26. Instructions for how you should work as the coding agent

These instructions are mandatory.

## A. Take ownership

When repository and terminal tools are available, implement changes directly.

Do not respond only with instructions for the owner to perform.

Do not ask the owner to manually create files you can create.

Do not ask the owner to run routine commands that you can safely run yourself.

## B. Establish a plan

Maintain a concrete implementation plan.

Break complex work into meaningful deliverables.

Update the plan as actual requirements and technical constraints become clear.

## C. Make progress in working vertical slices

Prefer a small working feature over a large collection of incomplete abstractions.

For example:

- A volume control that actually updates a service is better than ten visually complete settings screens with no backend.
- A working simulated CAN pipeline is better than a collection of hardcoded gauges.
- A functioning CarPlay receiver integration is better than an elaborate CarPlay screen with no connection logic.

## D. Do not fake functionality

Never represent mock data as actual hardware data.

Never claim that:

- CarPlay is connected when only the UI exists.
- Audio routing is functional when it has not been tested.
- CAN bus communication works when only simulation is present.
- A custom boot experience works when it has not been deployed.
- An external application is embedded when it merely launches separately.

Mark capabilities as simulated, implemented, verified, or pending as appropriate.

## E. Verify dependencies and APIs

Use current authoritative documentation.

Inspect installed packages and actual source code when necessary.

Do not invent Qt APIs, Python packages, Linux commands, or CarPlay capabilities.

Do not introduce dependencies based solely on assumptions.

## F. Resolve ordinary implementation decisions autonomously

Make reasonable decisions about:

- File organization.
- Naming.
- Component structure.
- Testing frameworks.
- Internal API design.
- Styling.
- Error handling.
- Implementation details.

Document significant assumptions.

Only request owner input when it is genuinely necessary, such as:

- Vehicle identification.
- Exact hardware model.
- Electrical wiring confirmation.
- Physical hardware testing.
- Account credentials or authorization.
- Irreversible or privileged operations requiring approval.
- A major product choice that cannot reasonably be inferred.

Do not block all development because a future vehicle-specific detail is unknown.

Implement the relevant abstraction and simulation first.

## G. Preserve maintainability

Avoid:

- Giant monolithic QML files.
- Giant Python application classes.
- Global mutable state without ownership.
- Circular dependencies.
- Hardcoded platform-specific assumptions.
- Uncontrolled process spawning.
- Unsafe shell execution.
- Unnecessary microservices.
- Unnecessary design patterns.

Favor simple, explicit, well-tested implementations.

## H. Perform testing

After implementing a feature:

- Run the relevant tests.
- Run linting.
- Check for regressions.
- Launch the application when possible.
- Inspect errors.
- Fix defects you discover.

If a required test cannot run, explain why.

Do not present unexecuted tests as passed.

## I. Maintain repository hygiene

Keep configuration, generated files, caches, secrets, dependencies, and build artifacts organized.

Use `.gitignore` appropriately.

Make coherent changes.

Use clear commit messages if you have authorization to create commits.

Do not overwrite or delete unrelated work.

Do not automatically publish the repository, push changes to a remote, or expose credentials.

## J. Report actual progress

At meaningful checkpoints, summarize:

- What was implemented.
- Which files or components changed.
- What works.
- What was tested.
- Test results.
- What remains simulated.
- What requires physical hardware.
- Significant decisions.
- Known limitations.
- The next implementation milestone.

Be specific and concise.

Do not provide a vague completion statement when the application remains incomplete.

---

# 27. Acceptance criteria for the first major milestone

The first major milestone is a working automotive shell running on a development machine in simulation mode.

It is complete only when:

1. A documented command launches the application.
2. The application has a polished, coherent automotive visual design.
3. The main navigation works.
4. Home, Media, Vehicle, CarPlay, Applications, and Settings screens exist and are navigable.
5. The media controls interact with a functioning simulated media service.
6. Volume changes propagate through a real controller/service/state pipeline.
7. Simulated vehicle telemetry changes over time.
8. Vehicle gauges update reactively.
9. CarPlay connection states can be simulated.
10. Application launch behavior is abstracted behind a platform interface.
11. Settings persist across application restarts.
12. Missing or unavailable services produce meaningful UI states.
13. The project has a working automated test suite.
14. Relevant tests and linting have actually been run.
15. The project includes useful development documentation.
16. Simulation and real hardware modes are clearly separated.
17. No feature is falsely presented as verified physical hardware integration.

The result should be a foundation that can genuinely be extended into the complete head unit.

It should not be a disposable prototype requiring a rewrite.

---

# 28. Acceptance criteria for the first in-vehicle release

The first usable in-vehicle release should support:

- Automatic boot into the automotive shell.
- Responsive touchscreen interface.
- Stable Linux audio through the HiFiBerry DAC.
- External microphone support for tested use cases.
- Wireless CarPlay using the confirmed compatible adapter.
- Spotify and navigation through CarPlay.
- Reliable return to the native automotive shell.
- Basic native Linux application launching.
- A maintenance terminal.
- Native system volume control.
- Basic connectivity settings.
- Verified passive vehicle telemetry or an explicitly disabled vehicle subsystem.
- Safe automotive power sequencing.
- Graceful shutdown.
- Useful logging and recovery.

Every feature in this list must be verified on the actual target hardware before describing the release as ready for permanent vehicle installation.

Advanced features such as a custom compositor, full native Spotify browsing, manufacturer-specific controls, and split-screen do not need to delay the first usable release.

---

# 29. Your immediate task

Begin now.

Do not merely provide a conceptual answer, a list of technologies, or another high-level prompt.

You are being given this document so that you can actually begin building the project.

Your immediate responsibilities are:

1. Inspect the current repository and development environment.
2. Identify the minimum necessary tools and dependencies.
3. Establish a practical architecture consistent with this specification.
4. Document important decisions and unresolved technical details.
5. Create the initial repository structure.
6. Implement the development foundation.
7. Build the first working Qt Quick/PySide6 automotive shell.
8. Implement the simulated media and vehicle services.
9. Connect those services to reactive UI components.
10. Add initial settings persistence.
11. Add meaningful automated tests.
12. Run the application and available tests.
13. Resolve any implementation errors you encounter.
14. Update the README, AGENTS.md, and roadmap.
15. Report the actual state of the project.

If you are able to complete Phase 1 within your available execution context, proceed to the next logical milestone rather than stopping at a purely conceptual plan.

If you encounter a platform-specific blocker, implement the remaining independent features and document the blocker precisely.

Do not halt because the CarPlay adapter, vehicle, or Raspberry Pi is not physically connected to the development computer.

For the initial implementation, use simulation mode.

Prioritize delivering an excellent, functional foundation over prematurely attempting every advanced capability.

The end goal is a reliable, extensible automotive Linux operating environment that I can continue developing for years.

Build it accordingly.