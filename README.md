# VeloraOS

<p align="center">
  <img src="branding/velora-wordmark.svg" alt="VeloraOS" width="320" />
</p>

A modern Ubuntu-based Linux distribution with a macOS-inspired desktop experience.

VeloraOS (currently at version `0.1.0`) is built on **Ubuntu 26.04.1 LTS** (*Resolute Raccoon*, `amd64`) featuring **KDE Plasma 6.6**, **KWin Wayland**, macOS-inspired traffic-light window controls, a slim top menu bar, a centered floating dock, and full English/Persian support.

---

## Project Vision & Goals

- **Familiar, Refined Desktop Experience**: Deliver a cohesive macOS-inspired layout on top of KDE Plasma 6.6 and KWin Wayland without sacrificing Linux flexibility.
- **Bilingual First-Class Support**: Provide seamless English and Persian (Farsi) typography, keyboard layouts, and system defaults out of the box.
- **Reproducible ISO Builds**: Maintain a clean, scriptable build pipeline using WSL2 (`ext4`) on Windows hosts and QEMU/OVMF for automated UEFI verification.

---

## Features & Capabilities

- **Desktop Environment**: KDE Plasma 6.6 on KWin Wayland.
- **Window Decorations**: Custom Aurorae traffic-light window decorations (`Velora-Light` and `Velora-Dark`).
- **Theming & Branding**: Original Velora SVG logo, wordmark, light/dark wallpapers, KSplash, and Plymouth boot splash.
- **Native Welcome & Theme Switcher**: PyQt6-based `velora-welcome` onboarding application and `velora-theme-switch` utility (`packages/velora-welcome/`).
- **Preconfigured Defaults**: Curated `/etc/skel` desktop, GTK 3/4, shortcut, Fontconfig (`65-velora-fonts.conf`), and SDDM (`velora.conf`) configurations.

---

## Repository Structure

```text
veloraos/
├── branding/               # Velora SVG logo, wordmark, wallpapers, and Plymouth boot splash
├── config/                 # /etc/skel desktop/GTK/shortcut defaults and system /etc configs
├── dist/                   # Release artifacts (SHA256SUMS, manifests, screenshots; ISOs excluded)
├── docs/                   # Design system, base selection, test report, and release notes
├── packages/
│   └── velora-welcome/     # Native PyQt6 Welcome app and theme switcher
├── scripts/                # Host inspection, theme installation, WSL2 ISO builder, QEMU runner
└── themes/                 # Aurorae decorations, color schemes, Plasma Look-and-Feel, KSplash
```

---

## System Requirements

Based on the verified build and QEMU UEFI test environment:

- **Architecture**: `amd64` (x86_64)
- **Firmware**: UEFI (tested with OVMF)
- **ISO Size**: ~4.76 GB (`velora-0.1.0-amd64.iso`)

---

## Installation Instructions

1. Obtain the `velora-0.1.0-amd64.iso` image (see [Release & ISO Hosting](#release--iso-hosting)).
2. Verify the checksum against `dist/SHA256SUMS`.
3. Flash the ISO to a USB drive or mount it in a UEFI-enabled virtual machine (e.g., QEMU with OVMF).
4. Boot into the live session and follow the system installer.

---

## Build Instructions (Windows Host + WSL2)

1. **Inspect the host environment**:
   ```powershell
   .\scripts\inspect-env.ps1
   ```
2. **Build the bootable ISO** (runs inside `velora-builder` WSL2 on `ext4`):
   ```powershell
   .\scripts\build-iso.ps1
   ```
3. **Boot the live ISO in QEMU (UEFI)**:
   ```powershell
   .\scripts\vm-test.ps1 -Mode live -Boot uefi -FreshDisk
   ```
4. **Boot the installed virtual disk after installation**:
   ```powershell
   .\scripts\vm-test.ps1 -Mode installed -Boot uefi
   ```

---

## Screenshots

Captured UEFI boot and live/installed desktop screenshots are available in [`dist/screenshots/`](dist/screenshots/):

| Live Desktop (Light) | Dark Mode & System Settings |
|---|---|
| ![VeloraOS Light Desktop](dist/screenshots/14-plasma-full.png) | ![VeloraOS Dark Mode](dist/screenshots/19-dark-applied.png) |

| Installed SDDM Login | Installed Desktop |
|---|---|
| ![VeloraOS SDDM](dist/screenshots/42b-sddm.png) | ![VeloraOS Installed](dist/screenshots/45-installed-plasma-full.png) |

## Documentation

- [Architecture](docs/ARCHITECTURE.md)
- [Build Guide](docs/BUILD_GUIDE.md)
- [Testing Guide](docs/TESTING.md) & [Test Report](docs/test-report.md)
- [Hardware Compatibility](docs/HARDWARE_COMPATIBILITY.md)
- [Known Limitations](docs/known-limitations.md)
- [Release Process](docs/RELEASE_PROCESS.md)
- [Project Audit](docs/PROJECT_AUDIT.md)
- [Third-Party Notices](THIRD_PARTY_NOTICES.md)

---

## Release & ISO Hosting

The `velora-0.1.0-amd64.iso` image (~4.76 GB) exceeds GitHub's 2 GB per-file limit for GitHub Releases and is excluded from this Git repository. Alternative hosting options (such as a dedicated object storage bucket, SourceForge, or torrent/mirror) should be used for distributing the ISO binary, while checksums (`dist/SHA256SUMS`) and manifests (`dist/package-manifest.txt`) remain tracked here.

---

## Roadmap

See [ROADMAP.md](ROADMAP.md) for planned milestones and upcoming work.

---

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting pull requests or opening issues.

---

## Security

To report a security vulnerability, please review [SECURITY.md](SECURITY.md).

---

## License

No license file has been added yet. All rights are reserved by the repository owner until an explicit open-source license is selected and committed.
