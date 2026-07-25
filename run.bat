@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Virtual environment not found. Creating .venv...
    py -m venv .venv
)
call ".venv\Scripts\python.exe" -m pip install --upgrade pip setuptools wheel
call ".venv\Scripts\python.exe" -m pip install --prefer-binary -r requirements.txt
call ".venv\Scripts\python.exe" eda.py
echo.
echo Press any key to exit...
pause >nul
