<#
.SYNOPSIS
    Launches Velora 0.1.0 in a disposable QEMU virtual machine (UEFI or Legacy BIOS).
#>
param(
    [ValidateSet("live", "installed")]
    [string]$Mode = "live",
    [ValidateSet("uefi", "bios")]
    [string]$Boot = "uefi",
    [int]$MemoryMB = 6144,
    [int]$Cpus = 4,
    [string]$IsoPath = "I:\veloraos\dist\velora-0.1.0-amd64.iso",
    [string]$DiskPath = "I:\veloraos\vm\velora-test-disk.qcow2",
    [switch]$FreshDisk
)
$ErrorActionPreference = 'Stop'

$qemuDir = "I:\veloraos\tools\qemu"
$qemuExe = Join-Path $qemuDir "qemu-system-x86_64.exe"
$qemuImg = Join-Path $qemuDir "qemu-img.exe"

if (-not (Test-Path $qemuExe)) {
    throw "qemu-system-x86_64.exe not found at $qemuExe"
}

New-Item -ItemType Directory -Force -Path "I:\veloraos\vm" | Out-Null

if ($FreshDisk -or -not (Test-Path $DiskPath)) {
    if (Test-Path $DiskPath) { Remove-Item -Force $DiskPath }
    & $qemuImg create -f qcow2 $DiskPath 32G | Out-Null
}

$args = @(
    "-m", $MemoryMB,
    "-smp", $Cpus,
    "-machine", "q35",
    "-cpu", "qemu64,+ssse3,+sse4.1,+sse4.2,+popcnt",
    "-device", "VGA,vgamem_mb=64",
    "-device", "qemu-xhci",
    "-device", "usb-tablet",
    "-audiodev", "dsound,id=snd0",
    "-device", "intel-hda",
    "-device", "hda-duplex,audiodev=snd0",
    "-netdev", "user,id=net0",
    "-device", "virtio-net-pci,netdev=net0",
    "-drive", "file=$DiskPath,format=qcow2,if=virtio",
    "-qmp", "tcp:127.0.0.1:4444,server,nowait"
)

if ($Boot -eq "uefi") {
    $ovmfCode = Join-Path $qemuDir "share\edk2-x86_64-code.fd"
    $ovmfVarsSrc = Join-Path $qemuDir "share\edk2-i386-vars.fd"
    $ovmfVars = "I:\veloraos\vm\ovmf-vars.fd"
    if (-not (Test-Path $ovmfVars)) {
        Copy-Item $ovmfVarsSrc $ovmfVars
    }
    $args += @("-drive", "if=pflash,format=raw,readonly=on,file=$ovmfCode")
    $args += @("-drive", "if=pflash,format=raw,file=$ovmfVars")
}

if ($Mode -eq "live") {
    if (-not (Test-Path $IsoPath)) {
        throw "ISO not found at $IsoPath"
    }
    $args += @("-cdrom", $IsoPath, "-boot", "d")
} else {
    $args += @("-boot", "c")
}

Write-Host "Launching QEMU ($Mode, $Boot)..." -ForegroundColor Cyan
& $qemuExe @args
