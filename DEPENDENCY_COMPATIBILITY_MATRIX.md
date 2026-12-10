# Dependency compatibility matrix

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `requirements.txt`
- `requirements-dashboard.txt`
- `requirements-integrations.txt`
- `START_ATMOSYNC.bat`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Python
- Review action: Record interpreter version.
- Decision criterion: Prefer known local working version.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Virtual environment
- Review action: Inspect .venv interpreter path.
- Decision criterion: Avoid global package confusion.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. pip
- Review action: Record installer version.
- Decision criterion: Use environment-specific python -m pip.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Pandas
- Review action: Check installed version against >=2.1,<3.
- Decision criterion: Run cleaning tests.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. NumPy
- Review action: Check >=1.26,<3.
- Decision criterion: Run numerical engine tests.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. PyYAML
- Review action: Check >=6,<7.
- Decision criterion: Load settings.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. python-dotenv
- Review action: Check >=1,<2.
- Decision criterion: Verify optional environment loading.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. DuckDB
- Review action: Check >=1,<2.
- Decision criterion: Run local warehouse test.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Streamlit
- Review action: Check >=1.35,<2.
- Decision criterion: Run navigation tests.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. ReportLab
- Review action: Check >=4,<5.
- Decision criterion: Generate sample PDF in temp folder.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. pytest
- Review action: Check >=8,<10.
- Decision criterion: Run focused test suite.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. dbt-core
- Review action: Check >=1.8,<2.
- Decision criterion: Run dbt --version.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. dbt-duckdb
- Review action: Check >=1.8,<2.
- Decision criterion: Verify local adapter.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. confluent-kafka
- Review action: Check optional integration requirement.
- Decision criterion: Verify import separately.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Snowflake connector
- Review action: Check optional integration requirement.
- Decision criterion: Verify import without credentials.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. dbt-snowflake
- Review action: Check optional adapter requirement.
- Decision criterion: Verify target configuration separately.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. requests
- Review action: Check optional integration requirement.
- Decision criterion: Avoid unnecessary network test.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Dependency resolution
- Review action: Run pip check.
- Decision criterion: Resolve conflicts before demo.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Lock snapshot
- Review action: Record pip freeze for successful environment.
- Decision criterion: Do not commit private index URLs.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Windows launcher
- Review action: Inspect selected interpreter.
- Decision criterion: Confirm environment activation.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Dashboard-only setup
- Review action: Inspect requirements-dashboard.txt.
- Decision criterion: Document reduced dependency path.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Full setup
- Review action: Inspect requirements.txt.
- Decision criterion: Distinguish dbt dependencies.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Offline fallback
- Review action: Inspect OFFLINE_DEMO.html.
- Decision criterion: Explain precomputed nature.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Upgrade gate
- Review action: Repeat tests after version change.
- Decision criterion: Record actual compatibility evidence.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Python | Not run | Pending |
| 02 Virtual environment | Not run | Pending |
| 03 pip | Not run | Pending |
| 04 Pandas | Not run | Pending |
| 05 NumPy | Not run | Pending |
| 06 PyYAML | Not run | Pending |
| 07 python-dotenv | Not run | Pending |
| 08 DuckDB | Not run | Pending |
| 09 Streamlit | Not run | Pending |
| 10 ReportLab | Not run | Pending |
| 11 pytest | Not run | Pending |
| 12 dbt-core | Not run | Pending |
| 13 dbt-duckdb | Not run | Pending |
| 14 confluent-kafka | Not run | Pending |
| 15 Snowflake connector | Not run | Pending |
| 16 dbt-snowflake | Not run | Pending |
| 17 requests | Not run | Pending |
| 18 Dependency resolution | Not run | Pending |
| 19 Lock snapshot | Not run | Pending |
| 20 Windows launcher | Not run | Pending |
| 21 Dashboard-only setup | Not run | Pending |
| 22 Full setup | Not run | Pending |
| 23 Offline fallback | Not run | Pending |
| 24 Upgrade gate | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
