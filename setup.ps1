# yc-paxel — 60-second setup script for Windows PowerShell
$ErrorActionPreference = "Stop"

Write-Host "========================================================================" -ForegroundColor Cyan
Write-Host " yc-paxel — Universal Open Agent Skill Installer (Windows)" -ForegroundColor Cyan
Write-Host "========================================================================" -ForegroundColor Cyan

# Locate Python executable
$pythonExe = $null
if (Get-Command py -ErrorAction SilentlyContinue) {
    $pythonExe = "py"
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $pythonExe = "python"
} elseif (Get-Command python3 -ErrorAction SilentlyContinue) {
    $pythonExe = "python3"
} else {
    Write-Error "Python 3 standard library is required but was not found on PATH. Install Python or py launcher."
    exit 1
}

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
$installScript = Join-Path $scriptDir "scripts\install.py"

& $pythonExe $installScript --harness all --verify @args
exit $LASTEXITCODE
