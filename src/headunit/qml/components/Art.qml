import QtQuick
import ".."

Rectangle {
    id: root
    color: "#123e49"
    radius: Theme.radius
    clip: true
    gradient: Gradient {
        GradientStop { position: 0; color: "#297e7a" }
        GradientStop { position: 1; color: "#14243c" }
    }
    Repeater {
        model: 6
        Rectangle {
            required property int index
            width: root.width * 1.25
            height: width
            radius: width / 2
            x: root.width * 0.05 + index * 15
            y: root.height * 0.27 + index * 20
            color: "transparent"
            border.color: "#67c9b9"
            border.width: 1
            opacity: 0.5 - index * 0.055
        }
    }
    Text { anchors.left: parent.left; anchors.top: parent.top; anchors.margins: 24; text: "APERTURE\nSESSIONS / 01"; color: "#d8fff6"; font.family: Theme.font; font.pixelSize: 12; font.letterSpacing: 3; lineHeight: 1.5 }
    Icon { anchors.right: parent.right; anchors.bottom: parent.bottom; anchors.margins: 24; name: "music"; width: 32; height: 32; color: "#d8fff6" }
}
