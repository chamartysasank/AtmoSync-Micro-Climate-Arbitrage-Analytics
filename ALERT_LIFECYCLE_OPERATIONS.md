# Alert lifecycle and operator workflow

## Purpose
Manage persistent local alerts while preserving a clear distinction between acknowledgement and resolution.

## Implementation references
`analytics/alert_center.py` · `config/features/alerts.yaml` · `docs/features/06_alert_centre.md`

## Scope and evidence
This guide is based on the supplied AtmoSync Control Center (No Branding) source archive.
The scenarios below are operational instructions and acceptance expectations, not a record of newly executed tests.
The supplied sample data is simulated; model outputs are heuristic where applicable.

## Operational checks

### 1. Generate candidates
- Preparation: Run the analytics pipeline or use the alert sync action.
- Action: Review risk, health, anomaly, forecast and arbitrage categories.
- Expected interpretation: Candidate rules use configured thresholds.
- Evidence to retain: Record candidate counts and data timestamp.
- Review status: Not executed as part of this documentation update.

### 2. Deduplication
- Preparation: Sync the same unchanged results again.
- Action: Compare alert IDs and occurrence counts.
- Expected interpretation: Existing alerts should be updated instead of creating duplicate active entries for the same container and category.
- Evidence to retain: Record created and updated counts.
- Review status: Not executed as part of this documentation update.

### 3. Acknowledge
- Preparation: Choose an OPEN alert.
- Action: Enter an operator label and note, then acknowledge.
- Expected interpretation: Acknowledgement records review; it does not repair the shipment.
- Evidence to retain: Record alert ID and history event.
- Review status: Not executed as part of this documentation update.

### 4. Resolve
- Preparation: Choose an alert after reviewing its condition.
- Action: Enter a resolution note and resolve.
- Expected interpretation: Resolution changes the lifecycle status.
- Evidence to retain: Record why the issue was considered resolved.
- Review status: Not executed as part of this documentation update.

### 5. Escalation
- Preparation: Use controlled test data with increased severity.
- Action: Sync the new candidate in a disposable local store.
- Expected interpretation: A higher severity can reopen acknowledgement.
- Evidence to retain: Record old and new severity.
- Review status: Not executed as part of this documentation update.

### 6. Reopening
- Preparation: Use test data where a resolved condition recurs.
- Action: Sync the candidates again.
- Expected interpretation: A recurring resolved condition can reopen the alert.
- Evidence to retain: Record lifecycle history.
- Review status: Not executed as part of this documentation update.

### 7. Cleared condition
- Preparation: Use a test scenario where the candidate disappears.
- Action: Inspect the condition-active field after synchronization.
- Expected interpretation: A cleared condition is not automatically a human resolution.
- Evidence to retain: Record condition and status separately.
- Review status: Not executed as part of this documentation update.

### 8. Notification boundary
- Preparation: Inspect the configured external alert mode.
- Action: Keep dry-run enabled unless authorized live credentials are available.
- Expected interpretation: The alert centre is independent of the older Slack/email module; local alert history does not prove delivery.
- Evidence to retain: Record notification mode without exposing credentials.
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
