# Velora 0.1.0 — Test Report & Feature Verification

**Test Environment:** QEMU 11.1.0 (`q35`, `4 vCPU`, `6144 MiB RAM`, `VGA` / `bochs-drm`, `OVMF UEFI`, disposable `32 GiB` `qcow2` disk)  
**ISO Tested:** `I:\veloraos\dist\velora-0.1.0-amd64.iso`  
**SHA256:** `b98e02fc9e60479f8846b066d4474538527c65de2e91c0b49de4f3454b473f75`

## Verification Results

| # | Check | Status | Evidence |
|---|---|---|---|
| 1 | ISO boots into graphical live desktop (UEFI) | Implemented and tested | `01-boot-uefi.png`, `12-greeter-v2.png`, `14-plasma-full.png` |
| 2 | Top panel (Velora launcher, Global Menu, clock, tray, lock/power) | Implemented and tested | `15-after-close.png`, `17-dark-mode.png` |
| 3 | Bottom floating dock (launcher, pinned apps, trash) | Implemented and tested | `16-konsole.png` (dock pill visible; `dodgewindows` active) |
| 4 | Traffic-light window buttons (Red/Yellow/Green top-left, muted inactive) | Implemented and tested | `13-velora-desktop.png`, `14-plasma-full.png`, `19-dark-applied.png`, `20b-systemsettings.png` |
| 5 | Light and dark themes (`Velora-Light` / `Velora-Dark` + `velora-theme-switch`) | Implemented and tested | `16-konsole.png` (Light), `19-dark-applied.png` & `20b-systemsettings.png` (Dark) |
| 6 | Reduced motion & lightweight presets | Implemented (untested in UI click) | Configured in `velora-welcome.py` (`kwriteconfig6` + KWin reconfigure) |
| 7 | English (`Inter`) & Persian (`Vazirmatn`) fonts + `us,ir` layout | Implemented and tested | `18-dark-konsole.png` (`fc-match Inter` & `fc-match Vazirmatn`), `16-konsole.png` (`EN` indicator, `فارسی` button) |
| 8 | Bundled applications launch (Konsole, System Settings, Velora Welcome) | Implemented and tested | `13-velora-desktop.png`, `17-dark-mode.png`, `20b-systemsettings.png` |
| 9 | Networking in live VM | Implemented and tested | `18-dark-konsole.png` (`ping 1.1.1.1` 162 ms) |
| 10 | Installation onto blank virtual disk (`velora-test-disk.qcow2`) | Implemented and tested | `23b-partitions.png` -> `39-calamares-finish.png` (`All done.`) |
| 11 | Installed system boots after removing ISO (UEFI + Plymouth + SDDM) | Implemented and tested | `40-installed-sddm.png` (Velora Plymouth), `42b-sddm.png` (SDDM prompt for `velora`, no autologin) |
| 12 | Newly created user receives Velora defaults | Implemented and tested | `44-installed-desktop.png`, `45-installed-plasma-full.png` |
| 13 | No build-host secrets in image | Implemented and tested | Clean chroot from official ISO; live user `kubuntu`, installed user `velora` |

## Untested / Blocked / Future Enhancements
- **Legacy BIOS boot:** ISO includes El Torito BIOS boot record (`eltorito.img`) from base Kubuntu 26.04.1, but only UEFI was booted in QEMU. (Implemented but untested)
- **Physical Mixed-GPU (Intel UHD 750 + NVIDIA RTX 3050) & Multi-Monitor:** Requires physical hardware validation; QEMU `bochs-drm` does not exercise PRIME offloading or physical DisplayPort/HDMI connectors. (Blocked in VM)
- **Live Greeter & Calamares Slide Branding:** Greeter and Calamares slideshow retain upstream Kubuntu branding. (Optional future enhancement)
