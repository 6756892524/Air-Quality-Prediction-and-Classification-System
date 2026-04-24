@echo off
REM Air Quality Prediction App - Windows Launcher
REM This script activates the virtual environment and runs the Streamlit app

echo.
echo ====================================================
echo      🌍 Air Quality Prediction System
echo ====================================================
echo.

REM Check if virtual environment exists
if not exist ".venv\Scripts\activate.bat" (
    echo ❌ Virtual environment not found!
    echo.
    echo Creating virtual environment...
    python -m venv .venv
    echo ✅ Virtual environment created
)

REM Activate virtual environment
echo Activating virtual environment...
call .venv\Scripts\activate.bat

REM Check if requirements are installed
echo.
echo Checking dependencies...
pip show streamlit >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
    echo ✅ Dependencies installed
) else (
    echo ✅ Dependencies already installed
)

REM Run the app
echo.
echo ====================================================
echo 🚀 Starting Air Quality Prediction App...
echo ====================================================
echo.
echo 📱 Open your browser and go to: http://localhost:8501
echo.
echo Press Ctrl+C to stop the app
echo.

streamlit run app.py

pause
