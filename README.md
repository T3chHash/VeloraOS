<div align="center">

<img src="branding/velora-logo.svg" alt="Velora Logo" width="110" />

# Velora OS

**A calm, macOS-inspired Ubuntu 26.04.1 LTS desktop powered by KDE Plasma 6.6 on Wayland.**

[![Release](https://img.shields.io/badge/Release-0.1.0-2F6FED?style=for-the-badge)](docs/release-notes.md)
[![Base](https://img.shields.io/badge/Ubuntu-26.04.1%20LTS-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)](docs/base-selection.md)
[![Desktop](https://img.shields.io/badge/KDE%20Plasma-6.6%20Wayland-1D99F3?style=for-the-badge&logo=kde&logoColor=white)](docs/design-system.md)
[![Architecture](https://img.shields.io/badge/Arch-amd64%20%2F%20x86__64-16181D?style=for-the-badge)](#)
[![Languages](https://img.shields.io/badge/Languages-English%20%7C%20%D9%81%D8%A7%D8%B1%D8%B3%DB%8C-28C840?style=for-the-badge)](#english--persian-support)

[Features](#-key-features) • [Screenshots](#-screenshots) • [Shortcuts](#-keyboard-shortcuts) • [Build from Source](#-build-from-source) • [USB & Dual-Boot](#-usb-flash--dual-boot) • [Docs](#-documentation)

</div>

---

## ✨ Overview

**Velora 0.1.0** is a real, bootable, and installable Linux desktop distribution built on **Kubuntu 26.04.1 LTS (*Resolute Raccoon*)** with **Linux 7.0**, **KDE Plasma 6.6**, **Qt 6.10.2**, and **KWin Wayland**. It preserves full Ubuntu compatibility (APT, `.deb` packages, Calamares installer, KDE System Settings, and hardware/NVIDIA driver paths) while delivering a cohesive, macOS-inspired spatial interface.

---

## 🎯 Key Features

| Component | Implementation |
| :--- | :--- |
| **Traffic-Light Window Controls** | Custom Aurorae themes (`Velora-Light` & `Velora-Dark`) with top-left **Red** (Close), **Yellow** (Minimize), and **Green** (Maximize/Restore) buttons, hover glyphs, and muted inactive states. |
| **Slim Top Bar** | Velora launcher, native **Global Application Menu** (for supported Qt/GTK apps), centered clock/calendar, system tray (Network, Bluetooth, Audio, Brightness, Night Color, Notifications, `EN`/`FA` layout), and Lock/Power controls. |
| **Floating Bottom Dock** | Centered, rounded Plasma 6 floating dock (`dodgewindows` intelligent auto-hide) with pinned apps, launcher, grouped windows, and Trash. |
| **Unified Design System** | Coordinated `VeloraLight` and `VeloraDark` color schemes, 12px window radii, `Inter` + `Vazirmatn` + `JetBrains Mono` typography, and `velora-theme-switch` CLI helper. |
| **Velora Welcome App** | Native PyQt6 onboarding app (`velora-welcome`) with instant **English / فارسی (RTL)** switching, Light/Dark mode, Standard / Reduced Motion / Lightweight presets, updates, drivers, and shortcuts. |
| **Full System Settings** | Complete native KDE System Settings modules backed by real Ubuntu/Plasma services — no static mocks. |

---

## 📸 Screenshots

> Captured directly from the running UEFI QEMU virtual machine (`dist/screenshots/`).

<table>
  <tr>
    <td align="center" width="50%">
      <img src="dist/screenshots/16-konsole.png" alt="Velora Light Desktop" /><br />
      <sub><b>Velora Light Desktop</b> — Top bar, traffic-light controls, dock &amp; Welcome app</sub>
    </td>
    <td align="center" width="50%">
      <img src="dist/screenshots/19-dark-applied.png" alt="Velora Dark & Global Menu" /><br />
      <sub><b>Velora Dark + Global Menu</b> — Konsole menu bar integrated into the top panel</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="dist/screenshots/20b-systemsettings.png" alt="System Settings" /><br />
      <sub><b>System Settings</b> — Native Plasma 6.6 modules with Velora Dark decorations</sub>
    </td>
    <td align="center" width="50%">
      <img src="dist/screenshots/40-installed-sddm.png" alt="Velora Plymouth Boot Splash" /><br />
      <sub><b>Boot Splash</b> — Custom Velora Plymouth theme on installed UEFI boot</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="dist/screenshots/39-calamares-finish.png" alt="Calamares Installer" /><br />
      <sub><b>Calamares Installer</b> — Completed installation onto virtual disk</sub>
    </td>
    <td align="center" width="50%">
      <img src="dist/screenshots/44-installed-desktop.png" alt="Installed User Session" /><br />
      <sub><b>Installed User Session</b> — New user inherits Velora defaults automatically</sub>
    </td>
  </tr>
</table>

---

## ⌨️ Keyboard Shortcuts

| Shortcut | Action |
| :--- | :--- |
| `Alt + Space` | Open **KRunner** quick search |
| `Alt + Shift` | Switch **English (`us`) / Persian (`ir`)** keyboard layout |
| `Meta + W` | Toggle **Workspace Overview** |
| `Meta + Ctrl + F` | Toggle **Window Full Screen** (separate from Green maximize) |
| `Meta + L` | **Lock Screen** |

---

## 🌐 English & Persian Support

- Preconfigured **English (`us`)** and **Persian (`ir`)** keyboard layouts (`Alt+Shift` toggle) with panel indicator.
- Fontconfig fallback chain pairing **Inter** (Latin), **Vazirmatn** (Persian/Arabic shaping), and **JetBrains Mono** (monospace).
- Native **RTL layout switching** inside `velora-welcome` and Qt/KDE applications.

---

## 🗂️ Repository Structure

```text
veloraos/
├── branding/                  # Velora SVG logo, wordmark, light/dark wallpapers, Plymouth splash
├── themes/
│   ├── aurorae/               # Velora-Light & Velora-Dark traffic-light window decorations
│   ├── color-schemes/         # VeloraLight.colors & VeloraDark.colors
│   ├── ksplash/               # org.velora.splash desktop splash
│   └── look-and-feel/         # org.velora.light & org.velora.dark Plasma 6 global themes + layouts
├── config/
│   ├── skel/.config/          # Default user configs (/etc/skel) for Plasma, KWin, GTK 3/4, shortcuts
│   └── system/etc/            # System Fontconfig & SDDM configuration
├── packages/velora-welcome/   # Native PyQt6 Welcome app & velora-theme-switch CLI
├── scripts/                   # Host inspection, theme install, WSL2 ISO builder, QEMU test & cleanup
├── docs/                      # Design system, base selection, test report, release notes, limitations
└── dist/                      # Release ISO, SHA256SUMS, package manifest & VM screenshots
```

---

## 🛠️ Build from Source

Builds run cleanly on a Windows host using **WSL2 (`Ubuntu 26.04.1`)** on an `ext4` filesystem so Linux permissions, symlinks, and chroot operations behave accurately.

1. **Inspect host environment:**
   ```powershell
   .\scripts\inspect-env.ps1
   ```
2. **Build the bootable ISO** (verifies base Kubuntu 26.04.1 ISO checksum, customizes rootfs in chroot, repacks SquashFS with `zstd`, and builds hybrid UEFI/BIOS ISO):
   ```powershell
   .\scripts\build-iso.ps1
   ```
3. **Test in a disposable QEMU UEFI VM:**
   ```powershell
   # Boot live session
   .\scripts\vm-test.ps1 -Mode live -Boot uefi -FreshDisk

   # Boot installed virtual disk (without ISO)
   .\scripts\vm-test.ps1 -Mode installed -Boot uefi
   ```
4. **Clean temporary build/VM artifacts:**
   ```powershell
   .\scripts\cleanup.ps1
   ```

---

## 💾 USB Flash & Dual-Boot

- **Artifact:** `dist/velora-0.1.0-amd64.iso` (`5,106,702,336` bytes)
- **SHA256:** `b98e02fc9e60479f8846b066d4474538527c65de2e91c0b49de4f3454b473f75`

1. Flash `velora-0.1.0-amd64.iso` to a USB drive using **Rufus** in **DD Image mode** (`Write in DD Image mode`).
2. Temporarily disable **Secure Boot** in BIOS if booting custom unsigned media.
3. Boot the USB via your motherboard Boot Menu (`F8` / `F12` / `Del`). *(On NVIDIA RTX GPUs, if the live session blanks, press `e` in GRUB and append `nomodeset` after `quiet splash`.)*
4. In the installer's **Partitions** step, choose **Install alongside** to preserve Windows and enable the GRUB dual-boot menu on startup.

---

## 📚 Documentation

- [Design System](docs/design-system.md) — Color tokens, typography, spacing, radii, and motion presets
- [Base Selection](docs/base-selection.md) — Verified upstream Ubuntu/Kubuntu 26.04.1 LTS sources and checksums
- [Hardware & Titlebars](docs/hardware-and-titlebars.md) — GTK/CSD behavior and Intel + NVIDIA hybrid GPU notes
- [Release Notes](docs/release-notes.md) — Velora 0.1.0 highlights
- [Test Report](docs/test-report.md) — Live and installed QEMU UEFI verification results
- [Known Limitations](docs/known-limitations.md) — Current scope and hardware testing notes
