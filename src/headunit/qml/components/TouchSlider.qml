import QtQuick
import QtQuick.Controls
import ".."

Slider {
    id: root
    implicitHeight: Theme.touch
    implicitWidth: 160
    opacity: enabled ? 1 : 0.4
    background: Rectangle {
        x: root.leftPadding
        y: (root.height - height) / 2
        width: root.availableWidth
        height: 5; radius: 3; color: Theme.border
        Rectangle { width: root.visualPosition * parent.width; height: parent.height; radius: 3; color: Theme.accent }
    }
    handle: Rectangle {
        x: root.leftPadding + root.visualPosition * (root.availableWidth - width)
        y: (root.height - height) / 2
        width: 24; height: 24; radius: 12
        color: Theme.accent
        border.color: root.visualFocus ? Theme.text : Theme.accent
        border.width: 2
    }
}
