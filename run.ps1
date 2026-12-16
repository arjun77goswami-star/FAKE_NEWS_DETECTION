Set-Location -Path $PSScriptRoot

Write-Host "====================================================================" -ForegroundColor Cyan
Write-Host "   AI-Powered Fake News Detection & Credibility Analysis System   " -ForegroundColor Green
Write-Host "====================================================================" -ForegroundColor Cyan

$PythonExe = ".\.venv\Scripts\python.exe"

if (-not (Test-Path $PythonExe)) {
    Write-Host "[INFO] Virtual environment not found. Searching for system Python..." -ForegroundColor Yellow
    $sysPython = (Get-Command python -ErrorAction SilentlyContinue) ?? (Get-Command py -ErrorAction SilentlyContinue)
    if (-not $sysPython) {
        Write-Host "[ERROR] Python is not installed on this machine. Please install Python 3.10+ from python.org." -ForegroundColor Red
        Pause
        exit 1
    }
    Write-Host "[*] Creating virtual environment (.venv)..." -ForegroundColor Cyan
    & $sysPython.Source -m venv .venv
    Write-Host "[*] Installing project dependencies..." -ForegroundColor Cyan
    & $PythonExe -m pip install -r requirements.txt
}

Write-Host "`n[OK] Starting local offline web server..." -ForegroundColor Green
Write-Host "[URL] Web Application:     http://127.0.0.1:5000" -ForegroundColor Yellow
Write-Host "[URL] Analytics Dashboard: http://127.0.0.1:5000/dashboard" -ForegroundColor Yellow
Write-Host "`nLaunching your browser in 2 seconds..." -ForegroundColor Gray
Write-Host "Press Ctrl+C in this terminal window anytime to stop the server." -ForegroundColor Gray
Write-Host "====================================================================`n" -ForegroundColor Cyan

Start-Job -ScriptBlock { Start-Sleep -Seconds 2; Start-Process "http://127.0.0.1:5000" } | Out-Null

& $PythonExe app.py
