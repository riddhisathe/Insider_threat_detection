@echo off
echo ========================================
echo Setting up Windows Autostart
echo ========================================

REM Get current directory
set SCRIPT_DIR=%~dp0

REM Create shortcut in Startup folder
set STARTUP_FOLDER=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup

REM Create VBS script to run batch file hidden
echo Set WshShell = CreateObject("WScript.Shell") > "%TEMP%\CreateShortcut.vbs"
echo Set Shortcut = WshShell.CreateShortcut("%STARTUP_FOLDER%\InsiderThreatSystem.lnk") >> "%TEMP%\CreateShortcut.vbs"
echo Shortcut.TargetPath = "%SCRIPT_DIR%start_system.bat" >> "%TEMP%\CreateShortcut.vbs"
echo Shortcut.WorkingDirectory = "%SCRIPT_DIR%" >> "%TEMP%\CreateShortcut.vbs"
echo Shortcut.WindowStyle = 7 >> "%TEMP%\CreateShortcut.vbs"
echo Shortcut.Description = "Insider Threat Detection System" >> "%TEMP%\CreateShortcut.vbs"
echo Shortcut.Save >> "%TEMP%\CreateShortcut.vbs"

REM Execute VBS script
cscript //nologo "%TEMP%\CreateShortcut.vbs"
del "%TEMP%\CreateShortcut.vbs"

echo.
echo ========================================
echo Autostart configured successfully!
echo ========================================
echo The system will start automatically on Windows boot.
echo Shortcut location: %STARTUP_FOLDER%
echo ========================================
pause
