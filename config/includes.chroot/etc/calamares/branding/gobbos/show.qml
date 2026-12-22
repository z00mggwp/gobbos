import QtQuick 2.15

Rectangle {
    color: "#0a1e10"
    function onActivate() {}
    function onLeave() {}
    Image {
        anchors.fill: parent
        source: "welcome.png"
        fillMode: Image.PreserveAspectCrop
    }
}
