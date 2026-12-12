# Relational integrity review

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `data/sample/shipments.csv`
- `data/sample/locations.csv`
- `dbt_project/models/schema.yml`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Container key
- Review action: Check container_id uniqueness.
- Decision criterion: Investigate duplicate master records.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Shipment key
- Review action: Check shipment_id uniqueness.
- Decision criterion: Reject ambiguous shipment mapping.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Commodity key
- Review action: Check commodity_id uniqueness.
- Decision criterion: Resolve missing commodity metadata.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Location key
- Review action: Check location_id uniqueness.
- Decision criterion: Resolve ambiguous destination.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Shipment container
- Review action: Join shipments to containers.
- Decision criterion: Report orphan shipment rows.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Shipment commodity
- Review action: Join shipments to commodities.
- Decision criterion: Report missing commodity references.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Planned destination
- Review action: Join planned_destination_id to locations.
- Decision criterion: Report unknown destinations.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Origin
- Review action: Join origin_id to locations.
- Decision criterion: Review missing origins.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Market ID
- Review action: Join market_prices market_id to locations.
- Decision criterion: Require market metadata.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Market commodity
- Review action: Join price commodity_id to commodities.
- Decision criterion: Avoid comparing different products.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Sensor container
- Review action: Join cleaned sensor rows to containers.
- Decision criterion: Report orphan observations.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Sensor shipment
- Review action: Join sensor shipment_id to shipments.
- Decision criterion: Report mismatches.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Sensor identity
- Review action: Compare sensor_id to container assignment.
- Decision criterion: Review reassignment assumptions.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Quantity
- Review action: Inspect quantity_kg for positivity.
- Decision criterion: Exclude invalid quantities from financial scenarios.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Departure
- Review action: Parse departure_ts.
- Decision criterion: Flag invalid dates.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Arrival
- Review action: Compare planned_arrival_ts with departure_ts.
- Decision criterion: Investigate negative planned duration.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Coordinates
- Review action: Inspect location latitude and longitude.
- Decision criterion: Flag impossible locations.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Route distance
- Review action: Check route_km for nonnegative values.
- Decision criterion: Investigate inconsistent routes.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Life consumed
- Review action: Inspect pre_loading_life_consumed units in engine.
- Decision criterion: Avoid treating fraction as hours.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Market flag
- Review action: Compare is_market to candidate destinations.
- Decision criterion: Exclude unintended destinations.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Price grain
- Review action: Check price_date market_id commodity_id combinations.
- Decision criterion: Document duplicate-price policy.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Join cardinality
- Review action: Compare row counts before and after joins.
- Decision criterion: Investigate unexpected multiplication.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. SQL tests
- Review action: Inspect relationships and unique tests in schema.yml.
- Decision criterion: Document uncovered constraints.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Change approval
- Review action: Retest joins after master data updates.
- Decision criterion: Record review evidence.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Container key | Not run | Pending |
| 02 Shipment key | Not run | Pending |
| 03 Commodity key | Not run | Pending |
| 04 Location key | Not run | Pending |
| 05 Shipment container | Not run | Pending |
| 06 Shipment commodity | Not run | Pending |
| 07 Planned destination | Not run | Pending |
| 08 Origin | Not run | Pending |
| 09 Market ID | Not run | Pending |
| 10 Market commodity | Not run | Pending |
| 11 Sensor container | Not run | Pending |
| 12 Sensor shipment | Not run | Pending |
| 13 Sensor identity | Not run | Pending |
| 14 Quantity | Not run | Pending |
| 15 Departure | Not run | Pending |
| 16 Arrival | Not run | Pending |
| 17 Coordinates | Not run | Pending |
| 18 Route distance | Not run | Pending |
| 19 Life consumed | Not run | Pending |
| 20 Market flag | Not run | Pending |
| 21 Price grain | Not run | Pending |
| 22 Join cardinality | Not run | Pending |
| 23 SQL tests | Not run | Pending |
| 24 Change approval | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
