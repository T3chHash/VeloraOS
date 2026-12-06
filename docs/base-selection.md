# Velora 0.1.0 — Base Distribution & Stack Selection

## Selected Base
- **Base Distribution:** Kubuntu 26.04.1 LTS (*Resolute Raccoon*, `amd64`)
- **Desktop Environment:** KDE Plasma 6.6 (Qt 6.10.2, KDE Frameworks 6.24.0)
- **Display Server:** Wayland (default session; X11 fallback only if available in base packages)
- **Kernel:** Linux 7.0 (Ubuntu 26.04 LTS kernel)
- **Support Window:** Through April 2029

## Verified Official Sources
- Kubuntu 26.04 Release Portal: https://kubuntu.org/getkubuntu
- Kubuntu 26.04.1 ISO: https://cdimage.ubuntu.com/kubuntu/releases/26.04/release/kubuntu-26.04.1-desktop-amd64.iso
- Kubuntu 26.04.1 SHA256SUMS: https://cdimage.ubuntu.com/kubuntu/releases/26.04/release/SHA256SUMS
  - `831e4d4bb85098339ba43d3502cd6619b27e76daf37246a084cd68a6413090b8 *kubuntu-26.04.1-desktop-amd64.iso`
- WSL2 Build Rootfs: https://cdimage.ubuntu.com/ubuntu-base/releases/26.04/release/ubuntu-base-26.04.1-base-amd64.tar.gz

## Rationale
1. Official Ubuntu 26.04 LTS base with native KDE Plasma 6.6 packages in supported repositories.
2. Ships Calamares/Ubuntu-family live & installer infrastructure, preserving APT, `.deb` support, security updates, and hardware/NVIDIA driver paths.
3. Native KWin + Aurorae/KDecoration + Plasma 6 panels/widgets provide macOS-style traffic-light controls, global menu (where supported), blur, and dock without fragile Plasma 5 extensions.
