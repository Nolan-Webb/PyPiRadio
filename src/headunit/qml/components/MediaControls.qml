import QtQuick
import QtQuick.Layouts
import ".."

RowLayout {
    id: root
    spacing: 10
    ActionButton { objectName: "previousButton"; iconName: "previous"; Accessible.name: "Previous track"; visible: shell.media.state.canSkip; enabled: shell.media.state.available; onClicked: shell.media.previous() }
    ActionButton { objectName: "playButton"; iconName: shell.media.state.playing ? "pause" : "play"; Accessible.name: shell.media.state.playing ? "Pause" : "Play"; primary: true; visible: shell.media.state.canPlay; enabled: shell.media.state.available; onClicked: shell.media.togglePlay() }
    ActionButton { objectName: "nextButton"; iconName: "next"; Accessible.name: "Next track"; visible: shell.media.state.canSkip; enabled: shell.media.state.available; onClicked: shell.media.next() }
}
