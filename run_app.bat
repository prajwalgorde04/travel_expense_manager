@echo off
cd /d "%~dp0"
echo Starting Travel Expense Manager (Django) and opening Google Chrome...

if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" (
    "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" launch_in_chrome.py
) else if exist "%LOCALAPPDATA%\Programs\Python\Python313\python.exe" (
    "%LOCALAPPDATA%\Programs\Python\Python313\python.exe" launch_in_chrome.py
) else (
    python launch_in_chrome.py
)
pause
