@echo off
echo ============================================================
echo USB INSERTION MONITOR - Starting...
echo ============================================================
echo.
cd /d "%~dp0"
python usb_monitor.py
pause
