# VeloraOS Architecture

VeloraOS `0.1.0` is an Ubuntu 26.04.1 LTS (*Resolute Raccoon*, `amd64`) desktop distribution built by customizing an official Kubuntu 26.04.1 base ISO inside a WSL2 `ext4` chroot environment.

## Core Stack

- **Base OS**: Ubuntu 26.04.1 LTS (`amd64`)
- **Desktop Environment**: KDE Plasma 6.6 on KWin Wayland
- **Display Manager**: SDDM (`config/system/etc/sddm.conf.d/velora.conf`)
- **Boot Splash**: Plymouth (`branding/plymouth/velora/`)
- **Window Decorations**: Custom Aurorae SVG themes (`themes/aurorae/Velora-Light`, `Velora-Dark`)
- **Typography**: `Inter` (English/Latin) and `Vazirmatn` (Persian/RTL) via `config/system/etc/fonts/conf.d/65-velora-fonts.conf`
- **Native Apps**: `velora-welcome` (PyQt6) and `velora-theme-switch` (`packages/velora-welcome/`)

## Directory Layout

- `branding/`: Original Velora SVG logo, wordmark, light/dark wallpapers, and Plymouth theme.
- `config/skel/`: Default user profile (`/etc/skel/.config/`) for KDE Plasma, KWin, GTK 3/4, shortcuts, and keyboard layouts (`us,ir`).
- `config/system/`: System-wide `/etc` overrides (Fontconfig, SDDM).
- `packages/velora-welcome/`: PyQt6 onboarding app, `.desktop` launcher, and CLI theme switcher.
- `scripts/`: Host environment inspection (`inspect-env.ps1`), ISO builder (`build-iso.ps1` / `build-iso.sh`), theme installer (`install-themes.sh`), Aurorae generator (`generate_aurorae.py`), QEMU runner (`vm-test.ps1` / `qmp-helper.py`), and cleanup (`cleanup.ps1`).
- `themes/`: Aurorae decorations, KDE color schemes, Plasma Look-and-Feel packages (`org.velora.light`, `org.velora.dark`), and KSplash (`org.velora.splash`).
