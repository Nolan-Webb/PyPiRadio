import QtQuick
import QtQuick.Layouts
import ".."
import "../components"

Page {
    heading: "A place for everything."
    subtitle: "Built-in applications and a platform-independent launch interface."
    GridLayout {
        width: parent.width
        columns: width >= 900 ? 3 : 2
        columnSpacing: Theme.space; rowSpacing: Theme.space
        Repeater {
            model: shell.applications.filter(a => a.id !== "applications" && a.id !== "home")
            Panel {
                required property var modelData
                Layout.fillWidth: true; Layout.preferredHeight: 218
                ColumnLayout {
                    anchors.fill: parent; anchors.margins: Theme.space; spacing: 8
                    Icon { name: modelData.icon; color: Theme.accent; width: 28; height: 28 }
                    LabelText { text: modelData.name; font.pixelSize: 22; font.weight: Font.DemiBold }
                    LabelText { text: modelData.description; color: Theme.muted; font.pixelSize: 13; Layout.fillWidth: true; Layout.fillHeight: true }
                    ActionButton { text: modelData.kind === "external" ? "Simulate launch" : "Open"; onClicked: shell.launch(modelData.id) }
                }
            }
        }
    }
    LabelText { width: parent.width; text: "Terminal launch is simulated and requires a maintenance session. Native discovery, launching and compositor return-to-home will be verified on Linux. No external windows are embedded."; color: Theme.muted; font.pixelSize: Theme.small }
}
