pragma Singleton
import QtQuick

QtObject {
    property bool light: false
    property bool animations: true
    readonly property color background: light ? "#edf1f4" : "#0b1018"
    readonly property color surface: light ? "#ffffff" : "#141d29"
    readonly property color raised: light ? "#e3eaf0" : "#1c2938"
    readonly property color border: light ? "#ccd6df" : "#2b3949"
    readonly property color text: light ? "#142535" : "#f2f6fa"
    readonly property color muted: light ? "#526679" : "#a3b4c7"
    readonly property color accent: light ? "#00796f" : "#61e4cd"
    readonly property color accentText: light ? "#ffffff" : "#082b2a"
    readonly property color warning: light ? "#955510" : "#f5bf74"
    readonly property int space: 20
    readonly property int gap: 12
    readonly property int radius: 20
    readonly property int touch: 52
    readonly property int duration: animations ? 180 : 0
    readonly property int icon: 24
    readonly property int small: 13
    readonly property int body: 16
    readonly property int heading: 30
    readonly property string font: Qt.platform.os === "windows" ? "Segoe UI" : "DejaVu Sans"
}
