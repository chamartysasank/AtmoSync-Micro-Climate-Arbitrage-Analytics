# Sensor event data contract

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `ingestion/cleaning.py`
- `streaming/validation.py`
- `data/sample/raw_sensor_events.csv`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. event_id
- Review action: Check required column and nonempty string at streaming boundary.
- Decision criterion: Reject or quarantine missing identifiers.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. container_id
- Review action: Join against containers.csv.
- Decision criterion: Investigate unknown container references.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. sensor_id
- Review action: Compare with assigned sensor in containers.csv.
- Decision criterion: Flag inconsistent sensor assignment.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. shipment_id
- Review action: Join against shipments.csv.
- Decision criterion: Investigate unmatched shipment.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. reading_ts
- Review action: Parse UTC and inspect invalid timestamps.
- Decision criterion: Reject unparseable values.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. temperature_c
- Review action: Coerce numeric and inspect -999 and -9999.
- Decision criterion: Reject sentinel and missing values.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. humidity_pct
- Review action: Check numeric values and sentinel conversion.
- Decision criterion: Reject invalid humidity.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. vibration_g
- Review action: Check configured plausibility limits.
- Decision criterion: Distinguish missing from invalid.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. latitude
- Review action: Inspect numeric coercion and geographic range.
- Decision criterion: Flag invalid coordinates for review.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. longitude
- Review action: Inspect numeric coercion and geographic range.
- Decision criterion: Flag invalid coordinates for review.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. source
- Review action: Inspect provenance label.
- Decision criterion: Never present simulated rows as measured.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Composite event key
- Review action: Group container_id sensor_id reading_ts.
- Decision criterion: Investigate repeated observations.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Timestamp precision
- Review action: Compare CSV and SQL timestamp representations.
- Decision criterion: Avoid accidental key collisions.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Schema evolution
- Review action: Add optional field to a copied fixture.
- Decision criterion: Confirm consumers tolerate it.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Required field deletion
- Review action: Remove temperature_c in a copied fixture.
- Decision criterion: Confirm explicit missing-column error.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Numeric strings
- Review action: Compare CSV coercion with streaming type validation.
- Decision criterion: Document boundary differences.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Null numeric fields
- Review action: Pass a null temperature through streaming and cleaning.
- Decision criterion: Verify downstream rejection.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Empty identifiers
- Review action: Compare empty strings and nulls.
- Decision criterion: Document any boundary inconsistency.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Out-of-order rows
- Review action: Shuffle sample rows before cleaning.
- Decision criterion: Confirm chronological output.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Duplicate precedence
- Review action: Construct conflicting duplicate values.
- Decision criterion: Record which observation survives.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Reject reasons
- Review action: Inspect rows with multiple defects.
- Decision criterion: Retain all applicable reasons.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Optional interpolation
- Review action: Compare default and opt-in behavior.
- Decision criterion: Avoid mixing imputed and observed evidence.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Unit conventions
- Review action: Confirm Celsius percent and g in headers.
- Decision criterion: Convert upstream if units differ.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Contract release
- Review action: Record approved schema and fixture version.
- Decision criterion: Review before changing producers.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 event_id | Not run | Pending |
| 02 container_id | Not run | Pending |
| 03 sensor_id | Not run | Pending |
| 04 shipment_id | Not run | Pending |
| 05 reading_ts | Not run | Pending |
| 06 temperature_c | Not run | Pending |
| 07 humidity_pct | Not run | Pending |
| 08 vibration_g | Not run | Pending |
| 09 latitude | Not run | Pending |
| 10 longitude | Not run | Pending |
| 11 source | Not run | Pending |
| 12 Composite event key | Not run | Pending |
| 13 Timestamp precision | Not run | Pending |
| 14 Schema evolution | Not run | Pending |
| 15 Required field deletion | Not run | Pending |
| 16 Numeric strings | Not run | Pending |
| 17 Null numeric fields | Not run | Pending |
| 18 Empty identifiers | Not run | Pending |
| 19 Out-of-order rows | Not run | Pending |
| 20 Duplicate precedence | Not run | Pending |
| 21 Reject reasons | Not run | Pending |
| 22 Optional interpolation | Not run | Pending |
| 23 Unit conventions | Not run | Pending |
| 24 Contract release | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
