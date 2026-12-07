# Executive report export acceptance checklist

## Purpose
Verify that exported business summaries faithfully communicate existing calculations and their limitations.

## Implementation references
`analytics/reporting.py` · `config/features/reporting.yaml` · `tests/test_reporting.py`

## Scope and evidence
This guide is based on the supplied AtmoSync Control Center (No Branding) source archive.
The scenarios below are operational instructions and acceptance expectations, not a record of newly executed tests.
The supplied sample data is simulated; model outputs are heuristic where applicable.

## Operational checks

### 1. Input snapshot
- Preparation: Identify the pipeline run or sample used for the report.
- Action: Record dataset identity and configuration.
- Expected interpretation: The report summarizes existing analytics rather than a new calculation engine.
- Evidence to retain: Record the run context.
- Review status: Not executed as part of this documentation update.

### 2. KPI reconciliation
- Preparation: Compare container counts against Overview.
- Action: Check healthy, at-risk and critical counts.
- Expected interpretation: Critical is included in the at-risk count in the sample KPIs.
- Evidence to retain: Record differences without summing overlapping categories.
- Review status: Not executed as part of this documentation update.

### 3. Financial reconciliation
- Preparation: Compare the report reroute benefit to the recommendation output.
- Action: Check rounding and currency units.
- Expected interpretation: The sample benefit is estimated, not realized savings.
- Evidence to retain: Record both values.
- Review status: Not executed as part of this documentation update.

### 4. CSV export
- Preparation: Download the CSV bundle.
- Action: Extract the bundle and inspect the headers and rows.
- Expected interpretation: CSV tables should contain full exported rows.
- Evidence to retain: Record missing tables or malformed files.
- Review status: Not executed as part of this documentation update.

### 5. PDF export
- Preparation: Download the executive PDF from Reports.
- Action: Open the resulting file in a PDF reader.
- Expected interpretation: The PDF presents summary tables with a configured row limit.
- Evidence to retain: Record page count and readability.
- Review status: Not executed as part of this documentation update.

### 6. Label preservation
- Preparation: Inspect the PDF limitations text and CSV README_LABELS.txt.
- Action: Check simulated and heuristic labels.
- Expected interpretation: The reader should not mistake sample outputs for verified real-world results.
- Evidence to retain: Record any missing label.
- Review status: Not executed as part of this documentation update.

### 7. Empty result handling
- Preparation: Use a controlled test fixture with an empty recommendation table.
- Action: Check the report output rather than fabricating a recommendation.
- Expected interpretation: Empty tables should be handled by reporting code.
- Evidence to retain: Record expected versus observed behavior.
- Review status: Not executed as part of this documentation update.

### 8. Distribution
- Preparation: Review exports before sharing.
- Action: Remove private data if real datasets are introduced and keep raw credentials out.
- Expected interpretation: Report sharing does not imply production approval.
- Evidence to retain: Record review outcome and intended recipient.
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
