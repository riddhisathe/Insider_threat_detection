@echo off
echo ========================================
echo Starting Insider Threat Detection System
echo ========================================

REM Set MySQL password (CHANGE THIS)
set MYSQL_PASSWORD=your_mysql_password

REM Start Flask Dashboard
echo [1/3] Starting Flask Dashboard...
start "Dashboard" cmd /k "cd /d %~dp0 && python realtime_dashboard.py %MYSQL_PASSWORD%"
timeout /t 3

REM Start Real-time Monitor
echo [2/3] Starting Real-time Monitor...
start "Monitor" cmd /k "cd /d %~dp0 && python realtime_monitor.py"
timeout /t 3

REM Start Behavioral Detector
echo [3/3] Starting Behavioral Detector...
start "Detector" cmd /k "cd /d %~dp0 && python behavioral_detector.py"

echo.
echo ========================================
echo System Started Successfully!
echo ========================================
echo Dashboard: http://localhost:5000
echo Login: admin / admin123
echo ========================================
pause
