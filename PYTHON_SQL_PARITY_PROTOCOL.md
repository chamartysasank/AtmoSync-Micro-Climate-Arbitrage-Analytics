# Python and SQL parity protocol

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `tests/test_dbt_parity.py`
- `tests/test_engine.py`
- `dbt_project/models`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Baseline fixture
- Review action: Use same sample directory for both paths.
- Decision criterion: Record input identity.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Configuration
- Review action: Use identical settings and dbt variables.
- Decision criterion: Reject mismatched assumptions.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Cleaning
- Review action: Compare staging and pandas accepted rows.
- Decision criterion: Investigate divergent filters.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Imputation
- Review action: Keep optional interpolation disabled.
- Decision criterion: Preserve comparable inputs.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Timestamp
- Review action: Compare UTC-normalized time values.
- Decision criterion: Resolve timezone differences.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Composite key
- Review action: Compare deduplicated keys.
- Decision criterion: Investigate duplicate selection differences.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Container grain
- Review action: Compare unique container identifiers.
- Decision criterion: Require matching key sets.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Consumed life
- Review action: Compare numerical life estimates.
- Decision criterion: Use documented tolerance.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Burn rate
- Review action: Compare deterioration rate fields.
- Decision criterion: Review floor and humidity treatment.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Quality window
- Review action: Compare remaining quality time.
- Decision criterion: Review retail reserve treatment.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Slack
- Review action: Compare travel and quality time difference.
- Decision criterion: Investigate sign differences.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Risk score
- Review action: Compare risk scores by container.
- Decision criterion: Document numeric precision.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Risk category
- Review action: Compare categorical values.
- Decision criterion: Require exact agreement.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Candidate market
- Review action: Compare candidate IDs by container.
- Decision criterion: Review excluded locations.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Market price
- Review action: Compare selected latest prices.
- Decision criterion: Review date ordering.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Original value
- Review action: Compare original route net value.
- Decision criterion: Review cost units.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Alternative value
- Review action: Compare candidate net value.
- Decision criterion: Review fee treatment.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Recommendation
- Review action: Compare action labels.
- Decision criterion: Require exact agreement.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Benefit
- Review action: Compare reroute benefit values.
- Decision criterion: Review thresholds and rounding.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. KPI count
- Review action: Compare fleet counts.
- Decision criterion: Require exact agreement.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Critical count
- Review action: Compare critical subsets.
- Decision criterion: Avoid double counting.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Null handling
- Review action: Construct controlled missing-value fixture.
- Decision criterion: Record divergent semantics.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Failure triage
- Review action: Run focused parity tests.
- Decision criterion: Preserve actual error output.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Evidence
- Review action: Record versions and test result.
- Decision criterion: Do not claim parity without execution.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Baseline fixture | Not run | Pending |
| 02 Configuration | Not run | Pending |
| 03 Cleaning | Not run | Pending |
| 04 Imputation | Not run | Pending |
| 05 Timestamp | Not run | Pending |
| 06 Composite key | Not run | Pending |
| 07 Container grain | Not run | Pending |
| 08 Consumed life | Not run | Pending |
| 09 Burn rate | Not run | Pending |
| 10 Quality window | Not run | Pending |
| 11 Slack | Not run | Pending |
| 12 Risk score | Not run | Pending |
| 13 Risk category | Not run | Pending |
| 14 Candidate market | Not run | Pending |
| 15 Market price | Not run | Pending |
| 16 Original value | Not run | Pending |
| 17 Alternative value | Not run | Pending |
| 18 Recommendation | Not run | Pending |
| 19 Benefit | Not run | Pending |
| 20 KPI count | Not run | Pending |
| 21 Critical count | Not run | Pending |
| 22 Null handling | Not run | Pending |
| 23 Failure triage | Not run | Pending |
| 24 Evidence | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
