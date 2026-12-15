import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import ".."

Button {
    id: root
    property string iconName: ""
    property bool primary: false
    property bool selected: false
    implicitHeight: Theme.touch
    implicitWidth: Math.max(Theme.touch, contentItem.implicitWidth + 32)
    font.family: Theme.font
    font.pixelSize: Theme.body
    Accessible.name: text || iconName
    opacity: enabled ? 1 : 0.4
    background: Rectangle {
        radius: 14
        color: root.primary ? Theme.accent : root.selected ? Theme.raised : Theme.surface
        border.color: root.visualFocus || root.selected ? Theme.accent : Theme.border
        border.width: root.visualFocus ? 2 : 1
        Rectangle { anchors.fill: parent; radius: parent.radius; color: Theme.text; opacity: root.down ? 0.12 : root.hovered ? 0.05 : 0 }
    }
    contentItem: RowLayout {
        spacing: 9
        Icon { visible: root.iconName !== ""; name: root.iconName; color: root.primary ? Theme.accentText : Theme.text; Layout.alignment: Qt.AlignVCenter }
        Text { visible: root.text !== ""; text: root.text; color: root.primary ? Theme.accentText : Theme.text; font: root.font; horizontalAlignment: Text.AlignHCenter; Layout.fillWidth: true }
    }
}
