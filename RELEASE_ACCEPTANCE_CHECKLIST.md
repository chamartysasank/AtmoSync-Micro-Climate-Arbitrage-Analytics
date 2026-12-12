# Release acceptance checklist

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `README.md`
- `START_HERE.md`
- `MID_REVIEW_VALIDATION.md`
- `tests/`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Release identity
- Review action: Record archive and commit identifier.
- Decision criterion: Avoid ambiguous builds.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Archive integrity
- Review action: Test ZIP extraction.
- Decision criterion: Reject corrupted archive.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Clean directory
- Review action: Extract into separate folder.
- Decision criterion: Avoid hidden dependency on old files.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Requirements
- Review action: Review required package files.
- Decision criterion: Confirm intended installation path.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Secrets
- Review action: Inspect archive for .env.
- Decision criterion: Reject credential inclusion.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Sample files
- Review action: Check seven CSV inputs.
- Decision criterion: Confirm expected headers.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Configuration
- Review action: Load settings and features.
- Decision criterion: Check effective paths.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Startup
- Review action: Run supported Windows launcher.
- Decision criterion: Record actual result.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Local pipeline
- Review action: Run run_local.py in configured environment.
- Decision criterion: Record exit code.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. SQL build
- Review action: Run dbt if installed.
- Decision criterion: Do not hide failures.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Fallback
- Review action: Test --skip-dbt separately.
- Decision criterion: Label reduced execution mode.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Dashboard
- Review action: Open localhost application.
- Decision criterion: Confirm visible overview.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Navigation
- Review action: Visit all 13 modules.
- Decision criterion: Record failures individually.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Risk case
- Review action: Review CNT-009 sample.
- Decision criterion: Compare against current fixture.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Route lab
- Review action: Change selected cities.
- Decision criterion: Confirm recalculation.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Simulation
- Review action: Run controlled fault scenario.
- Decision criterion: Record actual result.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Alerts
- Review action: Keep dry run enabled.
- Decision criterion: Avoid sending messages.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Reports
- Review action: Generate PDF and CSV.
- Decision criterion: Check file readability.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Offline demo
- Review action: Open OFFLINE_DEMO.html.
- Decision criterion: Label as precomputed backup.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Tests
- Review action: Run pytest and retain output.
- Decision criterion: Record passed failed skipped.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Documentation
- Review action: Review setup and limits.
- Decision criterion: Correct inaccurate claims.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Cloud scope
- Review action: List external integrations not verified.
- Decision criterion: Avoid deployment claims.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Known issues
- Review action: Record severity and workaround.
- Decision criterion: Decide release blockers.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Approval
- Review action: Record reviewer decision.
- Decision criterion: Do not mark accepted without review.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Release identity | Not run | Pending |
| 02 Archive integrity | Not run | Pending |
| 03 Clean directory | Not run | Pending |
| 04 Requirements | Not run | Pending |
| 05 Secrets | Not run | Pending |
| 06 Sample files | Not run | Pending |
| 07 Configuration | Not run | Pending |
| 08 Startup | Not run | Pending |
| 09 Local pipeline | Not run | Pending |
| 10 SQL build | Not run | Pending |
| 11 Fallback | Not run | Pending |
| 12 Dashboard | Not run | Pending |
| 13 Navigation | Not run | Pending |
| 14 Risk case | Not run | Pending |
| 15 Route lab | Not run | Pending |
| 16 Simulation | Not run | Pending |
| 17 Alerts | Not run | Pending |
| 18 Reports | Not run | Pending |
| 19 Offline demo | Not run | Pending |
| 20 Tests | Not run | Pending |
| 21 Documentation | Not run | Pending |
| 22 Cloud scope | Not run | Pending |
| 23 Known issues | Not run | Pending |
| 24 Approval | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
