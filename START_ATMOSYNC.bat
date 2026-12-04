@echo off
setlocal
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  py -3.11 -m venv .venv
  if errorlevel 1 goto fail
)
call .venv\Scripts\activate.bat
if errorlevel 1 goto fail
if not exist .venv\atmosync-ready (
  python -m pip install -r requirements.txt
  if errorlevel 1 goto fail
  echo installed> .venv\atmosync-ready
)
python run_local.py --report
if errorlevel 1 goto fail
python -m streamlit run app/streamlit_app.py --server.address localhost
if errorlevel 1 goto fail
exit /b 0
:fail
echo Setup or pipeline failed. Read the error above. See START_HERE.md or open OFFLINE_DEMO.html.
pause
exit /b 1
