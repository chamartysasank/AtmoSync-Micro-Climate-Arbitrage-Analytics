# External integration readiness and release gates

## Purpose
Prepare external integration checks without claiming deployment or live verification.

## Implementation references
`docs/setup/full_integration.md` · `streaming/consumer.py` · `.env.example` · `.gitignore`

## Scope and evidence
This guide is based on the supplied AtmoSync Control Center (No Branding) source archive.
The scenarios below are operational instructions and acceptance expectations, not a record of newly executed tests.
The supplied sample data is simulated; model outputs are heuristic where applicable.

## Operational checks

### 1. Secret handling
- Preparation: Copy `.env.example` locally when integration testing is authorized.
- Action: Populate credentials only in the ignored `.env` file.
- Expected interpretation: Credentials should never be committed or pasted into logs.
- Evidence to retain: Record configuration presence, not values.
- Review status: Not executed as part of this documentation update.

### 2. Kafka broker
- Preparation: Start a permitted broker using the supplied Compose configuration.
- Action: Verify broker reachability and expected topics independently.
- Expected interpretation: A running local dashboard does not establish broker connectivity.
- Evidence to retain: Record broker test status.
- Review status: Not executed as part of this documentation update.

### 3. Kafka valid event
- Preparation: Send a controlled valid sample event in a test environment.
- Action: Inspect the configured consumer sink output.
- Expected interpretation: Valid messages should be decoded, validated and written to the selected sink.
- Evidence to retain: Record event ID and sink evidence.
- Review status: Not executed as part of this documentation update.

### 4. Dead-letter delivery
- Preparation: Send malformed test JSON to the primary topic.
- Action: Inspect the configured DLQ and rejection reasons.
- Expected interpretation: Consumer code flushes rejected messages to the DLQ before committing offsets.
- Evidence to retain: Record observed delivery; live behavior remains unverified until tested.
- Review status: Not executed as part of this documentation update.

### 5. Snowflake setup
- Preparation: Use authorized test credentials and the supplied setup SQL.
- Action: Run the documented sample loader and verify table row counts.
- Expected interpretation: Cloud warehouse setup requires an actual account and permissions.
- Evidence to retain: Record query IDs or sanitized results.
- Review status: Not executed as part of this documentation update.

### 6. dbt cloud target
- Preparation: From dbt_project, run `dbt debug --profiles-dir . --target snowflake`.
- Action: Run `dbt build --profiles-dir . --target snowflake` only after configuration succeeds.
- Expected interpretation: A successful local DuckDB build does not establish Snowflake parity.
- Evidence to retain: Record build status and failures.
- Review status: Not executed as part of this documentation update.

### 7. BI integration
- Preparation: Review Tableau CSV exports and dashboard build instructions.
- Action: Confirm mentor approval for Tableau versus the assigned Superset requirement.
- Expected interpretation: A CSV export is not a completed Tableau workbook or Superset deployment.
- Evidence to retain: Record approved BI target and artifact status.
- Review status: Not executed as part of this documentation update.

### 8. Release decision
- Preparation: Collect evidence for all requested integrations.
- Action: Separate passed checks, blocked checks and unexecuted checks.
- Expected interpretation: The current package should be described as a local prototype until external gates are actually met.
- Evidence to retain: Record remaining owners and next actions.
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
