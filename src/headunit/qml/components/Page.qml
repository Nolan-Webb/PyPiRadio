import QtQuick
import QtQuick.Controls
import ".."

Item {
    id: root
    default property alias content: stack.data
    property string heading: ""
    property string subtitle: ""
    Flickable {
        anchors.fill: parent
        contentWidth: width
        contentHeight: stack.height + Theme.space * 2
        clip: true
        boundsBehavior: Flickable.StopAtBounds
        ScrollBar.vertical: ScrollBar { }
        Column {
            id: stack
            x: Theme.space; y: Theme.space
            width: parent.width - Theme.space * 2
            spacing: Theme.space
            Column {
                width: parent.width
                spacing: 4
                LabelText { text: root.heading; font.pixelSize: Theme.heading; font.weight: Font.DemiBold; width: parent.width }
                LabelText { text: root.subtitle; color: Theme.muted; font.pixelSize: Theme.small; width: parent.width }
            }
        }
    }
}
