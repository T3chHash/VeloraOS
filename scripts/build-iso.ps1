<#
.SYNOPSIS
    Builds the Velora 0.1.0 bootable ISO inside the velora-builder WSL2 distribution.
#>
$ErrorActionPreference = 'Stop'

$logFile = "I:\veloraos\logs\build-$(Get-Date -Format 'yyyyMMdd-HHmmss').log"
New-Item -ItemType Directory -Force -Path "I:\veloraos\logs" | Out-Null

Write-Host "Starting Velora 0.1.0 ISO build in WSL2 (velora-builder)..." -ForegroundColor Cyan
Write-Host "Logging to $logFile"

$prevEAP = $ErrorActionPreference
$ErrorActionPreference = 'Continue'
wsl -d velora-builder -u root -- bash /mnt/i/veloraos/scripts/build-iso.sh 2>&1 | Tee-Object -FilePath $logFile
$buildExit = $LASTEXITCODE
$ErrorActionPreference = $prevEAP
if ($buildExit -ne 0) {
    throw "ISO build failed with exit code $buildExit. See $logFile"
}

Write-Host "`nBuild completed successfully! Outputs in I:\veloraos\dist\" -ForegroundColor Green
Get-ChildItem "I:\veloraos\dist\" | Format-Table Name, Length, LastWriteTime -AutoSize
