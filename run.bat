@echo off
REM ELNORA BAKERY OPERATIONS TOOLKIT - Windows Launcher
echo ========================================
echo   ELNORA BAKERY OPERATIONS TOOLKIT
echo ========================================
echo.
echo Choose your interface:
echo 1. Command Line Interface (CLI)
echo 2. Graphical User Interface (GUI)
echo 3. Exit
echo.
set /p choice="Select option (1-3): "

if "%choice%"=="1" (
    echo Launching CLI version...
    python cli.pi
) else if "%choice%"=="2" (
    echo Launching GUI version...
    python gui.py
) else if "%choice%"=="3" (
    echo Goodbye!
    exit /b 0
) else (
    echo Invalid choice. Please select 1, 2, or 3.
    pause
    goto :start
)