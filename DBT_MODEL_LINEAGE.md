# dbt model lineage and review

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `dbt_project/models`
- `dbt_project/models/schema.yml`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Sources
- Review action: Inspect sources.yml.
- Decision criterion: Confirm raw relation names.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Sensor staging
- Review action: Inspect stg_sensor_events.sql.
- Decision criterion: Trace cleaning and deduplication.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Shipment staging
- Review action: Inspect stg_shipments.sql.
- Decision criterion: Trace shipment fields.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Container staging
- Review action: Inspect stg_containers.sql.
- Decision criterion: Trace container identifiers.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Commodity staging
- Review action: Inspect stg_commodities.sql.
- Decision criterion: Trace commodity assumptions.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Location staging
- Review action: Inspect stg_locations.sql.
- Decision criterion: Trace geographic attributes.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Price staging
- Review action: Inspect stg_market_prices.sql.
- Decision criterion: Trace modal price fields.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Rated readings
- Review action: Inspect int_readings_rated.sql.
- Decision criterion: Trace deterioration inputs.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Last reading
- Review action: Inspect int_container_last_reading.sql.
- Decision criterion: Verify latest observation selection.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Container status
- Review action: Inspect int_container_status.sql.
- Decision criterion: Trace risk and quality window.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Latest market
- Review action: Inspect int_market_latest.sql.
- Decision criterion: Verify selected market price date.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Health mart
- Review action: Inspect mart_container_health.sql.
- Decision criterion: Verify container grain.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Risk mart
- Review action: Inspect mart_shipment_risk.sql.
- Decision criterion: Verify shipment grain.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Options mart
- Review action: Inspect mart_arbitrage_options.sql.
- Decision criterion: Verify candidate-market grain.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Recommendations mart
- Review action: Inspect mart_arbitrage_recommendations.sql.
- Decision criterion: Trace decision filter.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Executive mart
- Review action: Inspect mart_executive_kpis.sql.
- Decision criterion: Reconcile summary totals.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Hourly mart
- Review action: Inspect mart_sensor_hourly.sql.
- Decision criterion: Verify hourly grouping.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Market mart
- Review action: Inspect mart_market_comparison.sql.
- Decision criterion: Check market comparison fields.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Macros
- Review action: Inspect macros/helpers.sql.
- Decision criterion: Review shared SQL calculations.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Schema tests
- Review action: Inspect schema.yml.
- Decision criterion: Review uniqueness and accepted values.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Custom assertion
- Review action: Inspect assert_reroute_only_when_degrading.sql.
- Decision criterion: Require qualifying degradation condition.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Profiles
- Review action: Inspect profiles.yml without secrets.
- Decision criterion: Confirm selected warehouse target.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Config parity
- Review action: Compare dbt variables to settings.yaml.
- Decision criterion: Resolve drift before publication.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Build evidence
- Review action: Run dbt build in configured environment.
- Decision criterion: Save actual test output.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Sources | Not run | Pending |
| 02 Sensor staging | Not run | Pending |
| 03 Shipment staging | Not run | Pending |
| 04 Container staging | Not run | Pending |
| 05 Commodity staging | Not run | Pending |
| 06 Location staging | Not run | Pending |
| 07 Price staging | Not run | Pending |
| 08 Rated readings | Not run | Pending |
| 09 Last reading | Not run | Pending |
| 10 Container status | Not run | Pending |
| 11 Latest market | Not run | Pending |
| 12 Health mart | Not run | Pending |
| 13 Risk mart | Not run | Pending |
| 14 Options mart | Not run | Pending |
| 15 Recommendations mart | Not run | Pending |
| 16 Executive mart | Not run | Pending |
| 17 Hourly mart | Not run | Pending |
| 18 Market mart | Not run | Pending |
| 19 Macros | Not run | Pending |
| 20 Schema tests | Not run | Pending |
| 21 Custom assertion | Not run | Pending |
| 22 Profiles | Not run | Pending |
| 23 Config parity | Not run | Pending |
| 24 Build evidence | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
