#!/usr/bin/env python3
"""Velora Welcome — First-run & quick-onboarding application for Velora 0.1.0."""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QIcon, QFont
from PyQt6.QtWidgets import (
    QApplication,
    QCheckBox,
    QFrame,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

STATE_FILE = Path.home() / ".config" / "velora" / "welcome.json"

STRINGS = {
    "en": {
        "title": "Welcome to Velora 0.1.0",
        "subtitle": "An Ubuntu-based desktop with a calm, macOS-inspired workspace.",
        "lang_btn": "فارسی",
        "appearance": "Appearance",
        "light": "Velora Light",
        "dark": "Velora Dark",
        "motion": "Motion & Visual Effects",
        "motion_std": "Standard Motion",
        "motion_red": "Reduced Motion",
        "motion_lite": "Lightweight",
        "input": "Keyboard & Language",
        "input_desc": "English (US) & Persian (IR) ready — switch with Alt+Shift",
        "open_kbd": "Keyboard Settings",
        "open_region": "Region & Language",
        "system": "System & Maintenance",
        "updates": "Open Updates",
        "drivers": "Driver Management",
        "settings": "System Settings",
        "shortcuts": "View Shortcuts",
        "autostart": "Show Welcome on startup",
        "shortcuts_title": "Essential Velora Shortcuts",
        "shortcuts_body": (
            "Alt + Space        Open KRunner Search\n"
            "Alt + Shift        Switch English / Persian Keyboard\n"
            "Meta + W           Workspace Overview\n"
            "Meta + Ctrl + F    Toggle Window Full Screen\n"
            "Meta + L           Lock Screen"
        ),
    },
    "fa": {
        "title": "به ولورا ۰.۱.۰ خوش آمدید",
        "subtitle": "دسکتاپ مبتنی بر اوبونتو با رابط کاربری آرام و الهام‌گرفته از macOS.",
        "lang_btn": "English",
        "appearance": "ظاهر و تم",
        "light": "تم روشن ولورا",
        "dark": "تم تیره ولورا",
        "motion": "انیمیشن و جلوه‌های بصری",
        "motion_std": "حرکت استاندارد",
        "motion_red": "کاهش حرکت",
        "motion_lite": "حالت سبک",
        "input": "صفحه‌کلید و زبان",
        "input_desc": "فارسی و انگلیسی آماده است — تغییر زبان با Alt+Shift",
        "open_kbd": "تنظیمات صفحه‌کلید",
        "open_region": "منطقه و زبان",
        "system": "سیستم و نگهداری",
        "updates": "به‌روزرسانی‌ها",
        "drivers": "مدیریت درایورها",
        "settings": "تنظیمات سیستم",
        "shortcuts": "کلیدهای میانبر",
        "autostart": "نمایش هنگام ورود به سیستم",
        "shortcuts_title": "کلیدهای میانبر اصلی ولورا",
        "shortcuts_body": (
            "Alt + Space        جستجوی سریع KRunner\n"
            "Alt + Shift        تغییر زبان فارسی / انگلیسی\n"
            "Meta + W           نمای کلی فضاهای کاری\n"
            "Meta + Ctrl + F    تمام‌صفحه کردن پنجره\n"
            "Meta + L           قفل صفحه"
        ),
    },
}


def load_state() -> dict:
    try:
        if STATE_FILE.exists():
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except Exception:
        pass
    return {"autostart": True, "lang": "en"}


def save_state(state: dict) -> None:
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


def run_detached(cmd: list[str]) -> bool:
    if not shutil.which(cmd[0]):
        return False
    subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return True


class VeloraWelcome(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.state = load_state()
        self.lang = self.state.get("lang", "en")
        self.setMinimumSize(720, 520)
        icon_path = Path("/usr/share/icons/hicolor/scalable/apps/velora-logo.svg")
        if icon_path.exists():
            self.setWindowIcon(QIcon(str(icon_path)))
        self._build_ui()
        self._apply_strings()

    def _build_ui(self) -> None:
        root = QWidget()
        self.setCentralWidget(root)
        main = QVBoxLayout(root)
        main.setContentsMargins(28, 24, 28, 20)
        main.setSpacing(18)

        # Header
        header = QHBoxLayout()
        title_box = QVBoxLayout()
        self.title_lbl = QLabel()
        self.title_lbl.setFont(QFont("Inter", 20, QFont.Weight.DemiBold))
        self.sub_lbl = QLabel()
        self.sub_lbl.setWordWrap(True)
        title_box.addWidget(self.title_lbl)
        title_box.addWidget(self.sub_lbl)
        header.addLayout(title_box, 1)

        self.lang_btn = QPushButton()
        self.lang_btn.setFixedHeight(34)
        self.lang_btn.clicked.connect(self.toggle_language)
        header.addWidget(self.lang_btn, 0, Qt.AlignmentFlag.AlignTop)
        main.addLayout(header)

        # Cards Grid
        grid = QGridLayout()
        grid.setSpacing(14)

        # Card 1: Appearance
        self.app_card, app_lay = self._card()
        self.app_lbl = QLabel()
        self.app_lbl.setFont(QFont("Inter", 12, QFont.Weight.DemiBold))
        app_lay.addWidget(self.app_lbl)
        app_btns = QHBoxLayout()
        self.light_btn = QPushButton()
        self.light_btn.clicked.connect(lambda: self.set_theme("light"))
        self.dark_btn = QPushButton()
        self.dark_btn.clicked.connect(lambda: self.set_theme("dark"))
        app_btns.addWidget(self.light_btn)
        app_btns.addWidget(self.dark_btn)
        app_lay.addLayout(app_btns)
        grid.addWidget(self.app_card, 0, 0)

        # Card 2: Motion & Effects
        self.mot_card, mot_lay = self._card()
        self.mot_lbl = QLabel()
        self.mot_lbl.setFont(QFont("Inter", 12, QFont.Weight.DemiBold))
        mot_lay.addWidget(self.mot_lbl)
        mot_btns = QHBoxLayout()
        self.mot_std_btn = QPushButton()
        self.mot_std_btn.clicked.connect(lambda: self.set_motion("standard"))
        self.mot_red_btn = QPushButton()
        self.mot_red_btn.clicked.connect(lambda: self.set_motion("reduced"))
        self.mot_lite_btn = QPushButton()
        self.mot_lite_btn.clicked.connect(lambda: self.set_motion("lightweight"))
        mot_btns.addWidget(self.mot_std_btn)
        mot_btns.addWidget(self.mot_red_btn)
        mot_btns.addWidget(self.mot_lite_btn)
        mot_lay.addLayout(mot_btns)
        grid.addWidget(self.mot_card, 0, 1)

        # Card 3: Keyboard & Language
        self.kbd_card, kbd_lay = self._card()
        self.kbd_lbl = QLabel()
        self.kbd_lbl.setFont(QFont("Inter", 12, QFont.Weight.DemiBold))
        self.kbd_desc = QLabel()
        self.kbd_desc.setWordWrap(True)
        kbd_lay.addWidget(self.kbd_lbl)
        kbd_lay.addWidget(self.kbd_desc)
        kbd_btns = QHBoxLayout()
        self.open_kbd_btn = QPushButton()
        self.open_kbd_btn.clicked.connect(lambda: self.open_kcm("kcm_keyboard"))
        self.open_reg_btn = QPushButton()
        self.open_reg_btn.clicked.connect(lambda: self.open_kcm("kcm_regionandlang"))
        kbd_btns.addWidget(self.open_kbd_btn)
        kbd_btns.addWidget(self.open_reg_btn)
        kbd_lay.addLayout(kbd_btns)
        grid.addWidget(self.kbd_card, 1, 0)

        # Card 4: System & Maintenance
        self.sys_card, sys_lay = self._card()
        self.sys_lbl = QLabel()
        self.sys_lbl.setFont(QFont("Inter", 12, QFont.Weight.DemiBold))
        sys_lay.addWidget(self.sys_lbl)
        sys_grid = QGridLayout()
        self.upd_btn = QPushButton()
        self.upd_btn.clicked.connect(lambda: run_detached(["plasma-discover", "--mode", "update"]))
        self.drv_btn = QPushButton()
        self.drv_btn.clicked.connect(self.open_drivers)
        self.set_btn = QPushButton()
        self.set_btn.clicked.connect(lambda: run_detached(["systemsettings"]))
        self.shc_btn = QPushButton()
        self.shc_btn.clicked.connect(self.show_shortcuts)
        sys_grid.addWidget(self.upd_btn, 0, 0)
        sys_grid.addWidget(self.drv_btn, 0, 1)
        sys_grid.addWidget(self.set_btn, 1, 0)
        sys_grid.addWidget(self.shc_btn, 1, 1)
        sys_lay.addLayout(sys_grid)
        grid.addWidget(self.sys_card, 1, 1)

        main.addLayout(grid, 1)

        # Footer
        footer = QHBoxLayout()
        self.autostart_cb = QCheckBox()
        self.autostart_cb.setChecked(self.state.get("autostart", True))
        self.autostart_cb.toggled.connect(self.toggle_autostart)
        footer.addWidget(self.autostart_cb)
        footer.addStretch(1)
        main.addLayout(footer)

    def _card(self) -> tuple[QFrame, QVBoxLayout]:
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.StyledPanel)
        lay = QVBoxLayout(frame)
        lay.setContentsMargins(16, 16, 16, 16)
        lay.setSpacing(10)
        return frame, lay

    def _apply_strings(self) -> None:
        s = STRINGS[self.lang]
        self.setLayoutDirection(
            Qt.LayoutDirection.RightToLeft if self.lang == "fa" else Qt.LayoutDirection.LeftToRight
        )
        self.setWindowTitle(s["title"])
        self.title_lbl.setText(s["title"])
        self.sub_lbl.setText(s["subtitle"])
        self.lang_btn.setText(s["lang_btn"])
        self.app_lbl.setText(s["appearance"])
        self.light_btn.setText(s["light"])
        self.dark_btn.setText(s["dark"])
        self.mot_lbl.setText(s["motion"])
        self.mot_std_btn.setText(s["motion_std"])
        self.mot_red_btn.setText(s["motion_red"])
        self.mot_lite_btn.setText(s["motion_lite"])
        self.kbd_lbl.setText(s["input"])
        self.kbd_desc.setText(s["input_desc"])
        self.open_kbd_btn.setText(s["open_kbd"])
        self.open_reg_btn.setText(s["open_region"])
        self.sys_lbl.setText(s["system"])
        self.upd_btn.setText(s["updates"])
        self.drv_btn.setText(s["drivers"])
        self.set_btn.setText(s["settings"])
        self.shc_btn.setText(s["shortcuts"])
        self.autostart_cb.setText(s["autostart"])

    def toggle_language(self) -> None:
        self.lang = "fa" if self.lang == "en" else "en"
        self.state["lang"] = self.lang
        save_state(self.state)
        self._apply_strings()

    def set_theme(self, mode: str) -> None:
        run_detached(["velora-theme-switch", mode])

    def set_motion(self, preset: str) -> None:
        if not shutil.which("kwriteconfig6"):
            return
        if preset == "standard":
            cmds = [
                ["kwriteconfig6", "--file", "kdeglobals", "--group", "KDE", "--key", "AnimationDurationFactor", "1"],
                ["kwriteconfig6", "--file", "kwinrc", "--group", "Plugins", "--key", "blurEnabled", "true"],
                ["kwriteconfig6", "--file", "kwinrc", "--group", "Plugins", "--key", "magiclampEnabled", "true"],
            ]
        elif preset == "reduced":
            cmds = [
                ["kwriteconfig6", "--file", "kdeglobals", "--group", "KDE", "--key", "AnimationDurationFactor", "0"],
                ["kwriteconfig6", "--file", "kwinrc", "--group", "Plugins", "--key", "blurEnabled", "true"],
                ["kwriteconfig6", "--file", "kwinrc", "--group", "Plugins", "--key", "magiclampEnabled", "false"],
            ]
        else:
            cmds = [
                ["kwriteconfig6", "--file", "kdeglobals", "--group", "KDE", "--key", "AnimationDurationFactor", "0"],
                ["kwriteconfig6", "--file", "kwinrc", "--group", "Plugins", "--key", "blurEnabled", "false"],
                ["kwriteconfig6", "--file", "kwinrc", "--group", "Plugins", "--key", "magiclampEnabled", "false"],
            ]
        for c in cmds:
            subprocess.run(c, check=False)
        if shutil.which("qdbus6"):
            subprocess.run(["qdbus6", "org.kde.KWin", "/KWin", "reconfigure"], check=False)

    def open_kcm(self, module: str) -> None:
        if not run_detached(["kcmshell6", module]):
            run_detached(["systemsettings", module])

    def open_drivers(self) -> None:
        for cmd in (
            ["kubuntu-driver-manager"],
            ["software-properties-qt", "--open-tab=4"],
            ["systemsettings"],
        ):
            if run_detached(cmd):
                return

    def show_shortcuts(self) -> None:
        s = STRINGS[self.lang]
        QMessageBox.information(self, s["shortcuts_title"], s["shortcuts_body"])

    def toggle_autostart(self, checked: bool) -> None:
        self.state["autostart"] = checked
        save_state(self.state)
        autostart_file = Path.home() / ".config" / "autostart" / "org.velora.welcome.desktop"
        if not checked and autostart_file.exists():
            autostart_file.unlink(missing_ok=True)
        elif checked:
            src = Path("/usr/share/applications/org.velora.welcome.desktop")
            if src.exists():
                autostart_file.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, autostart_file)


def main() -> None:
    app = QApplication(sys.argv)
    app.setApplicationName("Velora Welcome")
    win = VeloraWelcome()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
