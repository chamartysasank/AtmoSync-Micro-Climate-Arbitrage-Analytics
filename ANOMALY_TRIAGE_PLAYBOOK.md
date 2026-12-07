# Sensor anomaly triage playbook

## Purpose
Interpret anomaly flags and distinguish suspect data from environmental excursions.

## Implementation references
`analytics/anomaly.py` · `config/features/anomaly.yaml` · `tests/test_anomaly.py`

## Scope and evidence
This guide is based on the supplied AtmoSync Control Center (No Branding) source archive.
The scenarios below are operational instructions and acceptance expectations, not a record of newly executed tests.
The supplied sample data is simulated; model outputs are heuristic where applicable.

## Operational checks

### 1. Missing readings
- Preparation: Inspect a flagged raw reading.
- Action: Check whether temperature, humidity or vibration is null.
- Expected interpretation: The detector records a missing-value anomaly before cleaning.
- Evidence to retain: Capture event ID and metric.
- Review status: Not executed as part of this documentation update.

### 2. Invalid sensor codes
- Preparation: Inspect the raw numeric value.
- Action: Look for sentinel values -999 or -9999 or physically implausible values.
- Expected interpretation: Invalid readings receive an explanatory reason rather than a valid environmental interpretation.
- Evidence to retain: Capture the reason and original value.
- Review status: Not executed as part of this documentation update.

### 3. Temperature limits
- Preparation: Compare a valid temperature against configured bounds.
- Action: Use the inherited 5–13°C warning range and 3°C critical margin.
- Expected interpretation: Severity depends on the excursion beyond the warning bound.
- Evidence to retain: Record the active configuration.
- Review status: Not executed as part of this documentation update.

### 4. Humidity limits
- Preparation: Check the measured relative humidity.
- Action: Compare against the configured 85–95% warning range and 10-point critical margin.
- Expected interpretation: A threshold flag does not establish actual food spoilage.
- Evidence to retain: Record humidity and severity.
- Review status: Not executed as part of this documentation update.

### 5. Statistical deviation
- Preparation: Inspect the rolling z-score field.
- Action: Compare with the warning and critical settings of 3.5 and 5.0.
- Expected interpretation: The previous 12 readings form the baseline, subject to at least six observations and standard-deviation floors.
- Evidence to retain: Record baseline availability.
- Review status: Not executed as part of this documentation update.

### 6. Rapid change
- Preparation: Compare adjacent readings and elapsed time.
- Action: Inspect rate-per-hour flags rather than only absolute values.
- Expected interpretation: A rapid temperature or humidity change may be flagged even within a broad operating range.
- Evidence to retain: Record time interval and rate.
- Review status: Not executed as part of this documentation update.

### 7. Reporting gap
- Preparation: Sort readings by container and timestamp.
- Action: Check the configured 45-minute warning and 120-minute critical gap thresholds.
- Expected interpretation: A reporting gap indicates missing telemetry, not proven equipment failure.
- Evidence to retain: Record both timestamps.
- Review status: Not executed as part of this documentation update.

### 8. Stuck sensor
- Preparation: Inspect repeated identical values.
- Action: Review the configured eight-reading stuck window.
- Expected interpretation: Repeated values may indicate a stuck sensor; corroboration is required.
- Evidence to retain: Record the run of values and avoid double-counting unique events.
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
