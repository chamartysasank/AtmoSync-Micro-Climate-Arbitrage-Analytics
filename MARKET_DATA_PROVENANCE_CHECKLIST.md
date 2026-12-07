# Market data provenance and interpretation

## Purpose
Keep simulated wholesale prices separate from historical retail-derived information.

## Implementation references
`analytics/market.py` · `config/features/market.yaml` · `docs/features/05_market_intelligence.md`

## Scope and evidence
This guide is based on the supplied AtmoSync Control Center (No Branding) source archive.
The scenarios below are operational instructions and acceptance expectations, not a record of newly executed tests.
The supplied sample data is simulated; model outputs are heuristic where applicable.

## Operational checks

### 1. Dataset identification
- Preparation: Open Market Analytics.
- Action: Inspect dataset ID, type and description.
- Expected interpretation: The bundled sample is labeled SIMULATED.
- Evidence to retain: Record the dataset ID.
- Review status: Not executed as part of this documentation update.

### 2. Optional historical data
- Preparation: Review the hab_derived entry.
- Action: Check whether the optional processed file actually exists.
- Expected interpretation: A missing optional dataset is skipped rather than treated as real data.
- Evidence to retain: Record availability.
- Review status: Not executed as part of this documentation update.

### 3. Conversion assumptions
- Preparation: Review the HAB conversion module before using derived prices.
- Action: Document original units, retail-to-wholesale assumptions and source license.
- Expected interpretation: Derived wholesale values are not directly measured wholesale quotes.
- Evidence to retain: Retain source provenance.
- Review status: Not executed as part of this documentation update.

### 4. Price trends
- Preparation: Select one market and commodity.
- Action: Review seven-day and 30-day changes.
- Expected interpretation: The trend describes the chosen price series, not a guaranteed future direction.
- Evidence to retain: Record dates and dataset type.
- Review status: Not executed as part of this documentation update.

### 5. Volatility
- Preparation: Review the 14-day volatility window.
- Action: Compare markets over comparable dates and units.
- Expected interpretation: Volatility summarizes historical variation.
- Evidence to retain: Record window and missing observations.
- Review status: Not executed as part of this documentation update.

### 6. Stable label
- Preparation: Check the seven-day percentage change.
- Action: Compare it with the configured 2% stable band.
- Expected interpretation: A stable label is rule-based and does not guarantee future stability.
- Evidence to retain: Record percentage and label.
- Review status: Not executed as part of this documentation update.

### 7. Market-pair margin
- Preparation: Select a buy and sell market.
- Action: Compare same-date prices after transport and handling assumptions.
- Expected interpretation: A gross price difference is not equivalent to net margin.
- Evidence to retain: Record quantity and costs.
- Review status: Not executed as part of this documentation update.

### 8. Reporting provenance
- Preparation: Export a report using the chosen price dataset.
- Action: Inspect dataset labels in the report and CSV bundle.
- Expected interpretation: The export should preserve simulated or historical-derived provenance.
- Evidence to retain: Record label discrepancies for investigation.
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
