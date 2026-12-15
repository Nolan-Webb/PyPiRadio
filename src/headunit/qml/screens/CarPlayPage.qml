import QtQuick
import QtQuick.Layouts
import ".."
import "../components"

Page {
    heading: "Bring your world along."
    subtitle: "CarPlay connection lab · simulation only"
    Panel {
        width: parent.width; height: 310
        RowLayout {
            anchors.fill: parent; anchors.margins: 32; spacing: 32
            Rectangle {
                Layout.preferredWidth: 150; Layout.preferredHeight: 220; radius: 26
                color: Theme.background; border.color: Theme.border; border.width: 2
                Icon { anchors.centerIn: parent; name: "phone"; color: Theme.accent; width: 52; height: 52 }
                Rectangle { width: 40; height: 4; radius: 2; color: Theme.border; anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; anchors.bottomMargin: 16 }
            }
            ColumnLayout {
                Layout.fillWidth: true; spacing: 16
                Badge { text: "SIMULATED · " + shell.carplay.state.status.toUpperCase() }
                LabelText { text: shell.carplay.state.status === "connected" ? "Demo phone connected" : "A connection, on your terms."; font.pixelSize: 28; Layout.fillWidth: true }
                LabelText { text: shell.carplay.state.detail; color: Theme.muted; Layout.fillWidth: true }
                Flow {
                    Layout.fillWidth: true; spacing: 10
                    ActionButton { text: "Add adapter"; visible: shell.carplay.state.status === "unavailable"; primary: true; onClicked: shell.carplayScenario("attach") }
                    ActionButton { text: shell.carplay.state.status === "ready" ? "Pair demo phone" : "Retry connection"; visible: ["ready", "disconnected", "error"].indexOf(shell.carplay.state.status) >= 0; primary: true; onClicked: shell.carplay.connectPhone() }
                    ActionButton { text: "Disconnect phone"; visible: shell.carplay.state.status === "connected"; onClicked: shell.carplay.disconnectPhone() }
                }
            }
        }
    }
    Flow {
        width: parent.width; spacing: Theme.gap
        ActionButton { text: "Simulate receiver crash"; enabled: shell.carplay.state.status !== "unavailable"; onClicked: shell.carplayScenario("fail") }
        ActionButton { text: "Remove adapter"; enabled: shell.carplay.state.status !== "unavailable"; onClicked: shell.carplayScenario("detach") }
    }
    LabelText { width: parent.width; text: "No receiver has been selected or launched. Real wireless pairing, video, microphone and call audio require the confirmed adapter and Raspberry Pi. CarPlay connectivity does not provide Linux internet access."; color: Theme.muted; font.pixelSize: Theme.small }
}
