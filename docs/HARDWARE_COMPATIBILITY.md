# VeloraOS Hardware Compatibility Matrix

## Verified Environments

| Environment | GPU / Display | Firmware | Status | Notes |
|---|---|---|---|---|
| QEMU 11.1.0 (`q35`, 4 vCPU, 6144 MiB RAM) | `VGA` / `bochs-drm` | OVMF UEFI | **Tested & Passing** | Live boot, Calamares install, Plymouth, SDDM, Plasma 6.6 Wayland, Light/Dark themes, `Inter`/`Vazirmatn` fonts, and networking verified (`docs/test-report.md`). |

## Pending Physical Hardware Validation

| Target Hardware | Components | Status | Notes |
|---|---|---|---|
| Primary Test PC | Intel UHD Graphics 750 + NVIDIA GeForce RTX 3050, 32 GB RAM | **Untested** | Requires physical boot testing for NVIDIA proprietary/open driver behavior, PRIME offloading, multi-monitor DisplayPort/HDMI output, audio, and Bluetooth. |
| Legacy BIOS Systems | `amd64` BIOS | **Untested** | El Torito BIOS boot record (`eltorito.img`) is inherited from Kubuntu 26.04.1, but only UEFI was booted in QEMU. |
