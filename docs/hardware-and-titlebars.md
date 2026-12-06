# Velora 0.1.0 — Hardware & Titlebar Notes

## Application Titlebars & Traffic-Light Controls
Velora configures KWin with the native Aurorae `Velora-Light` / `Velora-Dark` window decorations (`ButtonsOnLeft=XIA`, `ButtonsOnRight=`):
- **Red (Close):** Triggers KWin's normal `close` action, respecting unsaved-document prompts.
- **Yellow (Minimize):** Minimizes the window (with Magic Lamp effect in Standard Motion).
- **Green (Maximize/Restore):** Toggles maximized state. Full screen is kept separate via `Meta+Ctrl+F` or the application's View/Window menu.

### GTK & Client-Side Decoration (CSD) Applications
- GTK 3 and GTK 4 applications are configured via `~/.config/gtk-3.0/settings.ini` and `~/.config/gtk-4.0/settings.ini` with `gtk-decoration-layout=close,minimize,maximize:menu`.
- **Firefox / Snap or Flatpak Apps:** Firefox and certain Electron/CSD applications may render their own client-side titlebars or tab bars. Where Firefox uses system titlebar mode or GTK CSD, button order follows GTK settings; custom-drawn Electron frames that bypass system decorations retain their upstream controls. Velora does not patch application binaries.

## Hardware Target Notes (Mixed GPU: Intel UHD 750 + NVIDIA RTX 3050)
- Velora preserves standard Ubuntu 26.04 LTS kernel (Linux 7.0), Mesa, and `ubuntu-drivers` / `nvidia-driver` installation paths.
- **Wayland** is the default Plasma 6.6 session.
- Monitor connector names and display layouts are never hard-coded.
- **Important:** Virtual machine testing (QEMU `virtio-vga` / `std`) validates live boot, installer, desktop shell, and persistence, **not** physical multi-GPU (Intel + NVIDIA)PRIME offloading or multi-monitor connector behavior, which must be verified on physical hardware.
