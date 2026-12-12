# Reproducible sample data procedure

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `scripts/generate_sample_data.py`
- `simulator/iot_simulator.py`
- `config/settings.yaml`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Seed
- Review action: Record simulator seed.
- Decision criterion: Use same seed for repeat comparison.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Reference time
- Review action: Record fixed end_ts.
- Decision criterion: Avoid comparing with live clock.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Interval
- Review action: Record 15-minute configuration.
- Decision criterion: Check cadence.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Fault injection
- Review action: Record inject_faults setting.
- Decision criterion: Distinguish intended defects.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Baseline backup
- Review action: Copy sample data before regeneration.
- Decision criterion: Preserve review evidence.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Command
- Review action: Review python scripts/generate_sample_data.py.
- Decision criterion: Execute from project root.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Raw events
- Review action: Compare headers after regeneration.
- Decision criterion: Flag schema drift.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Container data
- Review action: Compare container identifiers.
- Decision criterion: Record changed fleet composition.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Shipments
- Review action: Compare shipment IDs and destinations.
- Decision criterion: Record changed assignments.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Locations
- Review action: Compare coordinates and market flags.
- Decision criterion: Review geographic changes.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Commodity metadata
- Review action: Compare temperature and humidity settings.
- Decision criterion: Review assumption changes.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Market prices
- Review action: Compare date range and labels.
- Decision criterion: Keep simulation disclosure.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Route profiles
- Review action: Compare profile identifiers.
- Decision criterion: Review scenario coverage.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Hashing
- Review action: Calculate SHA-256 of input files.
- Decision criterion: Record exact fixture identity.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Row counts
- Review action: Count rows excluding headers.
- Decision criterion: Reconcile with run evidence.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Timestamp range
- Review action: Inspect min and max reading_ts.
- Decision criterion: Confirm fixed scenario period.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Duplicate count
- Review action: Inspect composite event keys.
- Decision criterion: Record intended injected duplicates.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Rejected rows
- Review action: Run cleaning on regenerated data.
- Decision criterion: Compare rejection reasons.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Clean rows
- Review action: Reconcile input clean rejected duplicate counts.
- Decision criterion: Investigate unexplained losses.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. KPI results
- Review action: Run analytics pipeline.
- Decision criterion: Compare with baseline only under same settings.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Price provenance
- Review action: Inspect data_origin labels.
- Decision criterion: Avoid real-market claims.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Cross-version
- Review action: Record Python and dependency versions.
- Decision criterion: Investigate reproducibility deviations.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Output storage
- Review action: Keep generated database outside Git.
- Decision criterion: Follow ignore rules.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Release evidence
- Review action: Record commands and hashes.
- Decision criterion: Do not label unexecuted checks as passed.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Seed | Not run | Pending |
| 02 Reference time | Not run | Pending |
| 03 Interval | Not run | Pending |
| 04 Fault injection | Not run | Pending |
| 05 Baseline backup | Not run | Pending |
| 06 Command | Not run | Pending |
| 07 Raw events | Not run | Pending |
| 08 Container data | Not run | Pending |
| 09 Shipments | Not run | Pending |
| 10 Locations | Not run | Pending |
| 11 Commodity metadata | Not run | Pending |
| 12 Market prices | Not run | Pending |
| 13 Route profiles | Not run | Pending |
| 14 Hashing | Not run | Pending |
| 15 Row counts | Not run | Pending |
| 16 Timestamp range | Not run | Pending |
| 17 Duplicate count | Not run | Pending |
| 18 Rejected rows | Not run | Pending |
| 19 Clean rows | Not run | Pending |
| 20 KPI results | Not run | Pending |
| 21 Price provenance | Not run | Pending |
| 22 Cross-version | Not run | Pending |
| 23 Output storage | Not run | Pending |
| 24 Release evidence | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
