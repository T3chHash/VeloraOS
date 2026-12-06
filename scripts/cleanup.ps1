<#
.SYNOPSIS
    Safely cleans project-owned temporary build and VM files under I:\veloraos.
#>
param(
    [switch]$IncludeVmDisks,
    [switch]$IncludeCache
)
$ErrorActionPreference = 'Stop'

Write-Host "Cleaning Velora temporary directories..." -ForegroundColor Yellow

# Ensure no stale chroot mounts exist in velora-builder before removing build artifacts
wsl -d velora-builder -u root -- bash -c "for m in /root/velora-work/squashfs/dev/pts /root/velora-work/squashfs/dev /root/velora-work/squashfs/proc /root/velora-work/squashfs/sys; do mountpoint -q \$m && umount -lf \$m || true; done; rm -rf /root/velora-work" 2>$null

if (Test-Path "I:\veloraos\build") {
    Remove-Item -Recurse -Force "I:\veloraos\build\*" -ErrorAction SilentlyContinue
}
if ($IncludeVmDisks -and (Test-Path "I:\veloraos\vm")) {
    Remove-Item -Force "I:\veloraos\vm\*.qcow2" -ErrorAction SilentlyContinue
}
if ($IncludeCache -and (Test-Path "I:\veloraos\cache")) {
    Remove-Item -Force "I:\veloraos\cache\*" -ErrorAction SilentlyContinue
}
Write-Host "Cleanup complete." -ForegroundColor Green
