# VeloraOS Build Guide

VeloraOS is built on a Windows host using **WSL2** (with an `ext4` virtual disk for Linux permissions and chroot support) and tested with **QEMU + OVMF (UEFI)**.

## Prerequisites

- Windows 10/11 with WSL2 enabled (`velora-builder` distro)
- PowerShell 5.1+
- Base ISO cached in `cache/` (handled by the build scripts)

## Build Steps

1. **Inspect the host environment**:
   ```powershell
   .\scripts\inspect-env.ps1
   ```
2. **Build the bootable ISO**:
   ```powershell
   .\scripts\build-iso.ps1
   ```
   This invokes `scripts/build-iso.sh` inside WSL2, applies `branding/`, `themes/`, `config/`, and `packages/velora-welcome/`, regenerates the squashfs and ISO, and writes `dist/velora-0.1.0-amd64.iso` and `dist/SHA256SUMS`.
3. **Verify in QEMU (UEFI)**:
   ```powershell
   .\scripts\vm-test.ps1 -Mode live -Boot uefi -FreshDisk
   ```
4. **Boot installed virtual disk**:
   ```powershell
   .\scripts\vm-test.ps1 -Mode installed -Boot uefi
   ```
5. **Clean temporary build artifacts** (preserves `dist/`):
   ```powershell
   .\scripts\cleanup.ps1
   ```
