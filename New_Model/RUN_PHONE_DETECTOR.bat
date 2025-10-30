@echo off
echo ======================================================================
echo ADVANCED DEVICE MONITOR - Detects Phones and USB Devices
echo ======================================================================
echo.
echo This monitor detects:
echo   - Mobile phones (Android, iPhone)
echo   - USB flash drives
echo   - External storage
echo   - ANY USB device
echo.
echo Connect your phone now and watch detection!
echo.
cd /d "%~dp0"
python advanced_device_monitor.py
pause
