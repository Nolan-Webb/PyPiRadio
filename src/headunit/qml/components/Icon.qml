import QtQuick
import QtQuick.Shapes
import ".."

Item {
    id: root
    property string name: "home"
    property color color: Theme.text
    implicitWidth: Theme.icon
    implicitHeight: Theme.icon
    readonly property var paths: ({
        "home": "M3 11 L12 3 L21 11 M5 10 L5 21 L10 21 L10 15 L14 15 L14 21 L19 21 L19 10",
        "phone": "M8 2 L16 2 Q18 2 18 4 L18 20 Q18 22 16 22 L8 22 Q6 22 6 20 L6 4 Q6 2 8 2 M10 18 L14 18",
        "music": "M9 17 L9 5 L20 3 L20 15 M9 8 L20 6 M9 17 C9 22 1 22 2 18 C3 15 9 15 9 17 M20 15 C20 20 12 20 13 16 C14 13 20 13 20 15",
        "gauge": "M4 19 A10 10 0 1 1 20 19 M12 13 L17 7 M12 3 L12 5 M3 12 L5 12 M19 12 L21 12 M8 20 L16 20",
        "grid": "M3 3 L9 3 L9 9 L3 9 Z M15 3 L21 3 L21 9 L15 9 Z M3 15 L9 15 L9 21 L3 21 Z M15 15 L21 15 L21 21 L15 21 Z",
        "settings": "M4 6 L20 6 M4 12 L20 12 M4 18 L20 18 M8 3 L8 9 M16 9 L16 15 M10 15 L10 21",
        "terminal": "M4 5 L20 5 L20 20 L4 20 Z M7 9 L10 12 L7 15 M12 16 L17 16",
        "play": "M8 4 L20 12 L8 20 Z",
        "pause": "M8 4 L8 20 M16 4 L16 20",
        "next": "M5 5 L15 12 L5 19 Z M19 5 L19 19",
        "previous": "M19 5 L9 12 L19 19 Z M5 5 L5 19",
        "volume": "M3 9 L7 9 L12 5 L12 19 L7 15 L3 15 Z M16 8 Q20 12 16 16 M19 4 Q26 12 19 20",
        "mute": "M3 9 L7 9 L12 5 L12 19 L7 15 L3 15 Z M17 9 L23 15 M23 9 L17 15",
        "arrow": "M4 12 L20 12 M14 6 L20 12 L14 18",
        "check": "M4 12 L9 17 L20 6"
    })
    Shape {
        width: 24; height: 24
        anchors.centerIn: parent
        scale: Math.min(root.width, root.height) / 24
        ShapePath {
            strokeColor: root.color
            strokeWidth: 1.8
            fillColor: "transparent"
            capStyle: ShapePath.RoundCap
            joinStyle: ShapePath.RoundJoin
            PathSvg { path: root.paths[root.name] || root.paths["grid"] }
        }
    }
}
