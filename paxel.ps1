# paxel.ps1 — Native Windows PowerShell launcher for YC Paxel
[CmdletBinding()]
param(
    [switch]$Preflight,
    [switch]$DryRun,
    [switch]$Run,
    [ValidateSet("workspace", "all", "no-repo")]
    [string]$Mode = "workspace",
    [string]$Since = "",
    [int]$Commits = 0,
    [string]$Project = "",
    [string]$Token = "",
    [switch]$StartDocker,
    [switch]$FixMemory,
    [switch]$Clean,
    [switch]$VerboseOutput,
    [string]$BashPath = ""
)

$ErrorActionPreference = "Stop"

# Locate Python
$pythonExe = $null
if (Get-Command py -ErrorAction SilentlyContinue) {
    $pythonExe = "py"
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    $pythonExe = "python"
} elseif (Get-Command python3 -ErrorAction SilentlyContinue) {
    $pythonExe = "python3"
} else {
    Write-Error "Python 3 is required but was not found on PATH."
    exit 1
}

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
$runnerScript = Join-Path $scriptDir "scripts\paxel_runner.py"

$runnerArgs = @()

if ($Preflight) { $runnerArgs += "--preflight" }
if ($DryRun) { $runnerArgs += "--dry-run" }
if ($Run) { $runnerArgs += "--run" }
if ($Mode) { $runnerArgs += @("--mode", $Mode) }
if ($Since) { $runnerArgs += @("--since", $Since) }
if ($Commits -gt 0) { $runnerArgs += @("--commits", $Commits.ToString()) }
if ($Project) { $runnerArgs += @("--project", $Project) }
if ($Token) { $runnerArgs += @("--token", $Token) }
if ($StartDocker) { $runnerArgs += "--start-docker" }
if ($FixMemory) { $runnerArgs += "--fix-memory" }
if ($Clean) { $runnerArgs += "--clean" }
if ($VerboseOutput) { $runnerArgs += "--verbose" }
if ($BashPath) { $runnerArgs += @("--bash-path", $BashPath) }

# Default to --preflight if no execution flag is provided
if (-not $Preflight -and -not $DryRun -and -not $Run -and -not $Token) {
    $runnerArgs += "--preflight"
}

& $pythonExe $runnerScript @runnerArgs
exit $LASTEXITCODE
