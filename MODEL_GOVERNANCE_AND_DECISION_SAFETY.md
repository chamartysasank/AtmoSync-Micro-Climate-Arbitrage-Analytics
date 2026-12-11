# Model governance and decision safety

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `docs/methodology/assumptions.md`
- `docs/limitations/limitations.md`
- `analytics/engine.py`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Model purpose
- Review action: Define decision-support scope.
- Decision criterion: Do not claim autonomous dispatch.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Data provenance
- Review action: Record simulated input status.
- Decision criterion: Avoid real-world outcome claims.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Commodity scope
- Review action: Review Hass avocado assumptions.
- Decision criterion: Do not generalize unvalidated parameters.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Temperature model
- Review action: Review Q10 assumption.
- Decision criterion: Require calibration before operational use.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Humidity model
- Review action: Review penalty assumption.
- Decision criterion: Document simplified relationship.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Shelf life
- Review action: Review base shelf-life estimate.
- Decision criterion: Avoid interpreting as expiry guarantee.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Retail reserve
- Review action: Review required retail hours.
- Decision criterion: Obtain business validation.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Risk score
- Review action: Explain weighted score.
- Decision criterion: Do not present as probability.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Critical category
- Review action: Explain negative slack condition.
- Decision criterion: Require human review.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Quality multiplier
- Review action: Explain commercial value assumption.
- Decision criterion: Do not call food safety certification.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Salvage value
- Review action: Review residual fraction.
- Decision criterion: Require actual buyer validation.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Transport cost
- Review action: Review simplified cost rate.
- Decision criterion: Validate against real costs.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Market prices
- Review action: Review historical simulated labels.
- Decision criterion: Require current verified prices for use.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Distance
- Review action: Review geographic and road-factor approximation.
- Decision criterion: Avoid promising actual ETA.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. TSP
- Review action: Review closed-tour objective.
- Decision criterion: Do not claim capacity or deadline constraints.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Forecast
- Review action: Review scenario assumptions.
- Decision criterion: Do not claim trained ML accuracy.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Uncertainty
- Review action: Document sensitivity to inputs.
- Decision criterion: Present ranges only when supported.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Food safety
- Review action: Require qualified inspection for actual cargo.
- Decision criterion: Never use model alone to clear unsafe food.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Human approval
- Review action: Propose dispatcher confirmation.
- Decision criterion: Do not assume implemented workflow.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Audit
- Review action: Preserve input and decision configuration.
- Decision criterion: Support later review.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Model change
- Review action: Record rationale and regression evidence.
- Decision criterion: Require approval before release.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. External validation
- Review action: Plan independent measured dataset comparison.
- Decision criterion: Mark pending.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Monitoring
- Review action: Propose drift and error tracking.
- Decision criterion: Do not claim active production monitoring.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Decision acceptance
- Review action: Record limitations with report.
- Decision criterion: Keep prototype status explicit.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Model purpose | Not run | Pending |
| 02 Data provenance | Not run | Pending |
| 03 Commodity scope | Not run | Pending |
| 04 Temperature model | Not run | Pending |
| 05 Humidity model | Not run | Pending |
| 06 Shelf life | Not run | Pending |
| 07 Retail reserve | Not run | Pending |
| 08 Risk score | Not run | Pending |
| 09 Critical category | Not run | Pending |
| 10 Quality multiplier | Not run | Pending |
| 11 Salvage value | Not run | Pending |
| 12 Transport cost | Not run | Pending |
| 13 Market prices | Not run | Pending |
| 14 Distance | Not run | Pending |
| 15 TSP | Not run | Pending |
| 16 Forecast | Not run | Pending |
| 17 Uncertainty | Not run | Pending |
| 18 Food safety | Not run | Pending |
| 19 Human approval | Not run | Pending |
| 20 Audit | Not run | Pending |
| 21 Model change | Not run | Pending |
| 22 External validation | Not run | Pending |
| 23 Monitoring | Not run | Pending |
| 24 Decision acceptance | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
