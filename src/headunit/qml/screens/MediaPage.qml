import QtQuick
import QtQuick.Layouts
import ".."
import "../components"

Page {
    heading: "Set the tone."
    subtitle: "A unified media interface. Demo sources simulate playback without producing sound."
    RowLayout {
        width: parent.width; spacing: Theme.gap
        ActionButton { text: "Demo library"; iconName: "music"; selected: shell.media.state.source === "library"; onClicked: shell.media.selectSource("library") }
        ActionButton { text: "Demo radio"; selected: shell.media.state.source === "radio"; onClicked: shell.media.selectSource("radio") }
        Item { Layout.fillWidth: true }
    }
    Panel {
        width: parent.width; height: 350
        RowLayout {
            anchors.fill: parent; anchors.margins: 24; spacing: 32
            Art { Layout.preferredWidth: Math.min(290, parent.width * 0.35); Layout.fillHeight: true }
            ColumnLayout {
                Layout.fillWidth: true; spacing: 12
                Badge { text: shell.media.state.available ? "SIMULATED SOURCE" : "SERVICE UNAVAILABLE"; tint: shell.media.state.available ? Theme.accent : Theme.warning }
                Item { Layout.fillHeight: true }
                LabelText { text: shell.media.state.title; font.pixelSize: 34; font.weight: Font.DemiBold; Layout.fillWidth: true }
                LabelText { text: shell.media.state.artist; color: Theme.muted; Layout.fillWidth: true }
                TouchSlider {
                    objectName: "seekSlider"
                    Layout.fillWidth: true; visible: shell.media.state.canSeek
                    enabled: shell.media.state.available
                    from: 0; to: Math.max(1, shell.media.state.duration); value: shell.media.state.position
                    Accessible.name: "Track position"
                    onMoved: shell.media.seek(value)
                }
                LabelText {
                    text: shell.media.state.canSeek ? Math.floor(shell.media.state.position / 60) + ":" + ("0" + Math.floor(shell.media.state.position % 60)).slice(-2) + " / " + Math.floor(shell.media.state.duration / 60) + ":" + ("0" + Math.floor(shell.media.state.duration % 60)).slice(-2) : "LIVE DEMO · Seeking and skipping unavailable"
                    color: Theme.muted; font.pixelSize: Theme.small; Layout.fillWidth: true
                }
                MediaControls { }
                Item { Layout.fillHeight: true }
            }
        }
    }
    LabelText { width: parent.width; text: "CarPlay, Bluetooth and local file playback will join this interface after their Linux integrations are verified."; color: Theme.muted; font.pixelSize: Theme.small }
}
