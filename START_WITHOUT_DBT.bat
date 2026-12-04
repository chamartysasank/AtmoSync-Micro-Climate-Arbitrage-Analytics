@echo off
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (echo Run START_ATMOSYNC.bat first & pause & exit /b 1)
call .venv\Scripts\activate.bat
python -m pip install -r requirements-dashboard.txt
if errorlevel 1 goto fail
python run_local.py --skip-dbt --report
if errorlevel 1 goto fail
python -m streamlit run app/streamlit_app.py --server.address localhost
exit /b %errorlevel%
:fail
echo Dashboard setup failed. Open OFFLINE_DEMO.html for a precomputed sample demonstration.
pause
exit /b 1
