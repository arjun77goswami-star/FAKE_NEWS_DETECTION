@echo off
setlocal
cd /d "%~dp0"

echo ====================================================================
echo    AI-Powered Fake News Detection ^& Credibility Analysis System
echo ====================================================================
echo.

set "PYTHON_EXE=.venv\Scripts\python.exe"

if exist "%PYTHON_EXE%" (
    goto :RUN_APP
)

echo [INFO] First-time setup detected. Checking for Python...
where python >nul 2>nul
if %errorlevel% neq 0 (
    where py >nul 2>nul
    if %errorlevel% neq 0 (
        echo.
        echo ====================================================================
        echo [ERROR] Python was not found on this computer!
        echo ====================================================================
        echo Please install Python 3.10+ from https://www.python.org/downloads/
        echo.
        echo IMPORTANT: When running the Python installer, remember to check:
        echo           [X] "Add python.exe to PATH"
        echo ====================================================================
        echo.
        pause
        exit /b 1
    ) else (
        set "SYS_PYTHON=py"
    )
) else (
    set "SYS_PYTHON=python"
)

echo [1/3] Creating virtual environment (.venv)...
%SYS_PYTHON% -m venv .venv
if %errorlevel% neq 0 (
    echo [ERROR] Failed to create virtual environment.
    pause
    exit /b 1
)

echo [2/3] Installing dependencies from requirements.txt...
echo (This takes about 1-2 minutes on first run, please wait...)
%PYTHON_EXE% -m pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies. Please check your internet connection for first-time setup.
    pause
    exit /b 1
)

echo [3/3] Setup successfully completed!
echo.

:RUN_APP
echo.
echo [OK] Starting local offline web server...
echo [URL] Web Application:     http://127.0.0.1:5000
echo [URL] Analytics Dashboard: http://127.0.0.1:5000/dashboard
echo.
echo Launching your browser...
echo Press Ctrl+C in this terminal window anytime to stop the server.
echo ====================================================================
echo.

start /b "" cmd /c "timeout /t 2 /nobreak >nul & start http://127.0.0.1:5000"

"%PYTHON_EXE%" app.py
pause
