import QtQuick 2.15

Rectangle {
    id: root
    color: "#0F172A"

    property int stage

    Column {
        anchors.centerIn: parent
        spacing: 20

        Image {
            anchors.horizontalCenter: parent.horizontalCenter
            source: "images/velora-logo.png"
            width: 96
            height: 96
            fillMode: Image.PreserveAspectFit
            smooth: true
        }

        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Velora"
            color: "#F3F4F8"
            font.family: "Inter"
            font.pixelSize: 22
            font.weight: Font.DemiBold
        }

        Rectangle {
            anchors.horizontalCenter: parent.horizontalCenter
            width: 160
            height: 4
            radius: 2
            color: "#1E293B"

            Rectangle {
                height: parent.height
                radius: 2
                color: "#4C8DFF"
                width: Math.max(24, parent.width * Math.min(1.0, root.stage / 6.0))
                Behavior on width {
                    NumberAnimation { duration: 180; easing.type: Easing.OutCubic }
                }
            }
        }
    }
}
