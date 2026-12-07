# Shipment health interpretation and checks

## Purpose
Use health scores as condition indicators rather than validated spoilage probabilities.

## Implementation references
`analytics/health.py` · `config/features/health.yaml` · `tests/test_health_store.py`

## Scope and evidence
This guide is based on the supplied AtmoSync Control Center (No Branding) source archive.
The scenarios below are operational instructions and acceptance expectations, not a record of newly executed tests.
The supplied sample data is simulated; model outputs are heuristic where applicable.

## Operational checks

### 1. Window eligibility
- Preparation: Select a container with cleaned readings.
- Action: Check the trailing six-hour window and minimum four readings.
- Expected interpretation: Insufficient readings should not be treated as a healthy score.
- Evidence to retain: Record available readings.
- Review status: Not executed as part of this documentation update.

### 2. Temperature component
- Preparation: Compare temperatures against configured operating bounds.
- Action: Inspect deviation and the 8°C full-penalty scale.
- Expected interpretation: Temperature contributes 50% of the combined health score.
- Evidence to retain: Record component score.
- Review status: Not executed as part of this documentation update.

### 3. Humidity component
- Preparation: Inspect humidity outside the configured range.
- Action: Review the 25-percentage-point full-penalty scale.
- Expected interpretation: Humidity contributes 30% of the combined score.
- Evidence to retain: Record component score.
- Review status: Not executed as part of this documentation update.

### 4. Vibration component
- Preparation: Inspect vibration readings.
- Action: Review the 0.6 g penalty-free threshold and 1.5 g full-penalty scale.
- Expected interpretation: Vibration contributes 20% of health.
- Evidence to retain: Record component score.
- Review status: Not executed as part of this documentation update.

### 5. Failure cap
- Preparation: Inspect a shipment with a severely degraded component.
- Action: Check whether any sub-score is at or below 15.
- Expected interpretation: The default cap of 39 prevents a severe component failure being hidden by other scores.
- Evidence to retain: Record whether the cap applied.
- Review status: Not executed as part of this documentation update.

### 6. Class boundaries
- Preparation: Compare a score against 80, 60 and 40.
- Action: Interpret Healthy, Warning, At Risk and Critical according to configured boundaries.
- Expected interpretation: A health class is distinct from the core shipment risk category.
- Evidence to retain: Record both indicators separately.
- Review status: Not executed as part of this documentation update.

### 7. Historical view
- Preparation: Review hourly health history.
- Action: Compare the last reading per hour with the latest current score.
- Expected interpretation: History is an operational summary and not every raw sensor reading.
- Evidence to retain: Record timestamps and selected container.
- Review status: Not executed as part of this documentation update.

### 8. Persistence checks
- Preparation: Run the health-history step in a local pipeline.
- Action: Review the stored history and inspect any database errors.
- Expected interpretation: History should be available after a successful persistence step.
- Evidence to retain: Record run ID; do not infer database success from dashboard navigation alone.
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
