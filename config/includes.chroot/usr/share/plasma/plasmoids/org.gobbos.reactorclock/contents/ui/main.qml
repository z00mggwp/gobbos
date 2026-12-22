import QtQuick
import QtQuick.Layouts
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.plasmoid

PlasmoidItem {
    id: root
    Plasmoid.backgroundHints: PlasmaCore.Types.NoBackground
    preferredRepresentation: fullRepresentation

    property date now: new Date()
    readonly property color glow: "#7cff2b"

    Timer {
        interval: 1000
        running: true
        repeat: true
        triggeredOnStart: true
        onTriggered: root.now = new Date()
    }

    fullRepresentation: Item {
        id: face
        Layout.minimumWidth: 220
        Layout.minimumHeight: 70
        Layout.preferredWidth: 330
        Layout.preferredHeight: 104
        readonly property real unit: Math.min(height, width / 3.2)

        Rectangle {
            anchors.fill: parent
            radius: face.unit * 0.2
            color: "#0a1e10"
            opacity: 0.55
            border.color: root.glow
            border.width: 1
        }

        // The sign turns one step each second
        Canvas {
            id: sign
            width: face.unit * 0.72
            height: width
            anchors.verticalCenter: parent.verticalCenter
            x: face.unit * 0.18
            rotation: root.now.getSeconds() * 6
            onPaint: {
                var g = getContext("2d");
                var m = width / 2;
                g.reset();
                g.translate(m, m);
                g.fillStyle = root.glow;
                for (var i = 0; i < 3; i++) {
                    var from = (i * 120 - 120) * Math.PI / 180;
                    g.beginPath();
                    g.arc(0, 0, m * 0.96, from, from + Math.PI / 3, false);
                    g.arc(0, 0, m * 0.32, from + Math.PI / 3, from, true);
                    g.closePath();
                    g.fill();
                }
                g.beginPath();
                g.arc(0, 0, m * 0.2, 0, 2 * Math.PI, false);
                g.fill();
            }
        }

        Column {
            anchors.left: sign.right
            anchors.leftMargin: face.unit * 0.18
            anchors.verticalCenter: parent.verticalCenter

            Item {
                width: time.implicitWidth
                height: time.implicitHeight
                // The same text a little larger and nearly transparent looks like light
                Repeater {
                    model: 3
                    Text {
                        anchors.centerIn: parent
                        text: time.text
                        font: time.font
                        color: root.glow
                        opacity: 0.12
                        scale: 1.03 + index * 0.03
                    }
                }
                Text {
                    id: time
                    text: Qt.formatTime(root.now, "HH:mm")
                    color: root.glow
                    font.family: "Inter"
                    font.weight: Font.Bold
                    font.pixelSize: face.unit * 0.5
                }
            }
            Text {
                text: "reactor stable, " + (59 - root.now.getSeconds()) + " s to the next check"
                color: "#c9ff9a"
                font.family: "Inter"
                font.pixelSize: Math.max(9, face.unit * 0.125)
            }
        }
    }
}
