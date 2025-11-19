@echo off
REM Install Dependencies for AI Sign Language Translator
REM Windows Batch Script

echo ========================================
echo AI Sign Language Translator
echo Installing Dependencies
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.10 or higher
    pause
    exit /b 1
)

echo Python found:
python --version
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip
echo.

REM Install requirements
echo Installing requirements...
python -m pip install -r requirements.txt
echo.

REM Install development dependencies
echo Installing development dependencies...
python -m pip install pytest pytest-qt pytest-cov pyinstaller
echo.

echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo To run the application in development mode:
echo   python scripts\run_dev.py
echo.
echo To build Windows executable:
echo   python scripts\build_windows.py
echo.
pause
