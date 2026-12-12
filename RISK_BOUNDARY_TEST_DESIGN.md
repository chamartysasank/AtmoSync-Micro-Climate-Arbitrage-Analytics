# Risk boundary test design

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `analytics/engine.py`
- `config/settings.yaml`
- `tests/test_engine.py`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Reference temperature
- Review action: Construct 7 C reference case.
- Decision criterion: Expect reference deterioration behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Q10 step
- Review action: Compare 7 C and 17 C at same humidity.
- Decision criterion: Expect configured multiplier relationship.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Chill floor
- Review action: Compare values below configured floor.
- Decision criterion: Check no extra shelf-life credit.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Humidity lower bound
- Review action: Compare 85 percent and below.
- Decision criterion: Check penalty behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Humidity upper bound
- Review action: Check 95 percent and above.
- Decision criterion: Separate excursion from rate penalty.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Gap cap
- Review action: Construct readings more than one hour apart.
- Decision criterion: Check capped credited duration.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Recent window
- Review action: Vary observations around 60 minutes.
- Decision criterion: Review current burn calculation.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Retail reserve
- Review action: Vary remaining life around 72 hours.
- Decision criterion: Review quality-window interpretation.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Zero slack
- Review action: Construct quality window equal to ETA.
- Decision criterion: Expect critical boundary.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Negative slack
- Review action: Make ETA greater than quality window.
- Decision criterion: Expect critical condition.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Positive small slack
- Review action: Use a value just above zero.
- Decision criterion: Review high category.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. High slack threshold
- Review action: Test just below and at 24 hours.
- Decision criterion: Review category boundary.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Medium score
- Review action: Test just below and at 30.
- Decision criterion: Review score boundary.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Burn weight
- Review action: Vary deterioration while holding other factors.
- Decision criterion: Inspect weighted contribution.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Margin weight
- Review action: Vary travel time alone.
- Decision criterion: Inspect weighted contribution.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Excursion weight
- Review action: Vary threshold violations.
- Decision criterion: Inspect weighted contribution.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Consumed weight
- Review action: Vary prior shelf life consumption.
- Decision criterion: Inspect weighted contribution.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Score bounds
- Review action: Construct extreme valid inputs.
- Decision criterion: Check score remains bounded.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Missing input
- Review action: Use controlled missing sensor value.
- Decision criterion: Check rejection or explicit unavailable output.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Zero travel
- Review action: Use colocated test destination.
- Decision criterion: Review arithmetic and risk.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Extreme heat
- Review action: Use high plausible temperature.
- Decision criterion: Check finite numerical output.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Rounding
- Review action: Compare raw and displayed scores.
- Decision criterion: Avoid classifying by rounded label.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Regression
- Review action: Compare unchanged sample baseline.
- Decision criterion: Record any deliberate change.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Validation
- Review action: Run focused engine tests.
- Decision criterion: Keep design separate from executed results.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Reference temperature | Not run | Pending |
| 02 Q10 step | Not run | Pending |
| 03 Chill floor | Not run | Pending |
| 04 Humidity lower bound | Not run | Pending |
| 05 Humidity upper bound | Not run | Pending |
| 06 Gap cap | Not run | Pending |
| 07 Recent window | Not run | Pending |
| 08 Retail reserve | Not run | Pending |
| 09 Zero slack | Not run | Pending |
| 10 Negative slack | Not run | Pending |
| 11 Positive small slack | Not run | Pending |
| 12 High slack threshold | Not run | Pending |
| 13 Medium score | Not run | Pending |
| 14 Burn weight | Not run | Pending |
| 15 Margin weight | Not run | Pending |
| 16 Excursion weight | Not run | Pending |
| 17 Consumed weight | Not run | Pending |
| 18 Score bounds | Not run | Pending |
| 19 Missing input | Not run | Pending |
| 20 Zero travel | Not run | Pending |
| 21 Extreme heat | Not run | Pending |
| 22 Rounding | Not run | Pending |
| 23 Regression | Not run | Pending |
| 24 Validation | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
