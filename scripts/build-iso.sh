#!/bin/bash
set -euo pipefail

# Velora 0.1.0 ISO Builder — runs inside WSL2 (velora-builder) on ext4
SRC_ROOT="/mnt/i/veloraos"
BASE_ISO="$SRC_ROOT/cache/kubuntu-26.04.1-desktop-amd64.iso"
EXPECTED_SHA256="831e4d4bb85098339ba43d3502cd6619b27e76daf37246a084cd68a6413090b8"
WORK_DIR="/root/velora-work"
ISO_DIR="$WORK_DIR/iso"
SQFS_DIR="$WORK_DIR/squashfs"
OUT_ISO="$SRC_ROOT/dist/velora-0.1.0-amd64.iso"

cleanup() {
  echo "[velora] Cleaning up chroot mounts..."
  for m in "$SQFS_DIR/cdrom" "$SQFS_DIR/dev/pts" "$SQFS_DIR/dev" "$SQFS_DIR/proc" "$SQFS_DIR/sys" "$SQFS_DIR/run"; do
    if mountpoint -q "$m" 2>/dev/null; then
      umount -lf "$m" || true
    fi
  done
}
trap cleanup EXIT

if [[ ! -f "$BASE_ISO" ]]; then
  echo "[velora] ERROR: Base ISO not found at $BASE_ISO" >&2
  exit 1
fi

if [[ "${SKIP_EXTRACT:-0}" != "1" ]]; then
  echo "[velora] Verifying base ISO SHA256..."
  ACTUAL_SHA256=$(sha256sum "$BASE_ISO" | awk '{print $1}')
  if [[ "$ACTUAL_SHA256" != "$EXPECTED_SHA256" ]]; then
    echo "[velora] ERROR: SHA256 mismatch! Expected $EXPECTED_SHA256, got $ACTUAL_SHA256" >&2
    exit 1
  fi
  echo "[velora] Base ISO checksum verified."

  cleanup
  rm -rf "$WORK_DIR"
  mkdir -p "$ISO_DIR" "$SQFS_DIR" "$SRC_ROOT/dist"

  echo "[velora] Extracting base ISO to $ISO_DIR..."
  xorriso -osirrox on -indev "$BASE_ISO" -extract / "$ISO_DIR"
  chmod -R u+w "$ISO_DIR"
else
  echo "[velora] SKIP_EXTRACT=1: reusing extracted ISO at $ISO_DIR"
  cleanup
  mkdir -p "$SRC_ROOT/dist"
fi

# Detect SquashFS layout (layered vs single filesystem.squashfs)
TARGET_SQFS=""
TARGET_MANIFEST=""
TARGET_SIZE=""
if [[ -f "$ISO_DIR/casper/minimal.standard.squashfs" ]]; then
  TARGET_SQFS="$ISO_DIR/casper/minimal.standard.squashfs"
  TARGET_MANIFEST="$ISO_DIR/casper/minimal.standard.manifest"
  TARGET_SIZE="$ISO_DIR/casper/minimal.standard.size"
elif [[ -f "$ISO_DIR/casper/filesystem.squashfs" ]]; then
  TARGET_SQFS="$ISO_DIR/casper/filesystem.squashfs"
  TARGET_MANIFEST="$ISO_DIR/casper/filesystem.manifest"
  TARGET_SIZE="$ISO_DIR/casper/filesystem.size"
else
  echo "[velora] ERROR: Could not locate target SquashFS in $ISO_DIR/casper/" >&2
  ls -la "$ISO_DIR/casper/"
  exit 1
fi

if [[ "${SKIP_EXTRACT:-0}" != "1" ]]; then
  echo "[velora] Unsquashing $TARGET_SQFS..."
  unsquashfs -d "$SQFS_DIR" "$TARGET_SQFS"
fi

# If minimal.squashfs exists separately, check if we need its base binaries or if chroot works directly
# For layered images, minimal.standard.squashfs is an overlay on minimal.squashfs!
# If minimal.squashfs exists, we merge or mount overlayfs so chroot apt/dpkg works cleanly, OR unsquash minimal.squashfs as lowerdir.
USE_OVERLAY=0
LOWER_DIR="$WORK_DIR/lower"
UPPER_DIR="$WORK_DIR/upper"
OVL_WORK="$WORK_DIR/ovl-work"
if [[ -f "$ISO_DIR/casper/minimal.squashfs" && "$TARGET_SQFS" == *"minimal.standard.squashfs" ]]; then
  echo "[velora] Detected layered SquashFS; preparing overlayfs with minimal.squashfs as lowerdir..."
  USE_OVERLAY=1
  mkdir -p "$LOWER_DIR" "$UPPER_DIR" "$OVL_WORK"
  unsquashfs -d "$LOWER_DIR" "$ISO_DIR/casper/minimal.squashfs"
  # Copy existing minimal.standard contents into upperdi
  rsync -aHAX "$SQFS_DIR/" "$UPPER_DIR/"
  rm -rf "$SQFS_DIR"
  mkdir -p "$SQFS_DIR"
  mount -t overlay overlay -o "lowerdir=$LOWER_DIR,upperdir=$UPPER_DIR,workdir=$OVL_WORK" "$SQFS_DIR"
