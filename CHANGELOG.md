# Changelog

All notable changes to **VeloraOS** will be documented in this file.

## [0.1.0] - Initial Release

### Added
- Base system built on Ubuntu 26.04.1 LTS (*Resolute Raccoon*, `amd64`) with KDE Plasma 6.6 and KWin Wayland.
- Original Velora branding assets (`branding/`): SVG logo, wordmark, light/dark wallpapers, and Plymouth boot splash.
- Custom Aurorae traffic-light window decorations (`Velora-Light`, `Velora-Dark`), color schemes, Plasma Look-and-Feel packages, and KSplash (`themes/`).
- Preconfigured `/etc/skel` desktop, GTK 3/4, keyboard shortcut, Fontconfig, and SDDM settings (`config/`).
- Native PyQt6 Welcome application (`velora-welcome`) and theme switcher (`velora-theme-switch`) in `packages/velora-welcome/`.
- Automated WSL2 ISO build pipeline and QEMU UEFI test runner (`scripts/`).
- Release manifests, `SHA256SUMS`, test report, and design documentation (`docs/`, `dist/`).
