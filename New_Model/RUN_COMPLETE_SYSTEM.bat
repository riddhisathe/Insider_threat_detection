@echo off
color 0A
echo ========================================================================
echo           INSIDER THREAT DETECTION SYSTEM - COMPLETE LAUNCHER
echo ========================================================================
echo.

REM Stop any existing instances
echo Stopping any existing instances...
taskkill /F /FI "WINDOWTITLE eq Real-time Monitor*" 2>nul
taskkill /F /FI "WINDOWTITLE eq Behavioral Detector*" 2>nul
taskkill /F /FI "WINDOWTITLE eq Admin Dashboard*" 2>nul
timeout /t 2 >nul
echo.

REM Get MySQL password
set /p MYSQL_PASSWORD="Enter MySQL root password: "
echo.

echo [1/5] Setting up MySQL Database...
mysql -u root -p%MYSQL_PASSWORD% < database_schema_simple.sql
if %errorlevel% equ 0 (
    echo      [OK] Database setup complete
) else (
    echo      [WARNING] Database setup had issues, but continuing...
)
echo.

echo [2/4] Starting Real-time Monitor (USB/File/Network Detection)...
start "Real-time Monitor" cmd /k "python realtime_monitor.py %MYSQL_PASSWORD%"
timeout /t 2 >nul
echo      [OK] Monitor started
echo.

echo [3/4] Starting Behavioral Detector (ML Analysis)...
start "Behavioral Detector" cmd /k "python behavioral_detector.py %MYSQL_PASSWORD%"
timeout /t 2 >nul
echo      [OK] Detector started
echo.

echo [4/4] Starting Admin Dashboard...
start "Admin Dashboard" cmd /k "python realtime_dashboard.py %MYSQL_PASSWORD%"
timeout /t 3 >nul
echo      [OK] Dashboard started
echo.

echo ========================================================================
echo                    SYSTEM STARTED SUCCESSFULLY!
echo ========================================================================
echo.
echo  Dashboard URL: http://localhost:5000
echo  Login: admin / admin123
echo.
echo  Components Running:
echo    [1] Real-time Monitor  - USB, File, Network detection
echo    [2] Behavioral Detector - ML-based anomaly detection  
echo    [3] Admin Dashboard    - Web interface with live alerts
echo.
echo  Press any key to open dashboard in browser...
echo ========================================================================
pause >nul

start http://localhost:5000

echo.
echo Dashboard opened in browser!
echo.
echo To stop the system: Close all command windows
echo.
pause
