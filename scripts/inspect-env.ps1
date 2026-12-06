<#
.SYNOPSIS
    Inspects the Windows host environment, disk space, virtualization, WSL2, and VM tools for Velora OS.
#>
$ErrorActionPreference = 'Stop'

Write-Host "=== Velora 0.1.0 Host Environment Inspection ===" -ForegroundColor Cyan

Write-Host "`n[Disk Space]" -ForegroundColor Yellow
Get-PSDrive -PSProvider FileSystem |
    Select-Object Name,
        @{N='FreeGB';E={[math]::Round($_.Free/1GB,2)}},
        @{N='UsedGB';E={[math]::Round($_.Used/1GB,2)}} |
    Format-Table -AutoSize

Write-Host "[CPU & RAM]" -ForegroundColor Yellow
$cs = Get-CimInstance Win32_ComputerSystem
$cpu = Get-CimInstance Win32_Processor | Select-Object -First 1
Write-Host ("CPU: {0} ({1} logical processors)" -f $cpu.Name, $cs.NumberOfLogicalProcessors)
Write-Host ("RAM: {0} GB" -f [math]::Round($cs.TotalPhysicalMemory/1GB, 2))
Write-Host ("VirtualizationFirmwareEnabled: {0}" -f $cpu.VirtualizationFirmwareEnabled)

Write-Host "`n[WSL2 Status]" -ForegroundColor Yellow
wsl -l -v

Write-Host "`n[VM & Build Tools]" -ForegroundColor Yellow
$tools = @('git', '7z', 'curl.exe', 'qemu-system-x86_64', 'qemu-img')
foreach ($t in $tools) {
    $cmd = Get-Command $t -ErrorAction SilentlyContinue
    if ($cmd) {
        Write-Host ("  [OK] {0} -> {1}" -f $t, $cmd.Source)
    } else {
        $localQemu = "I:\veloraos\tools\qemu\$t.exe"
        if (Test-Path $localQemu) {
            Write-Host ("  [OK] {0} -> {1}" -f $t, $localQemu)
        } else {
            Write-Host ("  [MISSING] {0}" -f $t)
        }
    }
}

Write-Host "`n[Project Root I:\veloraos]" -ForegroundColor Yellow
Get-ChildItem -Path "I:\veloraos" -Force | Select-Object Name, Mode | Format-Table -AutoSize
