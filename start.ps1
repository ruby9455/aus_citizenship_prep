# Launch the citizenship test prep app on Windows (needs uv: https://docs.astral.sh/uv/).
#   .\start.ps1                    -> http://localhost:8731 (this computer only)
#   .\start.ps1 -Port 9000         -> different port
#   .\start.ps1 -HostAddress 0.0.0.0 -> also reachable from other devices on your network (only on a network you trust)
# If Windows blocks the script, run it once with:
#   powershell -ExecutionPolicy Bypass -File .\start.ps1
# Progress is saved per profile name in progress.db, so the same name works on every device that reaches this computer.
param(
    [int]$Port = $(if ($env:PORT) { [int]$env:PORT } else { 8731 }),
    [string]$HostAddress = $(if ($env:HOST) { $env:HOST } else { "127.0.0.1" })
)
$ErrorActionPreference = "Stop"
Set-Location -Path $PSScriptRoot

if (-not (Get-Command uv -ErrorAction SilentlyContinue)) {
    Write-Host "uv is not installed. Install it with:"
    Write-Host '  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"'
    Write-Host "then close and reopen PowerShell and run this script again."
    exit 1
}

Write-Host "Citizenship Prep"
Write-Host "  This computer:   http://localhost:$Port"
if ($HostAddress -ne "127.0.0.1") { Write-Host "  Other devices:   http://<this computer's IP address>:$Port" }
Write-Host "  Stop with Ctrl+C"
Write-Host ""

uv run uvicorn server:app --host $HostAddress --port $Port @args
