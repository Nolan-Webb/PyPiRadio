import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import "."
import "components"

ApplicationWindow {
    id: window
    objectName: "mainWindow"
    visible: true
    width: 1280; height: 800
    minimumWidth: 800; minimumHeight: 480
    title: "Aperture · Automotive shell · Simulation"
    color: Theme.background
    font.family: Theme.font
    property string clockText: Qt.formatTime(new Date(), "h:mm AP")
    Binding { target: Theme; property: "light"; value: shell.preferences.state.theme === "light" }
    Binding { target: Theme; property: "animations"; value: shell.preferences.state.animations }
    Timer { interval: 1000; repeat: true; running: true; onTriggered: window.clockText = Qt.formatTime(new Date(), "h:mm AP") }
    Shortcut { sequence: "Alt+Home"; onActivated: shell.home() }
    Shortcut { sequence: "Escape"; onActivated: shell.home() }
    Shortcut { sequence: "F11"; onActivated: window.visibility === Window.FullScreen ? window.showNormal() : window.showFullScreen() }

    ColumnLayout {
        anchors.fill: parent
        spacing: 0
        Rectangle {
            Layout.fillWidth: true; Layout.preferredHeight: 64; color: Theme.background
            RowLayout {
                anchors.fill: parent; anchors.leftMargin: 24; anchors.rightMargin: 24; spacing: 18
                LabelText { text: "A /"; font.pixelSize: 24; color: Theme.accent; font.weight: Font.Bold }
                LabelText { text: "APERTURE"; font.pixelSize: 13; font.letterSpacing: 3; font.weight: Font.DemiBold }
                Badge { }
                Item { Layout.fillWidth: true }
                LabelText { visible: window.width >= 1050; text: "Phone · " + shell.carplay.state.status; color: Theme.muted; font.pixelSize: Theme.small }
                LabelText { visible: window.width >= 1150; text: "Wi-Fi / BT unavailable"; color: Theme.muted; font.pixelSize: Theme.small }
                LabelText { text: window.clockText; font.pixelSize: Theme.body }
            }
        }
        RowLayout {
            Layout.fillWidth: true; Layout.fillHeight: true; spacing: 0
            Rectangle {
                Layout.preferredWidth: 92; Layout.fillHeight: true; color: Theme.background
                Column {
                    anchors.horizontalCenter: parent.horizontalCenter
                    anchors.top: parent.top
                    anchors.topMargin: 16
                    spacing: window.height < 700 ? 2 : 12
                    Repeater {
                        model: shell.applications.filter(a => a.kind === "qml")
                        delegate: AbstractButton {
                            id: nav
                            required property var modelData
                            objectName: "nav" + modelData.page
                            width: 76; height: window.height < 700 ? 48 : 68
                            Accessible.name: modelData.name
                            onClicked: shell.navigate(modelData.page)
                            background: Rectangle { radius: 14; color: shell.page === nav.modelData.page ? Theme.raised : "transparent"; border.color: nav.visualFocus ? Theme.accent : "transparent" }
                            contentItem: Column {
                                spacing: 5
                                Icon { anchors.horizontalCenter: parent.horizontalCenter; name: nav.modelData.icon; color: shell.page === nav.modelData.page ? Theme.accent : Theme.muted; width: window.height < 700 ? 20 : 24; height: width }
                                LabelText { anchors.horizontalCenter: parent.horizontalCenter; text: nav.modelData.name === "Applications" ? "Apps" : nav.modelData.name; font.pixelSize: 11; color: shell.page === nav.modelData.page ? Theme.text : Theme.muted }
                            }
                        }
                    }
                }
            }
            Loader {
                id: pageLoader
                objectName: "pageLoader"
                Layout.fillWidth: true; Layout.fillHeight: true
                source: "screens/" + shell.page + "Page.qml"
            }
        }
        Rectangle {
            Layout.fillWidth: true; Layout.preferredHeight: 94; color: Theme.surface
            Rectangle { width: parent.width; height: 1; color: Theme.border }
            RowLayout {
                anchors.fill: parent; anchors.margins: 20; spacing: 16
                Icon { name: "music"; color: Theme.accent; visible: window.width >= 1000 }
                ColumnLayout {
                    Layout.fillWidth: true; Layout.minimumWidth: 100; spacing: 2
                    LabelText { text: shell.media.state.available ? shell.media.state.title : "Media unavailable"; elide: Text.ElideRight; wrapMode: Text.NoWrap; Layout.fillWidth: true; font.weight: Font.DemiBold }
                    LabelText { text: "SIMULATED · " + shell.media.state.artist; elide: Text.ElideRight; wrapMode: Text.NoWrap; Layout.fillWidth: true; color: Theme.muted; font.pixelSize: 11 }
                }
                MediaControls { }
                Rectangle { Layout.leftMargin: 4; Layout.rightMargin: 4; width: 1; height: 34; color: Theme.border }
                ActionButton { iconName: shell.audio.state.muted ? "mute" : "volume"; Accessible.name: "Toggle mute"; enabled: shell.audio.state.available; selected: shell.audio.state.muted; onClicked: shell.audio.toggleMute() }
                TouchSlider {
                    objectName: "volumeSlider"
                    Layout.preferredWidth: window.width < 1050 ? 100 : 170
                    from: 0; to: 100; stepSize: 1
                    value: shell.audio.state.volume
                    enabled: shell.audio.state.available
                    Accessible.name: "Simulated master volume"
                    onMoved: shell.audio.setVolume(Math.round(value))
                }
                LabelText { text: shell.audio.state.available ? shell.audio.state.volume + "%" : "—"; Layout.preferredWidth: 44; color: Theme.muted }
            }
        }
    }
    Rectangle {
        visible: shell.notice !== ""
        anchors.horizontalCenter: parent.horizontalCenter
        anchors.bottom: parent.bottom; anchors.bottomMargin: 110
        width: Math.min(parent.width - 140, 780)
        height: noticeRow.implicitHeight + 24
        radius: 14; color: Theme.raised; border.color: Theme.warning
        RowLayout {
            id: noticeRow
            anchors.fill: parent; anchors.margins: 12; spacing: 12
            LabelText { text: shell.notice; Layout.fillWidth: true; font.pixelSize: 14 }
            ActionButton { text: "Dismiss"; onClicked: shell.notify("") }
        }
    }
}
