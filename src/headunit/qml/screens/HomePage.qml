import QtQuick
import QtQuick.Layouts
import ".."
import "../components"

Page {
    heading: "Enjoy the journey."
    subtitle: "Your space for music, connection and the road ahead."
    GridLayout {
        width: parent.width
        columns: width >= 850 ? 2 : 1
        columnSpacing: Theme.space; rowSpacing: Theme.space
        Panel {
            Layout.fillWidth: true; Layout.preferredWidth: 550; Layout.preferredHeight: 292
            RowLayout {
                anchors.fill: parent; anchors.margins: Theme.space; spacing: 24
                Art { Layout.preferredWidth: Math.min(190, parent.width * 0.38); Layout.fillHeight: true }
                ColumnLayout {
                    Layout.fillWidth: true; spacing: 10
                    LabelText { text: "NOW PLAYING / DEMO"; color: Theme.accent; font.pixelSize: 11; font.letterSpacing: 1.5 }
                    Item { Layout.fillHeight: true }
                    LabelText { text: shell.media.state.available ? shell.media.state.title : "Media unavailable"; font.pixelSize: 28; font.weight: Font.DemiBold; Layout.fillWidth: true }
                    LabelText { text: shell.media.state.artist; color: Theme.muted; Layout.fillWidth: true }
                    LabelText { text: "Simulated playback · no audio output"; color: Theme.muted; font.pixelSize: 12; Layout.fillWidth: true }
                    Item { Layout.fillHeight: true }
                    ActionButton { text: "Open media"; iconName: "arrow"; onClicked: shell.navigate("Media") }
                }
            }
        }
        Panel {
            Layout.fillWidth: true; Layout.preferredWidth: 350; Layout.preferredHeight: 292
            ColumnLayout {
                anchors.fill: parent; anchors.margins: 24; spacing: 12
                RowLayout {
                    Layout.fillWidth: true
                    Icon { name: "phone"; color: Theme.accent; width: 32; height: 32 }
                    Item { Layout.fillWidth: true }
                    Badge { text: shell.carplay.state.status.toUpperCase(); tint: Theme.muted }
                }
                Item { Layout.fillHeight: true }
                LabelText { text: "Your phone.\nA familiar connection."; font.pixelSize: 26; Layout.fillWidth: true }
                LabelText { text: "Explore the CarPlay connection simulator."; font.pixelSize: 13; color: Theme.muted; Layout.fillWidth: true }
                ActionButton { text: "Open CarPlay"; primary: true; iconName: "arrow"; onClicked: shell.navigate("CarPlay") }
            }
        }
    }
    RowLayout {
        width: parent.width
        LabelText { text: "THE DRIVE"; color: Theme.muted; font.pixelSize: 11; font.letterSpacing: 2; Layout.fillWidth: true }
        LabelText { text: "Generated telemetry · no vehicle connected"; color: Theme.muted; font.pixelSize: 12 }
    }
    GridLayout {
        width: parent.width; columns: width >= 850 ? 4 : 2
        columnSpacing: Theme.gap; rowSpacing: Theme.gap
        Gauge { title: "Road speed"; reading: shell.vehicle.state.speed; maximum: shell.preferences.state.units === "metric" ? 160 : 100; Layout.fillWidth: true }
        Gauge { title: "Engine speed"; reading: shell.vehicle.state.rpm; maximum: 7000; Layout.fillWidth: true }
        Gauge { title: "Coolant"; reading: shell.vehicle.state.coolant; maximum: shell.preferences.state.units === "metric" ? 120 : 248; Layout.fillWidth: true }
        Gauge { title: "Battery"; reading: shell.vehicle.state.battery; maximum: 16; Layout.fillWidth: true }
    }
}
