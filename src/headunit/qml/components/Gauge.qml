import QtQuick
import QtQuick.Layouts
import ".."

Panel {
    id: root
    property string title: "Speed"
    property var reading: ({display: "—", quality: "unavailable", unit: "", value: null})
    property real maximum: 160
    property bool large: false
    implicitHeight: large ? 230 : 170
    ColumnLayout {
        anchors.fill: parent; anchors.margins: Theme.space
        spacing: 8
        RowLayout {
            Layout.fillWidth: true
            LabelText { text: root.title; color: Theme.muted; Layout.fillWidth: true }
            Rectangle { width: 6; height: 6; radius: 3; color: root.reading.quality === "simulated" ? Theme.accent : Theme.warning }
        }
        RowLayout {
            Layout.fillWidth: true
            Layout.fillHeight: true
            LabelText { text: root.reading.display; font.pixelSize: root.large ? 68 : 42; font.weight: Font.Light; Layout.alignment: Qt.AlignBottom }
            LabelText { text: root.reading.unit; color: Theme.muted; font.pixelSize: Theme.small; Layout.alignment: Qt.AlignBottom; Layout.bottomMargin: 12 }
            Item { Layout.fillWidth: true }
        }
        Rectangle {
            Layout.fillWidth: true; height: 4; radius: 2; color: Theme.raised
            Rectangle {
                width: parent.width * (root.reading.quality === "simulated" ? Math.min(1, Math.max(0, root.reading.value / root.maximum)) : 0)
                height: 4; radius: 2; color: Theme.accent
                Behavior on width { NumberAnimation { duration: Theme.animations ? 100 : 0 } }
            }
        }
        LabelText { text: root.reading.quality.toUpperCase(); color: root.reading.quality === "simulated" ? Theme.muted : Theme.warning; font.pixelSize: 10; font.letterSpacing: 1.6 }
    }
}
