@echo off
setlocal enabledelayedexpansion

echo.
echo ========================================
echo 🔍 FAILSAFE PYTHON LOCATOR
echo ========================================
echo.

:: List of common Python installation paths
set "paths=%LOCALAPPDATA%\Programs\Python\Python313;%LOCALAPPDATA%\Programs\Python\Python312;%LOCALAPPDATA%\Programs\Python\Python311;%LOCALAPPDATA%\Programs\Python\Python310;%ProgramFiles%\Python313;%ProgramFiles%\Python312;%ProgramFiles%\Python311;%ProgramFiles%\Python310"

set "FOUND_PY="

:: Check if 'python' works normally first
python --version >nul 2>&1
if %errorlevel% equ 0 (
    set "FOUND_PY=python"
    goto :start_app
)

:: Search common paths
echo Searching for Python in common folders...
for %%p in (%paths%) do (
    if exist "%%p\python.exe" (
        set "FOUND_PY=%%p\python.exe"
        echo ✅ Found Python at: %%p
        goto :start_app
    )
)

echo ❌ Could not find Python automatically.
echo.
echo Please follow the steps in FIX_PYTHON_ERROR.md to add Python to your PATH manually.
echo.
pause
exit /b 1

:start_app
echo 🚀 Using Python: %FOUND_PY%
echo.

:: Create venv using the found path
if not exist "venv" (
    echo 📦 Creating virtual environment...
    "%FOUND_PY%" -m venv venv
)

:: Activate and run
echo 🔧 Activating...
call venv\Scripts\activate.bat

echo 📥 Checking dependencies...
python -m pip install --upgrade pip >nul 2>&1
pip install -r requirements.txt

echo 🚀 Launching App...
streamlit run app.py

pause
