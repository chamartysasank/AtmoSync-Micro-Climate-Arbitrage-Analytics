# Performance benchmark design

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `streaming/benchmark.py`
- `analytics/pipeline.py`
- `app/context.py`
- `analytics/tsp.py`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Environment
- Review action: Record CPU memory OS and Python.
- Decision criterion: Make comparisons reproducible.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Input size
- Review action: Record sensor row count.
- Decision criterion: Separate baseline and scaled fixtures.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Baseline run
- Review action: Measure local pipeline elapsed time.
- Decision criterion: Record actual result.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Cold start
- Review action: Start fresh app process.
- Decision criterion: Measure initial load.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Warm cache
- Review action: Repeat same navigation.
- Decision criterion: Measure cache effect.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Cache invalidation
- Review action: Inspect cached get_results behavior.
- Decision criterion: Document refresh conditions.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Cleaning stage
- Review action: Time cleaning separately.
- Decision criterion: Identify preprocessing cost.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Analytics stage
- Review action: Time risk and arbitrage computation.
- Decision criterion: Identify numerical cost.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Warehouse stage
- Review action: Time local load.
- Decision criterion: Record disk and database conditions.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. SQL stage
- Review action: Time dbt build separately.
- Decision criterion: Record adapter and model count.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. CSV export
- Review action: Time Tableau export.
- Decision criterion: Record output sizes.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. PDF export
- Review action: Time report generation.
- Decision criterion: Record page count and size.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. TSP scaling
- Review action: Measure increasing stop counts within limit.
- Decision criterion: Observe exponential growth.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Streaming benchmark
- Review action: Inspect benchmark module options.
- Decision criterion: Avoid assuming live broker throughput.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Batch size
- Review action: Vary controlled message batch size.
- Decision criterion: Record throughput and memory.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Memory
- Review action: Measure process peak memory.
- Decision criterion: Record measurement method.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. CPU
- Review action: Record utilization during computation.
- Decision criterion: Identify contention.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Disk
- Review action: Record database and output growth.
- Decision criterion: Review storage requirements.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Repeated runs
- Review action: Perform at least three comparable trials.
- Decision criterion: Report median and range.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Failure
- Review action: Record errors and timeouts.
- Decision criterion: Do not discard unsuccessful trials silently.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Concurrency
- Review action: Test only isolated local environment.
- Decision criterion: Avoid production load.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Baseline comparison
- Review action: Compare same configuration and fixture.
- Decision criterion: Avoid unfair speed claims.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Acceptance targets
- Review action: Propose targets with reviewer.
- Decision criterion: Do not present as measured SLA.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Evidence
- Review action: Save raw timing log.
- Decision criterion: Mark benchmark pending until execution.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Environment | Not run | Pending |
| 02 Input size | Not run | Pending |
| 03 Baseline run | Not run | Pending |
| 04 Cold start | Not run | Pending |
| 05 Warm cache | Not run | Pending |
| 06 Cache invalidation | Not run | Pending |
| 07 Cleaning stage | Not run | Pending |
| 08 Analytics stage | Not run | Pending |
| 09 Warehouse stage | Not run | Pending |
| 10 SQL stage | Not run | Pending |
| 11 CSV export | Not run | Pending |
| 12 PDF export | Not run | Pending |
| 13 TSP scaling | Not run | Pending |
| 14 Streaming benchmark | Not run | Pending |
| 15 Batch size | Not run | Pending |
| 16 Memory | Not run | Pending |
| 17 CPU | Not run | Pending |
| 18 Disk | Not run | Pending |
| 19 Repeated runs | Not run | Pending |
| 20 Failure | Not run | Pending |
| 21 Concurrency | Not run | Pending |
| 22 Baseline comparison | Not run | Pending |
| 23 Acceptance targets | Not run | Pending |
| 24 Evidence | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
