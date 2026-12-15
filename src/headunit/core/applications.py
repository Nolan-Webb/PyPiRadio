from dataclasses import dataclass


@dataclass(frozen=True)
class Application:
    id: str
    name: str
    description: str
    icon: str
    page: str
    kind: str = "qml"
    maintenance: bool = False


APPLICATIONS = (
    Application("home", "Home", "Your drive, at a glance", "home", "Home"),
    Application("carplay", "CarPlay", "Phone connection simulator", "phone", "CarPlay"),
    Application("media", "Media", "Demo library and radio", "music", "Media"),
    Application("vehicle", "Vehicle", "Live simulated telemetry", "gauge", "Vehicle"),
    Application("applications", "Applications", "Your application library", "grid", "Applications"),
    Application("settings", "Settings", "Make yourself at home", "settings", "Settings"),
    Application(
        "terminal", "Terminal", "Simulated external launch", "terminal", "", "external", True
    ),
)


def application(app_id: str) -> Application:
    for entry in APPLICATIONS:
        if entry.id == app_id:
            return entry
    raise ValueError("Unknown application")
