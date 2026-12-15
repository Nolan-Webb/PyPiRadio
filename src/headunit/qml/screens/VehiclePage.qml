import QtQuick
import QtQuick.Layouts
import ".."
import "../components"

Page {
    heading: "In tune with the drive."
    subtitle: "Generated signals with source, timestamp and freshness. These are not vehicle measurements."
    RowLayout {
        width: parent.width; spacing: Theme.gap
        ActionButton { text: "Live demo"; selected: shell.telemetryMode === "live"; onClicked: shell.setTelemetryMode("live") }
        ActionButton { text: "Freeze feed"; selected: shell.telemetryMode === "frozen"; onClicked: shell.setTelemetryMode("frozen") }
        ActionButton { text: "Disconnect"; selected: shell.telemetryMode === "offline"; onClicked: shell.setTelemetryMode("offline") }
        Item { Layout.fillWidth: true }
    }
    GridLayout {
        width: parent.width; columns: 2; columnSpacing: Theme.space; rowSpacing: Theme.space
        Gauge { title: "Road speed"; reading: shell.vehicle.state.speed; maximum: shell.preferences.state.units === "metric" ? 160 : 100; large: true; Layout.fillWidth: true }
        Gauge { title: "Engine speed"; reading: shell.vehicle.state.rpm; maximum: 7000; large: true; Layout.fillWidth: true }
        Gauge { title: "Coolant temperature"; reading: shell.vehicle.state.coolant; maximum: shell.preferences.state.units === "metric" ? 120 : 248; Layout.fillWidth: true }
        Gauge { title: "Battery voltage"; reading: shell.vehicle.state.battery; maximum: 16; Layout.fillWidth: true }
    }
    LabelText { width: parent.width; text: "A frozen feed becomes stale after 1.5 seconds. Missing and stale values display —. CAN reception, diagnostics and vehicle controls are not enabled."; color: Theme.muted; font.pixelSize: Theme.small }
}
