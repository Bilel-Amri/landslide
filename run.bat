@echo off
setlocal enabledelayedexpansion

echo.
echo ========================================
echo 🌍 Landslide Risk Prediction App (Windows)
echo ========================================
echo.

:: 1. Check for Python
echo 🔍 Checking for Python...

:: Try 'python'
python --version >nul 2>&1
if %errorlevel% equ 0 (
    set PY_CMD=python
    goto :found_python
)

:: Try 'py' (Python Launcher)
py --version >nul 2>&1
if %errorlevel% equ 0 (
    set PY_CMD=py
    goto :found_python
)

:: Try 'python3'
python3 --version >nul 2>&1
if %errorlevel% equ 0 (
    set PY_CMD=python3
    goto :found_python
)

echo ❌ ERROR: Python not found!
echo.
echo Please follow these steps:
echo 1. Install Python from https://www.python.org/downloads/
echo 2. IMPORTANT: During installation, check the box "Add Python to PATH"
echo 3. Restart your Command Prompt and try again.
echo.
pause
exit /b 1

:found_python
echo ✅ Found Python using command: %PY_CMD%
%PY_CMD% --version
echo.

:: 2. Create Virtual Environment
if not exist "venv" (
    echo 📦 Creating virtual environment...
    %PY_CMD% -m venv venv
    if %errorlevel% neq 0 (
        echo ❌ Failed to create virtual environment.
        pause
        exit /b 1
    )
    echo ✅ Virtual environment created.
) else (
    echo ✅ Virtual environment already exists.
)

:: 3. Activate Virtual Environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat
if %errorlevel% neq 0 (
    echo ❌ Failed to activate virtual environment.
    pause
    exit /b 1
)

:: 4. Install Dependencies
echo 📥 Installing/Updating dependencies (this may take a minute)...
python -m pip install --upgrade pip >nul 2>&1
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo ❌ Failed to install dependencies.
    pause
    exit /b 1
)
echo ✅ Dependencies ready.
echo.

:: 5. Earth Engine Check
echo 🔐 Checking Earth Engine Authentication...
if not exist "%USERPROFILE%\.config\earthengine" (
    echo Earth Engine authentication is required.
    echo Opening browser for authentication...
    earthengine authenticate
) else (
    echo ✅ Earth Engine already authenticated.
)

:: 6. Run App
echo.
echo 🚀 Launching Streamlit...
echo (The app will open in your browser shortly)
echo.
streamlit run app.py

pause
