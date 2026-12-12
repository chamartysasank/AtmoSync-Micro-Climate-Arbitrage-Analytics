# Test suite coverage map

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `tests/`
- `pytest.ini`
- `TEST_REPORT.md`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Cleaning
- Review action: Inspect tests/test_cleaning.py.
- Decision criterion: Cover duplicate and invalid rows.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Engine
- Review action: Inspect tests/test_engine.py.
- Decision criterion: Cover deterioration and risk calculations.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Anomaly
- Review action: Inspect tests/test_anomaly.py.
- Decision criterion: Cover thresholds and statistical detection.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Health
- Review action: Inspect tests/test_health_store.py.
- Decision criterion: Cover scores and persistence.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Forecast
- Review action: Inspect tests/test_forecast.py.
- Decision criterion: Cover scenario ordering and bounds.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Market
- Review action: Inspect tests/test_market.py.
- Decision criterion: Cover price data and margins.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Routes
- Review action: Inspect tests/test_routes.py.
- Decision criterion: Cover candidate comparison behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. TSP
- Review action: Inspect tests/test_tsp.py.
- Decision criterion: Cover optimization correctness.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Alert center
- Review action: Inspect tests/test_alert_center.py.
- Decision criterion: Cover state transitions.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Alert configuration
- Review action: Inspect tests/test_alerts_config.py.
- Decision criterion: Cover dry run and thresholds.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Quality
- Review action: Inspect tests/test_quality.py.
- Decision criterion: Cover quality issue scoring.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Reporting
- Review action: Inspect tests/test_reporting.py.
- Decision criterion: Cover exported evidence and labels.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Monitoring
- Review action: Inspect tests/test_monitoring.py.
- Decision criterion: Cover run and failure recording.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Pipeline
- Review action: Inspect tests/test_run_local.py.
- Decision criterion: Cover orchestration and failure behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Replay
- Review action: Inspect tests/test_simulator_replay.py.
- Decision criterion: Cover replay data behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Simulation
- Review action: Inspect tests/test_simulation_lab.py.
- Decision criterion: Cover controlled fault scenarios.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Streaming
- Review action: Inspect tests/test_streaming.py.
- Decision criterion: Cover message processing without broker.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Navigation
- Review action: Inspect tests/test_app_navigation.py.
- Decision criterion: Cover registered views.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. App exports
- Review action: Inspect tests/test_app_and_exports.py.
- Decision criterion: Cover app and CSV output.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. SQL parity
- Review action: Inspect tests/test_dbt_parity.py.
- Decision criterion: Cover Python SQL agreement.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Fixtures
- Review action: Inspect tests/conftest.py.
- Decision criterion: Review shared fixture assumptions.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Collection
- Review action: Run python -m pytest --collect-only -q.
- Decision criterion: Record discovered cases.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Execution
- Review action: Run python -m pytest -q in configured environment.
- Decision criterion: Record actual pass fail skip totals.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Coverage gaps
- Review action: Separate unit tests from live integration tests.
- Decision criterion: Do not infer production readiness.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Cleaning | Not run | Pending |
| 02 Engine | Not run | Pending |
| 03 Anomaly | Not run | Pending |
| 04 Health | Not run | Pending |
| 05 Forecast | Not run | Pending |
| 06 Market | Not run | Pending |
| 07 Routes | Not run | Pending |
| 08 TSP | Not run | Pending |
| 09 Alert center | Not run | Pending |
| 10 Alert configuration | Not run | Pending |
| 11 Quality | Not run | Pending |
| 12 Reporting | Not run | Pending |
| 13 Monitoring | Not run | Pending |
| 14 Pipeline | Not run | Pending |
| 15 Replay | Not run | Pending |
| 16 Simulation | Not run | Pending |
| 17 Streaming | Not run | Pending |
| 18 Navigation | Not run | Pending |
| 19 App exports | Not run | Pending |
| 20 SQL parity | Not run | Pending |
| 21 Fixtures | Not run | Pending |
| 22 Collection | Not run | Pending |
| 23 Execution | Not run | Pending |
| 24 Coverage gaps | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
