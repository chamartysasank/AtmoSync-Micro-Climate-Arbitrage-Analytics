# Configuration change control

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `common/config.py`
- `config/settings.yaml`
- `config/features`
- `dbt_project/dbt_project.yml`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Base settings
- Review action: Inspect default YAML path.
- Decision criterion: Record configuration version.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Feature merge
- Review action: Inspect sorted feature YAML merge.
- Decision criterion: Review overlapping top-level keys.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Nested values
- Review action: Review shallow mapping merge behavior.
- Decision criterion: Avoid assuming recursive merge.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Environment override
- Review action: Inspect KAFKA_BOOTSTRAP_SERVERS override.
- Decision criterion: Record effective broker without secrets.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Simulator seed
- Review action: Record seed 42 baseline.
- Decision criterion: Preserve reproducibility.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Sample clock
- Review action: Record configured end_ts.
- Decision criterion: Do not describe fixed samples as live.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Sampling interval
- Review action: Review interval_minutes.
- Decision criterion: Recalculate expected observation coverage.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Speed
- Review action: Review avg_speed_kmph assumption.
- Decision criterion: Assess ETA sensitivity.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Road factor
- Review action: Review road_factor assumption.
- Decision criterion: Document straight-line adjustment.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Reference temperature
- Review action: Review reference_temp_c.
- Decision criterion: Preserve scientific assumption label.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Q10
- Review action: Review q10 value.
- Decision criterion: Require calibration evidence for changes.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Chill floor
- Review action: Review chill_floor_c.
- Decision criterion: Test low-temperature behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Humidity penalty
- Review action: Review rh_penalty_per_10pct.
- Decision criterion: Check units and effect.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Gap cap
- Review action: Review max_gap_hours.
- Decision criterion: Check irregular observations.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Retail reserve
- Review action: Review required_retail_shelf_hours.
- Decision criterion: Assess decision sensitivity.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Salvage fraction
- Review action: Review salvage_value_fraction.
- Decision criterion: Avoid unsupported financial claims.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Risk weights
- Review action: Check burn margin excursion consumed.
- Decision criterion: Require coherent normalized weights.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Risk thresholds
- Review action: Review high_slack_hours and medium_score.
- Decision criterion: Test boundary cases.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Transport cost
- Review action: Review tonne-km unit.
- Decision criterion: Avoid kg-to-tonne errors.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Handling cost
- Review action: Review per-kg unit.
- Decision criterion: Reconcile financial outputs.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Reroute fee
- Review action: Review fixed fee.
- Decision criterion: Test original route exclusion.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Benefit gate
- Review action: Review absolute and percentage thresholds.
- Decision criterion: Test near-boundary cases.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Dry run
- Review action: Review alerts.dry_run.
- Decision criterion: Keep enabled for local testing.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. SQL synchronization
- Review action: Compare dbt variables with settings.
- Decision criterion: Run parity tests after edits.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Base settings | Not run | Pending |
| 02 Feature merge | Not run | Pending |
| 03 Nested values | Not run | Pending |
| 04 Environment override | Not run | Pending |
| 05 Simulator seed | Not run | Pending |
| 06 Sample clock | Not run | Pending |
| 07 Sampling interval | Not run | Pending |
| 08 Speed | Not run | Pending |
| 09 Road factor | Not run | Pending |
| 10 Reference temperature | Not run | Pending |
| 11 Q10 | Not run | Pending |
| 12 Chill floor | Not run | Pending |
| 13 Humidity penalty | Not run | Pending |
| 14 Gap cap | Not run | Pending |
| 15 Retail reserve | Not run | Pending |
| 16 Salvage fraction | Not run | Pending |
| 17 Risk weights | Not run | Pending |
| 18 Risk thresholds | Not run | Pending |
| 19 Transport cost | Not run | Pending |
| 20 Handling cost | Not run | Pending |
| 21 Reroute fee | Not run | Pending |
| 22 Benefit gate | Not run | Pending |
| 23 Dry run | Not run | Pending |
| 24 SQL synchronization | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
