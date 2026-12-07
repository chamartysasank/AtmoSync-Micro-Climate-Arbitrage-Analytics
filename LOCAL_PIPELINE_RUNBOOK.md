# Local pipeline execution and recovery

## Purpose
Operate and recover the Windows local analytics pipeline without confusing a fallback run with a full integration run.

## Implementation references
`run_local.py` · `START_HERE.md` · `START_ATMOSYNC.bat`

## Scope and evidence
This guide is based on the supplied AtmoSync Control Center (No Branding) source archive.
The scenarios below are operational instructions and acceptance expectations, not a record of newly executed tests.
The supplied sample data is simulated; model outputs are heuristic where applicable.

## Operational checks

### 1. Environment readiness
- Preparation: Open PowerShell at the AtmoSync project root.
- Action: Run `py -3.11 --version` and confirm the `.venv` interpreter exists.
- Expected interpretation: The expected interpreter is Python 3.11; dependency availability must be checked locally.
- Evidence to retain: Record interpreter version and any missing package.
- Review status: Not executed as part of this documentation update.

### 2. Dependency setup
- Preparation: Use the existing virtual environment when available.
- Action: Run `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` if packages are missing.
- Expected interpretation: Installation requires access to the package index; version ranges are not a lockfile.
- Evidence to retain: Record installation errors rather than assuming success.
- Review status: Not executed as part of this documentation update.

### 3. Full local run
- Preparation: Put the virtual environment Scripts directory on PATH.
- Action: Run `.\.venv\Scripts\python.exe run_local.py --report`.
- Expected interpretation: The pipeline should process data, load DuckDB, build dbt, export BI data and persist operational outputs.
- Evidence to retain: Capture terminal exit status and step history.
- Review status: Not executed as part of this documentation update.

### 4. dbt failure
- Preparation: Inspect the first dbt error before attempting a workaround.
- Action: Check executable availability and the database path.
- Expected interpretation: A failed dbt build stops the pipeline before Tableau exports and alerts.
- Evidence to retain: Record the failure and the corrective action.
- Review status: Not executed as part of this documentation update.

### 5. Fallback execution
- Preparation: Use the fallback only if the dbt step cannot be repaired.
- Action: Run `python run_local.py --skip-dbt --report` with the project interpreter.
- Expected interpretation: Python analytics and other local steps can run; dbt is explicitly skipped.
- Evidence to retain: Label the run as a fallback.
- Review status: Not executed as part of this documentation update.

### 6. Dashboard launch
- Preparation: Keep the working virtual environment.
- Action: Run `python -m streamlit run app/streamlit_app.py`.
- Expected interpretation: The local browser interface should open on port 8501 unless another port is selected.
- Evidence to retain: Capture the startup URL and any page errors.
- Review status: Not executed as part of this documentation update.

### 7. Offline contingency
- Preparation: Locate `OFFLINE_DEMO.html`.
- Action: Open it in a browser when package installation is unavailable.
- Expected interpretation: The file displays precomputed results, not a live analytics pipeline.
- Evidence to retain: Label any presentation of this file as offline.
- Review status: Not executed as part of this documentation update.

### 8. Clean shutdown
- Preparation: Stop Streamlit with Ctrl+C before maintenance.
- Action: Check that no other process is writing the local warehouse before restarting.
- Expected interpretation: Avoid simultaneous database writers during maintenance.
- Evidence to retain: Record restart outcome and unresolved errors.
- Review status: Not executed as part of this documentation update.

## Review record

| Field | Value to enter during verification |
| --- | --- |
| Date / reviewer | Pending |
| Project branch / revision | Pending |
| Configuration changes | Pending |
| Observed exceptions | Pending |
| Follow-up decision | Pending |

## Completion criteria
Mark a check complete only after observing the actual result.
Document blocked or skipped checks explicitly.
Keep sample assumptions and external integration limitations visible.
Do not publish credentials or generated private data.
