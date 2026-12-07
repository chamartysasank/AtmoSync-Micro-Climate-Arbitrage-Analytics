# AtmoSync Control Center — Feature and Operator Guide

## Purpose

AtmoSync is a cold-chain analytics and decision-support prototype.
The control center combines environmental monitoring, shipment risk and market intelligence.
This guide explains the 13 modules in the neutral-branded Control Center edition.
The bundled datasets are simulated; recommendations are not operational dispatch instructions.

## Starting the application

- Open the project root in a terminal.
- Use the existing Python virtual environment if dependencies are installed.
- On Windows, execute `.\.venv\Scripts\python.exe -m streamlit run app/streamlit_app.py`.
- Open the local URL printed by Streamlit.
- Keep the terminal open during the session.
- Use the Operations workspace sidebar to navigate between modules.

## 1. Overview

- Review total containers and the healthy, at-risk and critical counts.
- Remember that critical shipments are included in the at-risk total.
- Inspect the estimated financial benefit and rerouting opportunities.
- Use the priority decision area to identify shipments requiring investigation.
- Expand detailed tables when individual records are needed.

## 2. Shipment Monitoring

- Select a container and inspect its sensor history.
- Compare temperature and humidity patterns over time.
- Investigate sustained excursions rather than relying on a single reading.
- Compare a healthy container with a critical container for context.

## 3. Anomaly Detection

- Inspect missing, invalid and out-of-threshold readings.
- Review statistical anomalies, rapid changes and stuck-sensor indicators.
- Check reporting gaps and the explanations attached to flags.
- Use WARNING and CRITICAL severity to prioritize investigation.
- A flagged reading is not proof that the cargo has spoiled.

## 4. Shipment Health

- Inspect the condition score on a 0–100 scale.
- Review penalties associated with temperature, humidity and vibration.
- Interpret the score as a condition indicator, not a spoilage probability.
- Local history persistence uses DuckDB when the database is available.

## 5. Risk Forecasting

- Compare hold, trend and pessimistic scenarios.
- Review forecasts at 6, 12, 24 and 48 hours.
- Inspect assumptions before interpreting projected deterioration.
- Treat the projections as what-if estimates rather than calibrated predictions.

## 6. Route Intelligence

- Select a shipment to compare alternative markets and route profiles.
- Review distance, transit time, transport cost and illustrative exposure.
- Compare expected net value rather than selling price alone.
- Consider the original destination before recommending a change.
- Sample route profiles do not represent live traffic or weather.

## 7. Route Optimization Lab

- Select the starting and ending depot.
- Choose delivery markets to visit once each.
- Compare input-order and optimized closed-tour distances.
- Read the numbered visit sequence and distance reduction.
- This experimental TSP module is separate from single-shipment arbitrage.

## 8. Market Analytics

- Compare historical simulated commodity price series.
- Review market trends, volatility and price differences.
- Distinguish gross margins from margins after transport and handling.
- Market-to-market margin calculations do not account for spoilage by themselves.

## 9. Alert Centre

- Filter alerts by severity, category, shipment or status.
- Inspect risk, health, anomaly, forecast and arbitrage warnings.
- Acknowledge or resolve alerts using the local workflow.
- Review alert history where persistence is available.
- Do not assume that external email or Slack delivery is connected.

## 10. Data Quality

- Review completeness, validity, uniqueness and timeliness metrics.
- Inspect missing, duplicate and invalid records.
- Use per-container and per-field summaries to locate recurring issues.
- Treat the overall score as a configured composite metric.

## 11. Simulation Lab

- Compare normal and abnormal environmental scenarios.
- Explore compressor failure, temperature drift and other sample faults.
- Compare results under controlled noise conditions.
- Use replay to investigate a historical point in the simulated sequence.
- Scenario parameters are illustrative, not calibrated equipment failure models.

## 12. Reports

- Review executive KPIs and shipment summaries.
- Export available CSV and PDF reports for review.
- Retain simulated and heuristic labels in exported material.
- Verify that the displayed results correspond to the selected run.

## 13. System Monitoring

- Review recorded pipeline runs, steps and errors.
- Inspect integration configuration indicators.
- Configuration presence is not proof of a successful external connection.
- Investigate failed steps before trusting downstream outputs.

## Suggested demonstration checklist

- [ ] Open the overview and confirm the expected sample KPIs.
- [ ] Investigate CNT-009 using Shipment Monitoring.
- [ ] Inspect the related anomaly and risk results.
- [ ] Compare Chicago and Denver in Route Intelligence.
- [ ] Change the selected cities in Route Optimization Lab.
- [ ] Compare normal and abnormal conditions in Simulation Lab.
- [ ] Generate a report and inspect its labels.
- [ ] Review pipeline status and record any errors encountered.

## Implementation references

- `app/streamlit_app.py`: navigation and page configuration.
- `app/design.py`: custom control-center presentation.
- `app/views/`: individual dashboard modules.
- `app/context.py`: shared application context.
- `FEATURE_CHANGELOG.md`: feature implementation history.
- `MID_REVIEW_VALIDATION.md`: previous validation evidence and limitations.

This guide documents the supplied implementation; the checklist is a proposed operator verification procedure, not a claim that every check was rerun.