fi

echo "[velora] Mounting chroot filesystems..."
mkdir -p "$SQFS_DIR/cdrom"
mount --bind "$ISO_DIR" "$SQFS_DIR/cdrom"
mount --bind /dev "$SQFS_DIR/dev"
mount --bind /dev/pts "$SQFS_DIR/dev/pts"
mount -t proc proc "$SQFS_DIR/proc"
mount -t sysfs sysfs "$SQFS_DIR/sys"
cp -L /etc/resolv.conf "$SQFS_DIR/etc/resolv.conf" || true

echo "[velora] Installing Velora packages inside chroot..."
chroot "$SQFS_DIR" /bin/bash -c "
  set -e
  export DEBIAN_FRONTEND=noninteractive
  apt-get update
  apt-get install -y --no-install-recommends \
    fonts-inter \
    fonts-vazirmatn \
    fonts-jetbrains-mono \
    python3-pyqt6 \
    appmenu-gtk3-module
  apt-get clean
  rm -rf /var/lib/apt/lists/* /tmp/* /var/tmp/*
"

echo "[velora] Installing Velora themes, branding, and Welcome app..."
bash "$SRC_ROOT/scripts/install-themes.sh" "$SQFS_DIR" "$SRC_ROOT"

# Also copy /etc/skel/.config to live user if present in live layer, and configure Plymouth default if installed
chroot "$SQFS_DIR" /bin/bash -c "
  set -e
  if command -v update-alternatives >/dev/null 2>&1 && [[ -f /usr/share/plymouth/themes/velora/velora.plymouth ]]; then
    update-alternatives --install /usr/share/plymouth/themes/default.plymouth default.plymouth /usr/share/plymouth/themes/velora/velora.plymouth 150 || true
    update-alternatives --set default.plymouth /usr/share/plymouth/themes/velora/velora.plymouth || true
  fi
  fc-cache -f || true
"

echo "[velora] Updating package manifest..."
chroot "$SQFS_DIR" dpkg-query -W --showformat='${Package}\t${Version}\n' > "$TARGET_MANIFEST"
cp "$TARGET_MANIFEST" "$SRC_ROOT/dist/package-manifest.txt"

echo "[velora] Unmounting chroot..."
cleanup

if [[ "$USE_OVERLAY" -eq 1 ]]; then
  if mountpoint -q "$SQFS_DIR"; then
    umount -lf "$SQFS_DIR"
  fi
  PACK_SRC="$UPPER_DIR"
else
  PACK_SRC="$SQFS_DIR"
fi

echo "[velora] Repacking $TARGET_SQFS with zstd..."
rm -f "$TARGET_SQFS"
mksquashfs "$PACK_SRC" "$TARGET_SQFS" -comp zstd -Xcompression-level 16 -b 1048576 -noappend
printf "%s" "$(du -sx --block-size=1 "$PACK_SRC" | cut -f1)" > "$TARGET_SIZE"

# Update GRUB menu entries to say Velora 0.1.0
if [[ -f "$ISO_DIR/boot/grub/grub.cfg" ]]; then
  sed -i 's/Try or Install Kubuntu/Try or Install Velora 0.1.0/g; s/Kubuntu/Velora/g' "$ISO_DIR/boot/grub/grub.cfg"
fi

echo "[velora] Updating md5sum.txt..."
(cd "$ISO_DIR" && find . -type f -not -name md5sum.txt -not -path './isolinux/*' -print0 | xargs -0 md5sum > md5sum.txt)

echo "[velora] Rebuilding hybrid bootable ISO using base El Torito metadata..."
EL_TORITO_ARGS=$(xorriso -indev "$BASE_ISO" -report_el_torito as_mkisofs 2>/dev/null | grep -v '^-V ' | tr '\n' ' ')
# Fallback if report_el_torito is empty
if [[ -z "$EL_TORITO_ARGS" ]]; then
  echo "[velora] ERROR: Failed to extract El Torito boot metadata from base ISO." >&2
  exit 1
fi

eval xorriso -as mkisofs \
  -iso-level 3 \
  -r -V '"Velora 0.1.0 amd64"' \
  -o "\"$OUT_ISO\"" \
  $EL_TORITO_ARGS \
  "\"$ISO_DIR\""

echo "[velora] Generating SHA256SUMS..."
(cd "$SRC_ROOT/dist" && sha256sum "velora-0.1.0-amd64.iso" > SHA256SUMS)

echo "[velora] Build complete: $OUT_ISO"
