import QtQuick
import QtQuick.Layouts
import ".."
import "../components"

Page {
    heading: "Make it yours."
    subtitle: "Preferences save automatically. Hardware settings remain unavailable until integrated."
    Panel {
        width: parent.width; height: appearance.implicitHeight + 40
        ColumnLayout {
            id: appearance
            anchors.left: parent.left; anchors.right: parent.right; anchors.top: parent.top; anchors.margins: Theme.space; spacing: 16
            LabelText { text: "Appearance & units"; font.pixelSize: 22 }
            Flow {
                Layout.fillWidth: true; spacing: 10
                ActionButton { objectName: "darkThemeButton"; text: "Night"; selected: shell.preferences.state.theme === "dark"; onClicked: shell.preferences.setTheme("dark") }
                ActionButton { objectName: "lightThemeButton"; text: "Day"; selected: shell.preferences.state.theme === "light"; onClicked: shell.preferences.setTheme("light") }
                ActionButton { text: "Metric"; selected: shell.preferences.state.units === "metric"; onClicked: shell.preferences.setUnits("metric") }
                ActionButton { text: "Imperial"; selected: shell.preferences.state.units === "imperial"; onClicked: shell.preferences.setUnits("imperial") }
                ActionButton { text: shell.preferences.state.animations ? "Motion on" : "Motion off"; onClicked: shell.preferences.setAnimations(!shell.preferences.state.animations) }
            }
        }
    }
    Panel {
        width: parent.width; height: audioInfo.implicitHeight + 40
        ColumnLayout {
            id: audioInfo
            anchors.left: parent.left; anchors.right: parent.right; anchors.top: parent.top; anchors.margins: Theme.space; spacing: 12
            LabelText { text: "Audio & connectivity"; font.pixelSize: 22 }
            LabelText { text: "Output  /  " + shell.audio.state.output + "\nInput    /  " + shell.audio.state.input; color: Theme.muted; Layout.fillWidth: true; lineHeight: 1.5 }
            LabelText { text: "Use the persistent volume control below. Real output/input selection, microphone gain, Wi-Fi, Bluetooth and display brightness are unavailable in this build."; font.pixelSize: Theme.small; color: Theme.muted; Layout.fillWidth: true }
        }
    }
    Panel {
        width: parent.width; height: lab.implicitHeight + 40
        ColumnLayout {
            id: lab
            anchors.left: parent.left; anchors.right: parent.right; anchors.top: parent.top; anchors.margins: Theme.space; spacing: 14
            LabelText { text: "Simulation lab"; font.pixelSize: 22 }
            LabelText { text: "Test graceful degradation and recovery without touching any physical devices."; color: Theme.muted; font.pixelSize: 13; Layout.fillWidth: true }
            Flow {
                Layout.fillWidth: true; spacing: 10
                ActionButton { text: shell.audio.state.available ? "Fail audio service" : "Restore audio"; selected: !shell.audio.state.available; onClicked: shell.setServiceAvailable("audio", !shell.audio.state.available) }
                ActionButton { text: shell.media.state.available ? "Fail media service" : "Restore media"; selected: !shell.media.state.available; onClicked: shell.setServiceAvailable("media", !shell.media.state.available) }
                ActionButton { text: shell.maintenance ? "End maintenance" : "Start maintenance"; selected: shell.maintenance; onClicked: shell.setMaintenance(!shell.maintenance) }
            }
            LabelText { text: "Maintenance is a simulation-only session gate and resets on exit. Parked status is unknown. Real terminal access and privileged controls are not enabled."; color: Theme.warning; font.pixelSize: 13; Layout.fillWidth: true }
        }
    }
    LabelText { width: parent.width; text: "APERTURE 0.1.0  /  Qt Quick + Python\nSimulation profile · no hardware integrations enabled"; color: Theme.muted; font.pixelSize: 12; lineHeight: 1.5 }
}
