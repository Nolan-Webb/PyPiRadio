import QtQuick
import ".."

Rectangle {
    id: root
    property string text: "SIMULATION"
    property color tint: Theme.accent
    implicitWidth: caption.implicitWidth + 24
    implicitHeight: 30
    radius: 15
    color: Theme.raised
    border.color: tint
    border.width: 1
    Text { id: caption; anchors.centerIn: parent; text: root.text; color: root.tint; font.family: Theme.font; font.pixelSize: 11; font.weight: Font.DemiBold; font.letterSpacing: 1 }
}
