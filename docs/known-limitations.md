# Velora 0.1.0 — Known Limitations

1. **Physical Mixed-GPU (Intel UHD 750 + NVIDIA RTX 3050):** Tested only in QEMU (`VGA` / `bochs-drm`). Real-hardware multi-monitor + NVIDIA proprietary driver behavior must be validated on the target PC.
2. **Legacy BIOS Boot:** El Torito BIOS boot metadata is preserved in the ISO, but only UEFI boot was exercised in QEMU.
3. **Live Plymouth & Calamares Slides:** The installed system displays the custom Velora Plymouth boot splash (`40-installed-sddm.png`); the live ISO's `casper/initrd` and Calamares slideshow retain upstream Kubuntu assets.
4. **KDE Welcome Center:** Appeared alongside Velora Welcome on the live ISO; `/etc/skel/.config/autostart/org.kde.plasma-welcome.desktop` (`Hidden=true`) suppresses it for newly created users.
5. **Client-Side Decoration (CSD) Apps:** Apps with custom-drawn titlebars (e.g., Firefox in CSD mode, Electron apps) may retain upstream window controls rather than Aurorae traffic lights.
