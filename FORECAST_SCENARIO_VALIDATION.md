# Forecast scenario interpretation and validation plan

## Purpose
Understand forecast assumptions and prepare a reproducible validation protocol.

## Implementation references
`analytics/forecast.py` · `config/features/forecast.yaml` · `tests/test_forecast.py`

## Scope and evidence
This guide is based on the supplied AtmoSync Control Center (No Branding) source archive.
The scenarios below are operational instructions and acceptance expectations, not a record of newly executed tests.
The supplied sample data is simulated; model outputs are heuristic where applicable.

## Operational checks

### 1. Current level
- Preparation: Select a container with valid sensor history.
- Action: Inspect the mean of the last four readings used for the current level.
- Expected interpretation: The forecast uses smoothing rather than a single latest value.
- Evidence to retain: Record current level and timestamp.
- Review status: Not executed as part of this documentation update.

### 2. Trend fit
- Preparation: Inspect the trailing six-hour history.
- Action: Check whether at least six trend points are available.
- Expected interpretation: A sparse history falls back to zero slope.
- Evidence to retain: Record available observations.
- Review status: Not executed as part of this documentation update.

### 3. Hold scenario
- Preparation: Select the hold scenario.
- Action: Compare projections at 6, 12, 24 and 48 hours.
- Expected interpretation: Conditions are held at the estimated current level; shelf-life consumption still progresses.
- Evidence to retain: Record each horizon.
- Review status: Not executed as part of this documentation update.

### 4. Trend scenario
- Preparation: Select the trend scenario.
- Action: Inspect extrapolation with a damping factor of 0.5.
- Expected interpretation: Only half of the fitted slope is assumed to continue.
- Evidence to retain: Record projected temperature and humidity.
- Review status: Not executed as part of this documentation update.

### 5. Pessimistic scenario
- Preparation: Select the pessimistic scenario.
- Action: Inspect the one-standard-deviation adverse adjustment.
- Expected interpretation: The result is a what-if scenario, not a confidence interval.
- Evidence to retain: Record scenario labels.
- Review status: Not executed as part of this documentation update.

### 6. Bounds
- Preparation: Review projected sensor values.
- Action: Check clipping to 0–35°C and 30–100% humidity.
- Expected interpretation: The bounds constrain extrapolation and are not validated safety limits.
- Evidence to retain: Record any clipping.
- Review status: Not executed as part of this documentation update.

### 7. Quality crossing
- Preparation: Inspect remaining life against the 72-hour retail requirement.
- Action: Review the estimated threshold crossing and slack at each horizon.
- Expected interpretation: The estimate inherits the Q10 heuristic and retail-life assumption.
- Evidence to retain: Record crossing time or missing value.
- Review status: Not executed as part of this documentation update.

### 8. Future validation
- Preparation: Obtain appropriately licensed measured spoilage outcomes before calibration.
- Action: Split future observations by shipment and compare predicted versus measured outcomes.
- Expected interpretation: No accuracy or calibration metric is available without ground truth.
- Evidence to retain: Document this as proposed work, not a completed experiment.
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
