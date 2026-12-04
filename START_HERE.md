# AtmoSync | Mid-review edition

## 1. Windows setup (Python 3.11 recommended)
Extract the entire ZIP to a short path such as D:\AtmoSyncReview. Open the AtmoSync folder. Double-click START_ATMOSYNC.bat. The launcher creates a virtual environment, installs dependencies, executes the full local pipeline and starts Streamlit at http://localhost:8501. Internet is needed for the first dependency installation, but no cloud account is required. Keep the terminal open. If Windows asks for a firewall permission, local-only access is sufficient.

If Python is not found, check `py -3.11 --version` in PowerShell. If that fails, install Python 3.11 from python.org (include the launcher), then retry. Do not use the system Python 3.14 for this setup.

Manual PowerShell alternative, from the extracted AtmoSync folder:
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run_local.py --report
.\.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py --server.address localhost
```
For the manual pipeline command, ensure dbt is on PATH first: `$env:Path = "$PWD\.venv\Scripts;$env:Path"`.

## 2. Fallbacks
If dbt installation or build fails, use START_WITHOUT_DBT.bat. This still needs the dashboard dependencies and runs the local Python analytics, DuckDB, reports and Streamlit; dbt is deliberately skipped. If the package installation fails altogether, open OFFLINE_DEMO.html in any modern browser. It contains freshly calculated sample results, filterable tables and precomputed scenario comparisons. It is NOT a live pipeline, database or alert-management interface. No installation required.

## 3. Demo order
Open Overview, Shipment Monitoring (CNT-009), Anomaly Detection, Shipment Health, Risk Forecasting, Route Intelligence, Alert Centre, Simulation Lab, Reports, and System Monitoring. The existing docs/DEMO_GUIDE.md has the longer walkthrough. Generate and show the report from the app or reports/exports. For testing, stop the app first (Ctrl+C), then run RUN_TESTS.bat.

## 4. What is demonstrated
Sample Hass avocado cold-chain sensor data; cleaning, heuristic risk and health scoring, route and market comparisons, alerts, quality, simulation, reporting and monitoring. DuckDB is the local warehouse; dbt is used in full local mode. Live Kafka, Snowflake, Slack/email and Tableau workbook are NOT verified or bundled as live services. Tableau CSV exports and a build guide are included; the original brief requests Superset, so confirm any BI substitution with the mentor. Do not claim simulated data is real or heuristic risk is validated ML.

## 5. Packaging decisions and verification
Phase 2 contains all Phase 1 files and supersedes it. The batch_upload folder was omitted from this runtime edition to avoid duplicate code; use the original Phase 2 archive if you need historical upload snapshots. Added Windows scripts, dependency ranges and an offline demonstration generator. The original historical test report is retained separately from the current verification report. No Git history or credentials included. See MID_REVIEW_VALIDATION.md for exactly what was tested in this environment.
