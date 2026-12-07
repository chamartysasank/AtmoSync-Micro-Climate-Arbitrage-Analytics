# AtmoSync — Data, Risk and Financial Analytics Reference

## Scope

This reference explains the analytical assumptions of the local prototype.
It separates environmental condition monitoring from financial decision support.
The sample outputs are simulated and the deterioration model is heuristic.
No result in this document represents verified commercial savings.

## Input datasets

- `data/sample/raw_sensor_events.csv`: raw environmental observations.
- `data/sample/containers.csv`: container identifiers and metadata.
- `data/sample/shipments.csv`: shipment and cargo information.
- `data/sample/locations.csv`: geographic and market locations.
- `data/sample/market_prices.csv`: simulated commodity prices.
- `data/sample/commodities.csv`: commodity metadata.
- `data/sample/route_profiles.csv`: illustrative route alternatives.

## Reproducibility settings

- The simulator uses seed 42.
- The sample reference timestamp is 2026-11-10 12:00 UTC.
- The nominal sensor interval is 15 minutes.
- Fault injection introduces problematic observations for cleaning tests.
- The configured average vehicle speed is 70 km/h.
- The original route model uses a road-distance factor of 1.25.
- These transportation values are project assumptions, not live measurements.

## Data preprocessing

The ingestion layer validates and cleans raw observations before analysis.
Duplicates must be distinguished from independently valid observations.
Invalid sensor values are rejected using configured plausibility ranges.
Temperature plausibility is -30 to 60 degrees Celsius.
Relative humidity plausibility is 0 to 100 percent.
Vibration plausibility is 0 to 10 g.
Plausibility limits are different from recommended storage conditions.

## Recorded sample validation

The archived mid-review validation report records the following results:

| Metric | Recorded value |
| --- | ---: |
| Raw sensor rows | 819 |
| Duplicates removed | 8 |
| Rejected rows | 7 |
| Clean rows | 804 |
| Composite quality score | 99.26/100 |
| Containers | 12 |
| Healthy | 9 |
| At risk, including critical | 3 |
| Critical | 1 |
| Rerouting opportunities | 1 |
| Estimated benefit | USD 56,685.38 |

The retained-record count reconciles as 819 - 8 - 7 = 804.
The composite quality score is not the retained-record percentage.
These figures are historical sample-run evidence, not a new execution.

## Environmental model configuration

- Reference temperature: 7 degrees Celsius.
- Temperature threshold range: 5 to 13 degrees Celsius.
- Relative humidity threshold range: 85 to 95 percent.
- Base shelf life: 21 days.
- Required retail shelf life: 72 hours.
- Q10 factor: 2.5.
- Chill floor: 5 degrees Celsius.
- Low-humidity penalty: 0.25 per 10 percentage points below the minimum.
- Maximum credited inter-reading gap: 1 hour.
- Recent burn-rate window: 60 minutes.

## Deterioration interpretation

Q10 models the change in deterioration rate associated with temperature.
At the reference temperature and adequate humidity, the baseline rate is one.
A ten-degree increase multiplies the baseline temperature-dependent rate by 2.5.
A twenty-degree increase multiplies it by 6.25 before any humidity penalty.
The chill floor prevents additional shelf-life credit below the configured floor.
The model estimates equivalent reference-condition exposure.
It does not measure microbiological safety or establish a certified expiry date.

## Weighted shipment risk

| Risk component | Weight |
| --- | ---: |
| Time margin | 50% |
| Deterioration burn rate | 25% |
| Environmental excursions | 15% |
| Shelf life consumed | 10% |

The weights sum to 100 percent and are configurable assumptions.
The rate normalization cap is configured as 4.0.
The slack normalization scale is configured as 72 hours.
Slack time equals the estimated quality window minus travel time.
Critical classification takes priority when slack is non-positive.
High risk applies to remaining positive slack below 24 hours.
The medium score threshold is 30.
The score is a ranking indicator, not a probability of spoilage.

## Market arbitrage

The decision engine compares expected net value across destinations.
Expected revenue is adjusted for the estimated commercial quality at arrival.
Transportation cost uses cargo weight, distance and the configured rate.
The transportation rate is USD 0.10 per tonne-kilometre.
The handling cost is USD 0.03 per kilogram.
An alternative destination can incur a USD 250 rerouting fee.
The configured minimum benefit is USD 500 and 3 percent of original net value.
The residual salvage value fraction is 0.10.
Recommendations require consideration of original-route deterioration.
All costs are simplified assumptions and should be calibrated before deployment.

## Example interpretation: CNT-009

The sample dashboard identifies CNT-009 as critical.
The displayed original destination is Chicago.
The estimated travel time to Chicago is 29.30 hours.
The displayed quality window is 2.33 hours.
The resulting slack is approximately -26.97 hours.
Denver is a closer alternative in the sample market comparison.
Its displayed transit time is 6.88 hours.
The displayed Chicago and Denver prices are USD 4.13/kg and USD 3.81/kg respectively.
A lower market price can yield higher expected net value when deterioration is reduced.
The result is conditional on the simulated observations and configured costs.

## Verification and future work

- Compare model results against observed product quality from real shipments.
- Calibrate temperature response and humidity penalties for each commodity.
- Validate assumptions about retailer shelf-life requirements.
- Check price provenance, units, timestamps and market coverage.
- Test sensitivity to transportation costs and alternative route times.
- Keep scenario forecasts separate from empirically validated predictions.

## Source references within the repository

- `config/settings.yaml`: primary model and cost settings.
- `analytics/engine.py`: risk and arbitrage calculations.
- `analytics/pipeline.py`: analytical orchestration.
- `ingestion/quality.py`: quality monitoring.
- `analytics/forecast.py`: scenario-based forecasts.
- `MID_REVIEW_VALIDATION.md`: recorded sample execution results.

This document explains the supplied source configuration; it does not replace scientific validation or independently certify the cited assumptions.
