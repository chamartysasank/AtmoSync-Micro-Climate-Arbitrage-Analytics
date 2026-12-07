# Controlled simulation experiment protocol

## Purpose
Compare fault scenarios using matched seeds and clearly labeled simulated outputs.

## Implementation references
`simulator/lab.py` · `config/features/simulation.yaml` · `tests/test_simulation_lab.py`

## Scope and evidence
This guide is based on the supplied AtmoSync Control Center (No Branding) source archive.
The scenarios below are operational instructions and acceptance expectations, not a record of newly executed tests.
The supplied sample data is simulated; model outputs are heuristic where applicable.

## Operational checks

### 1. Baseline
- Preparation: Select the normal preset.
- Action: Record route, progress, pre-loading consumption, quantity and seed.
- Expected interpretation: Baseline conditions hold the reefer setpoint with simulated noise.
- Evidence to retain: Save the parameter set.
- Review status: Not executed as part of this documentation update.

### 2. Temperature spike
- Preparation: Select temperature_spike.
- Action: Keep baseline parameters and seed; vary only the spike.
- Expected interpretation: The default injects an 8°C, 1.5-hour pulse.
- Evidence to retain: Compare peak temperature and anomaly count.
- Review status: Not executed as part of this documentation update.

### 3. Cooling drift
- Preparation: Select cooling_drift.
- Action: Keep all unrelated parameters constant.
- Expected interpretation: The default ramp adds 0.7°C per hour up to 10°C.
- Evidence to retain: Compare health and risk against baseline.
- Review status: Not executed as part of this documentation update.

### 4. Compressor failure
- Preparation: Select compressor_failure.
- Action: Use the matched seed and compare against normal.
- Expected interpretation: The default ramp is 1.2°C per hour up to 16°C, with humidity loss.
- Evidence to retain: Record quality window and risk changes.
- Review status: Not executed as part of this documentation update.

### 5. Humidity scenarios
- Preparation: Compare humidity_fluctuation and low_humidity separately.
- Action: Change only the selected preset while preserving seed and route.
- Expected interpretation: Oscillation and sustained humidity loss represent different modeled faults.
- Evidence to retain: Record humidity excursions and health.
- Review status: Not executed as part of this documentation update.

### 6. Vibration anomaly
- Preparation: Select vibration_anomaly.
- Action: Use the default vibration burst or record an explicit override.
- Expected interpretation: The preset multiplies vibration during a defined window.
- Evidence to retain: Compare vibration flags and health.
- Review status: Not executed as part of this documentation update.

### 7. Combined failure
- Preparation: Select combined_failure.
- Action: Compare with the same normal run rather than a different random baseline.
- Expected interpretation: Multiple injected effects can interact; outcomes depend on configured assumptions.
- Evidence to retain: Record all overrides and result metrics.
- Review status: Not executed as part of this documentation update.

### 8. Replay causality
- Preparation: Select an earlier replay timestamp.
- Action: Inspect status based on readings available up to that time.
- Expected interpretation: Later readings must not influence the earlier replay state.
- Evidence to retain: Compare final replay frame to full-history status.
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
