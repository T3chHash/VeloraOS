# Velora 0.1.0 Release Notes

**Release:** Velora 0.1.0 (`amd64` / `x86_64`)  
**Base:** Kubuntu 26.04.1 LTS (*Resolute Raccoon*)  
**Desktop:** KDE Plasma 6.6 on Wayland, KWin, Aurorae, Qt 6.10.2  
**Kernel:** Linux 7.0  

## Highlights
- **macOS-Inspired Interface:**
  - Slim top bar with Velora launcher, Global Application Menu (for supported apps), centered clock/calendar, system tray (network, Bluetooth, audio, brightness, Night Color, notifications, EN/FA keyboard indicator), and lock/power controls.
  - Centered, floating, rounded bottom dock (`dodgewindows` intelligent hiding) with pinned apps, launcher, and Trash.
  - Custom Aurorae `Velora-Light` and `Velora-Dark` window decorations with top-left Red (Close), Yellow (Minimize), and Green (Maximize/Restore) traffic-light controls, hover glyphs, and muted inactive states.
- **Unified Design System:** Consistent `VeloraLight` and `VeloraDark` color schemes, `Inter` + `Vazirmatn` + `JetBrains Mono` typography, 12px window corner radii, and Standard / Reduced Motion / Lightweight presets.
- **Velora Welcome (`velora-welcome`):** Native PyQt6 onboarding app with live English/Persian (RTL) switching, Light/Dark theme switching (`velora-theme-switch`), motion presets, keyboard/region shortcuts, updates, driver management, and System Settings access.
- **English & Persian Ready:** Preconfigured `us` and `ir` keyboard layouts with `Alt+Shift` toggle and Fontconfig shaping via `Vazirmatn`.
- **Full Ubuntu Compatibility:** Preserves APT, `.deb` packages, KDE System Settings modules, Calamares installer, and Ubuntu hardware/NVIDIA driver paths.
