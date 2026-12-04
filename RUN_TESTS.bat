@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (echo Run START_ATMOSYNC.bat first & pause & exit /b 1)
call .venv\Scripts\activate.bat
python -m pytest -q
set result=%errorlevel%
pause
exit /b %result%
