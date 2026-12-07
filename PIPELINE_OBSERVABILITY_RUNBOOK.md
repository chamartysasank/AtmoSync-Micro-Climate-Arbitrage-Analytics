# Pipeline observability and incident diagnosis

## Purpose
Use run history and health indicators to identify failed or stale processing.

## Implementation references
`common/monitoring.py` · `run_local.py` · `config/features/monitoring.yaml`

## Scope and evidence
This guide is based on the supplied AtmoSync Control Center (No Branding) source archive.
The scenarios below are operational instructions and acceptance expectations, not a record of newly executed tests.
The supplied sample data is simulated; model outputs are heuristic where applicable.

## Operational checks

### 1. Run identity
- Preparation: Open System Monitoring after a local pipeline run.
- Action: Select the latest run and inspect its identifier.
- Expected interpretation: Each recorded run has step information and status.
- Evidence to retain: Record run ID and timestamp.
- Review status: Not executed as part of this documentation update.

### 2. Step timing
- Preparation: Inspect individual pipeline steps.
- Action: Compare durations across comparable runs.
- Expected interpretation: A slow step is a diagnostic clue, not proof of a particular root cause.
- Evidence to retain: Record step name and duration.
- Review status: Not executed as part of this documentation update.

### 3. Failure diagnosis
- Preparation: Inspect failed steps and error logs.
- Action: Check the earliest relevant error before restarting.
- Expected interpretation: Pipeline errors propagate; a monitoring write error is separately logged.
- Evidence to retain: Record exception and affected step.
- Review status: Not executed as part of this documentation update.

### 4. Stale data
- Preparation: Compare the latest run timestamp to the configured 24-hour age threshold.
- Action: Review the run-age indicator.
- Expected interpretation: A stale run triggers a warning under default settings.
- Evidence to retain: Record time and age.
- Review status: Not executed as part of this documentation update.

### 5. Error threshold
- Preparation: Review errors in the preceding 24 hours.
- Action: Compare against warning count 1 and failure count 5.
- Expected interpretation: Thresholds are configurable operational defaults.
- Evidence to retain: Record error count.
- Review status: Not executed as part of this documentation update.

### 6. Ingestion threshold
- Preparation: Inspect rejection percentage in ingestion history.
- Action: Compare with warning 5% and failure 15%.
- Expected interpretation: Rejection rate is distinct from the overall data quality score.
- Evidence to retain: Record both metrics.
- Review status: Not executed as part of this documentation update.

### 7. Integration status
- Preparation: Inspect the integration status panel.
- Action: Check configuration presence without exposing secret values.
- Expected interpretation: Configured does not mean a live connection succeeded.
- Evidence to retain: Record verification separately.
- Review status: Not executed as part of this documentation update.

### 8. Log retention
- Preparation: Review the configured 30-day retention setting.
- Action: Use a test store before invoking cleanup routines.
- Expected interpretation: Retention is a maintenance policy; it does not establish that a scheduler is installed.
- Evidence to retain: Record cleanup authorization and actual outcome.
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
