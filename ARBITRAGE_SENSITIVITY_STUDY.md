# Arbitrage sensitivity study design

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

### 01. Baseline
- Review action: Record CNT-009 recommendation under supplied inputs.
- Decision criterion: Use as comparison not real profit.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Quantity
- Review action: Vary quantity_kg in copied fixture.
- Decision criterion: Review effect on revenue and cost.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Original price
- Review action: Change original market modal price.
- Decision criterion: Check net-value response.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Alternative price
- Review action: Change candidate price.
- Decision criterion: Identify decision sensitivity.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Transport cost
- Review action: Vary USD per tonne-km.
- Decision criterion: Review distance penalty.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Handling cost
- Review action: Vary USD per kg.
- Decision criterion: Check arithmetic scaling.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Fixed fee
- Review action: Vary reroute_fixed_fee_usd.
- Decision criterion: Check candidate benefit reduction.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Speed
- Review action: Vary configured average speed.
- Decision criterion: Assess estimated arrival quality.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Road factor
- Review action: Vary distance multiplier assumption.
- Decision criterion: Assess transport and time effect.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Retail reserve
- Review action: Vary required shelf hours.
- Decision criterion: Review quality-adjusted value.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Salvage floor
- Review action: Vary salvage fraction.
- Decision criterion: Review low-quality value assumption.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Deterioration
- Review action: Vary Q10 in scenario copy.
- Decision criterion: Assess model sensitivity.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Humidity penalty
- Review action: Vary configured penalty.
- Decision criterion: Check expected value changes.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Absolute benefit
- Review action: Test near 500 USD threshold.
- Decision criterion: Verify decision gate.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Relative benefit
- Review action: Test near 3 percent threshold.
- Decision criterion: Verify decision gate.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Degradation gate
- Review action: Use original route without degradation.
- Decision criterion: Check recommendation restriction.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Negative original value
- Review action: Construct controlled loss scenario.
- Decision criterion: Review relative threshold semantics.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Equal options
- Review action: Construct tied candidate values.
- Decision criterion: Record tie handling.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Missing price
- Review action: Remove candidate market price in fixture.
- Decision criterion: Review exclusion behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Zero quantity
- Review action: Use invalid test quantity.
- Decision criterion: Document validation behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Extreme distance
- Review action: Use distant candidate.
- Decision criterion: Review finite values and feasibility.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Ranking
- Review action: Compare all candidate net values.
- Decision criterion: Verify recommendation aligns with eligibility.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Interpretation
- Review action: Label every changed assumption.
- Decision criterion: Avoid presenting sensitivity as forecast accuracy.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Evidence
- Review action: Save inputs and outputs for each trial.
- Decision criterion: Mark study unexecuted until run.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Baseline | Not run | Pending |
| 02 Quantity | Not run | Pending |
| 03 Original price | Not run | Pending |
| 04 Alternative price | Not run | Pending |
| 05 Transport cost | Not run | Pending |
| 06 Handling cost | Not run | Pending |
| 07 Fixed fee | Not run | Pending |
| 08 Speed | Not run | Pending |
| 09 Road factor | Not run | Pending |
| 10 Retail reserve | Not run | Pending |
| 11 Salvage floor | Not run | Pending |
| 12 Deterioration | Not run | Pending |
| 13 Humidity penalty | Not run | Pending |
| 14 Absolute benefit | Not run | Pending |
| 15 Relative benefit | Not run | Pending |
| 16 Degradation gate | Not run | Pending |
| 17 Negative original value | Not run | Pending |
| 18 Equal options | Not run | Pending |
| 19 Missing price | Not run | Pending |
| 20 Zero quantity | Not run | Pending |
| 21 Extreme distance | Not run | Pending |
| 22 Ranking | Not run | Pending |
| 23 Interpretation | Not run | Pending |
| 24 Evidence | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
