# TSP edge-case test catalog

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `analytics/tsp.py`
- `app/views/network.py`
- `tests/test_tsp.py`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Depot
- Review action: Select a valid starting location.
- Decision criterion: Confirm start and end match.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Single stop
- Review action: Test smallest supported tour.
- Decision criterion: Record validation or result.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Two stops
- Review action: Test simple known tour.
- Decision criterion: Compare manual distance.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Three stops
- Review action: Enumerate all permutations.
- Decision criterion: Compare optimum.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Four stops
- Review action: Use small brute-force fixture.
- Decision criterion: Compare optimum.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Repeated stop
- Review action: Submit duplicate identifiers in isolated test.
- Decision criterion: Check validation behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Unknown stop
- Review action: Submit missing location identifier.
- Decision criterion: Record explicit error behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Maximum size
- Review action: Inspect supported location limit.
- Decision criterion: Avoid exponential overload.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Over limit
- Review action: Test input beyond limit.
- Decision criterion: Confirm guarded behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Coincident coordinates
- Review action: Use two distinct IDs at same location.
- Decision criterion: Review zero-weight edges.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Symmetry
- Review action: Compare distances A-B and B-A.
- Decision criterion: Expect geographic symmetry.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Distance units
- Review action: Inspect Haversine output.
- Decision criterion: Keep kilometres consistent.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Equator case
- Review action: Use known short coordinate difference.
- Decision criterion: Compare reference arithmetic.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Antimeridian
- Review action: Use longitudes near opposite signs.
- Decision criterion: Review numerical stability.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. High latitude
- Review action: Use valid polar-near coordinates.
- Decision criterion: Review finite distances.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Invalid coordinate
- Review action: Use latitude outside range in test.
- Decision criterion: Document validation gap if any.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Tour closure
- Review action: Inspect returned sequence.
- Decision criterion: Require return to depot.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Visit uniqueness
- Review action: Count non-depot nodes in sequence.
- Decision criterion: Require each selected stop once.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Baseline order
- Review action: Calculate input-order distance.
- Decision criterion: Compare against optimized distance.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Savings
- Review action: Subtract optimized from baseline distance.
- Decision criterion: Check nonnegative within tolerance.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Zero baseline
- Review action: Use coincident locations.
- Decision criterion: Review percentage division handling.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Tie
- Review action: Use symmetric geometry.
- Decision criterion: Accept equal optimal tours.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. UI graph
- Review action: Compare displayed nodes to selected IDs.
- Decision criterion: Avoid misleading route rendering.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Scope
- Review action: Record geographic model limits.
- Decision criterion: Do not claim traffic-aware route planning.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Depot | Not run | Pending |
| 02 Single stop | Not run | Pending |
| 03 Two stops | Not run | Pending |
| 04 Three stops | Not run | Pending |
| 05 Four stops | Not run | Pending |
| 06 Repeated stop | Not run | Pending |
| 07 Unknown stop | Not run | Pending |
| 08 Maximum size | Not run | Pending |
| 09 Over limit | Not run | Pending |
| 10 Coincident coordinates | Not run | Pending |
| 11 Symmetry | Not run | Pending |
| 12 Distance units | Not run | Pending |
| 13 Equator case | Not run | Pending |
| 14 Antimeridian | Not run | Pending |
| 15 High latitude | Not run | Pending |
| 16 Invalid coordinate | Not run | Pending |
| 17 Tour closure | Not run | Pending |
| 18 Visit uniqueness | Not run | Pending |
| 19 Baseline order | Not run | Pending |
| 20 Savings | Not run | Pending |
| 21 Zero baseline | Not run | Pending |
| 22 Tie | Not run | Pending |
| 23 UI graph | Not run | Pending |
| 24 Scope | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
