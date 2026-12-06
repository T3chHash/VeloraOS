#!/bin/bash
set -euo pipefail

# Installs Velora 0.1.0 branding, themes, configs, and welcome app into TARGET_ROOT (default: /)
TARGET_ROOT="${1:-/}"
SRC_ROOT="${2:-/mnt/i/veloraos}"

echo "[velora] Installing themes & configs into $TARGET_ROOT from $SRC_ROOT"

# 1. Wallpapers (3840x2160 PNGs + Plasma wallpaper package metadata)
for VARIANT in Light Dark; do
  LOWER=$(echo "$VARIANT" | tr '[:upper:]' '[:lower:]')
  WDIR="$TARGET_ROOT/usr/share/wallpapers/Velora-$VARIANT"
  mkdir -p "$WDIR/contents/images"
  if command -v rsvg-convert >/dev/null 2>&1; then
    rsvg-convert -w 3840 -h 2160 "$SRC_ROOT/branding/velora-wallpaper-$LOWER.svg" -o "$WDIR/contents/images/3840x2160.png"
  else
    cp "$SRC_ROOT/branding/velora-wallpaper-$LOWER.svg" "$WDIR/contents/images/3840x2160.svg"
  fi
  cat > "$WDIR/metadata.json" <<EOF
{
    "KPlugin": {
        "Authors": [{ "Name": "Velora OS Project" }],
        "Id": "Velora-$VARIANT",
        "License": "CC-BY-SA-4.0",
        "Name": "Velora $VARIANT"
    }
}
EOF
done

# 2. Icons & Logos
mkdir -p "$TARGET_ROOT/usr/share/icons/hicolor/scalable/apps"
cp "$SRC_ROOT/branding/velora-logo.svg" "$TARGET_ROOT/usr/share/icons/hicolor/scalable/apps/velora-logo.svg"
mkdir -p "$TARGET_ROOT/usr/share/pixmaps"
cp "$SRC_ROOT/branding/velora-logo.svg" "$TARGET_ROOT/usr/share/pixmaps/velora-logo.svg"
if command -v rsvg-convert >/dev/null 2>&1; then
  rsvg-convert -w 128 -h 128 "$SRC_ROOT/branding/velora-logo.svg" -o "$TARGET_ROOT/usr/share/pixmaps/velora-logo.png"
fi

# 3. Color Schemes
mkdir -p "$TARGET_ROOT/usr/share/color-schemes"
cp "$SRC_ROOT/themes/color-schemes/VeloraLight.colors" "$TARGET_ROOT/usr/share/color-schemes/"
cp "$SRC_ROOT/themes/color-schemes/VeloraDark.colors" "$TARGET_ROOT/usr/share/color-schemes/"

# 4. Aurorae Window Decorations (Traffic-light controls)
mkdir -p "$TARGET_ROOT/usr/share/aurorae/themes"
cp -r "$SRC_ROOT/themes/aurorae/Velora-Light" "$TARGET_ROOT/usr/share/aurorae/themes/"
cp -r "$SRC_ROOT/themes/aurorae/Velora-Dark" "$TARGET_ROOT/usr/share/aurorae/themes/"

# 5. Plasma Look-and-Feel Packages
mkdir -p "$TARGET_ROOT/usr/share/plasma/look-and-feel"
cp -r "$SRC_ROOT/themes/look-and-feel/org.velora.light" "$TARGET_ROOT/usr/share/plasma/look-and-feel/"
cp -r "$SRC_ROOT/themes/look-and-feel/org.velora.dark" "$TARGET_ROOT/usr/share/plasma/look-and-feel/"

# 6. KSplash Screen
mkdir -p "$TARGET_ROOT/usr/share/plasma/look-and-feel/org.velora.splash"
cp -r "$SRC_ROOT/themes/ksplash/org.velora.splash/"* "$TARGET_ROOT/usr/share/plasma/look-and-feel/org.velora.splash/"
mkdir -p "$TARGET_ROOT/usr/share/plasma/look-and-feel/org.velora.splash/contents/splash/images"
if command -v rsvg-convert >/dev/null 2>&1; then
  rsvg-convert -w 192 -h 192 "$SRC_ROOT/branding/velora-logo.svg" -o "$TARGET_ROOT/usr/share/plasma/look-and-feel/org.velora.splash/contents/splash/images/velora-logo.png"
fi

# 7. Plymouth Boot Splash
mkdir -p "$TARGET_ROOT/usr/share/plymouth/themes/velora"
cp "$SRC_ROOT/branding/plymouth/velora/velora.plymouth" "$TARGET_ROOT/usr/share/plymouth/themes/velora/"
cp "$SRC_ROOT/branding/plymouth/velora/velora.script" "$TARGET_ROOT/usr/share/plymouth/themes/velora/"
if command -v rsvg-convert >/dev/null 2>&1; then
  rsvg-convert -w 160 -h 160 "$SRC_ROOT/branding/velora-logo.svg" -o "$TARGET_ROOT/usr/share/plymouth/themes/velora/velora-logo.png"
fi
if command -v convert >/dev/null 2>&1; then
  convert -size 220x8 xc:'#1E293B' "$TARGET_ROOT/usr/share/plymouth/themes/velora/progress-box.png"
  convert -size 216x4 xc:'#4C8DFF' "$TARGET_ROOT/usr/share/plymouth/themes/velora/progress-bar.png"
fi

# 8. Velora Welcome App & Theme Switcher
mkdir -p "$TARGET_ROOT/usr/local/bin"
cp "$SRC_ROOT/packages/velora-welcome/velora-welcome.py" "$TARGET_ROOT/usr/local/bin/velora-welcome"
cp "$SRC_ROOT/packages/velora-welcome/velora-theme-switch" "$TARGET_ROOT/usr/local/bin/velora-theme-switch"
chmod +x "$TARGET_ROOT/usr/local/bin/velora-welcome" "$TARGET_ROOT/usr/local/bin/velora-theme-switch"

mkdir -p "$TARGET_ROOT/usr/share/applications"
cp "$SRC_ROOT/packages/velora-welcome/org.velora.welcome.desktop" "$TARGET_ROOT/usr/share/applications/"

# 9. /etc/skel Defaults (copied to every newly created user + live user)
mkdir -p "$TARGET_ROOT/etc/skel/.config/gtk-3.0" \
         "$TARGET_ROOT/etc/skel/.config/gtk-4.0" \
         "$TARGET_ROOT/etc/skel/.config/autostart"
cp -r "$SRC_ROOT/config/skel/.config/"* "$TARGET_ROOT/etc/skel/.config/"
cp "$SRC_ROOT/packages/velora-welcome/org.velora.welcome.desktop" "$TARGET_ROOT/etc/skel/.config/autostart/"

# 10. System-wide Fontconfig & SDDM
mkdir -p "$TARGET_ROOT/etc/fonts/conf.d" "$TARGET_ROOT/etc/sddm.conf.d"
cp "$SRC_ROOT/config/system/etc/fonts/conf.d/65-velora-fonts.conf" "$TARGET_ROOT/etc/fonts/conf.d/"
cp "$SRC_ROOT/config/system/etc/sddm.conf.d/velora.conf" "$TARGET_ROOT/etc/sddm.conf.d/"

echo "[velora] Theme & config installation complete."
