@echo off
cd /d "%~dp0"
if not exist venv python -m venv venv
if errorlevel 1 goto fail
venv\Scripts\python -m pip install -q -r requirements.txt
if errorlevel 1 goto fail
if not exist .env copy .env.example .env
venv\Scripts\python run.py
pause
exit /b
:fail
echo Setup failed. Use Python 3.10-3.12 and check your internet connection.
pause
