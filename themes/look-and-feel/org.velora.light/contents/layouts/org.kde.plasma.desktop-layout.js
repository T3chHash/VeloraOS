// Remove existing panels on fresh layout apply
for (var id of panelIds) {
    var p = panelById(id);
    if (p) {
        p.remove();
    }
}

// 1. Top Menu Bar Panel
var topPanel = new Panel;
topPanel.location = "top";
topPanel.height = 30;
topPanel.floating = false;
topPanel.hiding = "none";

var launcher = topPanel.addWidget("org.kde.plasma.kickoff");
launcher.currentConfigGroup = ["General"];
launcher.writeConfig("icon", "velora-logo");
launcher.writeConfig("menuLabel", "");
launcher.writeConfig("favoritesPortedToKAstats", "true");

topPanel.addWidget("org.kde.plasma.appmenu");
topPanel.addWidget("org.kde.plasma.panelspacer");

var clock = topPanel.addWidget("org.kde.plasma.digitalclock");
clock.currentConfigGroup = ["Appearance"];
clock.writeConfig("showDate", "true");
clock.writeConfig("dateFormat", "custom");
clock.writeConfig("customDateFormat", "ddd MMM d");
clock.writeConfig("use24hFormat", "0");

topPanel.addWidget("org.kde.plasma.panelspacer");

var tray = topPanel.addWidget("org.kde.plasma.systemtray");
tray.currentConfigGroup = ["General"];
tray.writeConfig("extraItems", [
    "org.kde.plasma.networkmanagement",
    "org.kde.plasma.bluetooth",
    "org.kde.plasma.volume",
    "org.kde.plasma.battery",
    "org.kde.plasma.brightness",
    "org.kde.plasma.nightcolorcontrol",
    "org.kde.plasma.notifications",
    "org.kde.plasma.keyboardlayout"
]);

var lockLogout = topPanel.addWidget("org.kde.plasma.lock_logout");
lockLogout.currentConfigGroup = ["General"];
lockLogout.writeConfig("show_lockScreen", "true");
lockLogout.writeConfig("show_requestShutDown", "true");

// 2. Centered Floating Bottom Dock
var dock = new Panel;
dock.location = "bottom";
dock.height = 54;
dock.floating = true;
dock.alignment = "center";
dock.lengthMode = "fit";
dock.hiding = "dodgewindows";

var dockLauncher = dock.addWidget("org.kde.plasma.kickoff");
dockLauncher.currentConfigGroup = ["General"];
dockLauncher.writeConfig("icon", "start-here-kde-symbolic");

var tasks = dock.addWidget("org.kde.plasma.icontasks");
tasks.currentConfigGroup = ["General"];
tasks.writeConfig("launchers", [
    "applications:org.kde.dolphin.desktop",
    "applications:firefox_firefox.desktop",
    "applications:org.kde.konsole.desktop",
    "applications:org.kde.kate.desktop",
    "applications:org.kde.discover.desktop",
    "applications:systemsettings.desktop",
    "applications:org.velora.welcome.desktop"
]);
tasks.writeConfig("groupingStrategy", "1");
tasks.writeConfig("showToolTips", "true");
tasks.writeConfig("wheelEnabled", "false");
tasks.writeConfig("highlightWindows", "true");
tasks.writeConfig("indicateAudioStreams", "true");

dock.addWidget("org.kde.plasma.marginsseparator");
dock.addWidget("org.kde.plasma.trash");

// 3. Apply Velora Light Wallpaper to all desktops
var allDesktops = desktopsForActivity(currentActivity());
for (var j = 0; j < allDesktops.length; j++) {
    var d = allDesktops[j];
    d.wallpaperPlugin = "org.kde.image";
    d.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    d.writeConfig("Image", "file:///usr/share/wallpapers/Velora-Light/");
}
