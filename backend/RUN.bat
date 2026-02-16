@echo off
REM ===================================================
REM MVP Bank Fraud Detection System - Auto Setup
REM ===================================================
REM This script sets up and runs the system automatically
REM ===================================================

echo.
echo ===============================================
echo  MVP Bank Fraud Detection System - Setup
echo ===============================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed!
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation
    pause
    exit /b 1
)

echo [1/3] Python found: 
python --version
echo.

REM Create virtual environment
echo [2/3] Creating virtual environment...
if not exist venv (
    python -m venv venv
    echo Virtual environment created
) else (
    echo Virtual environment already exists
)
echo.

REM Activate and install dependencies
echo [3/3] Installing dependencies...
call venv\Scripts\activate.bat
pip install -r requirements.txt >nul 2>&1

if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo ===============================================
echo  Setup Complete!
echo ===============================================
echo.
echo Your system is ready to use!
echo.
pause

REM Start the backend server
echo Starting backend server...
echo.
echo Server running on: http://localhost:5000
echo.
echo Press CTRL+C to stop the server
echo.
call venv\Scripts\activate.bat
python app.py
