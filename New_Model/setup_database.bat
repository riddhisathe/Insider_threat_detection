@echo off
echo ========================================
echo Setting up MySQL Database
echo ========================================
echo.

set /p MYSQL_PASSWORD="Enter MySQL root password: "
echo.

echo Creating database and tables...
mysql -u root -p%MYSQL_PASSWORD% < database_schema.sql

if %errorlevel% equ 0 (
    echo.
    echo [SUCCESS] Database setup complete!
    echo.
    echo Tables created:
    echo   - organization
    echo   - user_activity
    echo   - task_insights
    echo   - alert_logs
    echo   - restricted_files
    echo   - device_whitelist
    echo.
) else (
    echo.
    echo [ERROR] Database setup failed!
    echo Please check your MySQL password and try again.
    echo.
)

pause
