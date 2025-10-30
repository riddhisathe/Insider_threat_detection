@echo off
echo Stopping all system components...
echo.

taskkill /F /FI "WINDOWTITLE eq Real-time Monitor*" 2>nul
taskkill /F /FI "WINDOWTITLE eq Behavioral Detector*" 2>nul
taskkill /F /FI "WINDOWTITLE eq Admin Dashboard*" 2>nul

echo.
echo All components stopped!
echo.
pause
