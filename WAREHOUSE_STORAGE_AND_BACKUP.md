# Local warehouse storage and backup

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `ingestion/local_warehouse.py`
- `common/store.py`
- `config/settings.yaml`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Database path
- Review action: Inspect paths.duckdb_file.
- Decision criterion: Confirm intended local file.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Processed folder
- Review action: Inspect paths.processed_dir.
- Decision criterion: Check available disk space.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Warehouse loader
- Review action: Inspect load_local_warehouse.
- Decision criterion: Identify tables before backup.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Application state
- Review action: Inspect Store initialization.
- Decision criterion: Identify separate state location if configured.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Schema
- Review action: Inspect table creation statements.
- Decision criterion: Record schema version.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Primary keys
- Review action: Inspect uniqueness constraints.
- Decision criterion: Review duplicate handling.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. History
- Review action: Inspect health history persistence.
- Decision criterion: Preserve historical rows when needed.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Alerts
- Review action: Inspect alert state tables.
- Decision criterion: Preserve acknowledgement history.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Monitoring
- Review action: Inspect run and step records.
- Decision criterion: Preserve debugging evidence.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Concurrent access
- Review action: Close active writers before file copy.
- Decision criterion: Avoid inconsistent backup.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Backup location
- Review action: Choose separate protected folder.
- Decision criterion: Avoid public repository.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Backup name
- Review action: Include date and source version.
- Decision criterion: Make recovery traceable.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Checksum
- Review action: Hash copied files.
- Decision criterion: Verify integrity.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Restore sandbox
- Review action: Restore to separate directory.
- Decision criterion: Never overwrite only working copy.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Table inventory
- Review action: List restored relations.
- Decision criterion: Compare with backup inventory.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Row counts
- Review action: Compare key table counts.
- Decision criterion: Investigate mismatches.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Read query
- Review action: Run representative SELECT.
- Decision criterion: Confirm restored file readable.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Application startup
- Review action: Use restored copy in isolated configuration.
- Decision criterion: Confirm expected dashboard access.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. dbt outputs
- Review action: Distinguish generated models from raw inputs.
- Decision criterion: Decide whether rebuild is sufficient.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Reports
- Review action: Archive published report separately.
- Decision criterion: Preserve report provenance.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Retention
- Review action: Define backup age and deletion policy.
- Decision criterion: Obtain approval.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Secrets
- Review action: Exclude .env from shared backups.
- Decision criterion: Store secrets separately.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Recovery timing
- Review action: Record actual recovery duration.
- Decision criterion: Do not promise unmeasured RTO.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Acceptance
- Review action: Record restore evidence.
- Decision criterion: Mark pending until tested.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Database path | Not run | Pending |
| 02 Processed folder | Not run | Pending |
| 03 Warehouse loader | Not run | Pending |
| 04 Application state | Not run | Pending |
| 05 Schema | Not run | Pending |
| 06 Primary keys | Not run | Pending |
| 07 History | Not run | Pending |
| 08 Alerts | Not run | Pending |
| 09 Monitoring | Not run | Pending |
| 10 Concurrent access | Not run | Pending |
| 11 Backup location | Not run | Pending |
| 12 Backup name | Not run | Pending |
| 13 Checksum | Not run | Pending |
| 14 Restore sandbox | Not run | Pending |
| 15 Table inventory | Not run | Pending |
| 16 Row counts | Not run | Pending |
| 17 Read query | Not run | Pending |
| 18 Application startup | Not run | Pending |
| 19 dbt outputs | Not run | Pending |
| 20 Reports | Not run | Pending |
| 21 Retention | Not run | Pending |
| 22 Secrets | Not run | Pending |
| 23 Recovery timing | Not run | Pending |
| 24 Acceptance | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
