# Git review and maintenance workflow

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `.gitignore`
- `BATCH_UPLOAD_GUIDE.md`
- `docs/setup/github_upload_guide.md`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Branch
- Review action: Check current branch before changes.
- Decision criterion: Use assigned individual branch.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Status
- Review action: Run git status --short.
- Decision criterion: Review unrelated changes.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Diff
- Review action: Run git diff.
- Decision criterion: Understand every change.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Staging
- Review action: Stage only related files.
- Decision criterion: Avoid indiscriminate adds.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Staged diff
- Review action: Run git diff --cached.
- Decision criterion: Review actual commit contents.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Documentation
- Review action: Check descriptions against source.
- Decision criterion: Remove unsupported claims.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Code changes
- Review action: Run relevant tests.
- Decision criterion: Record actual outcome.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Generated database
- Review action: Check ignored DuckDB files.
- Decision criterion: Do not commit runtime database.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Raw data
- Review action: Review data/raw ignore rules.
- Decision criterion: Avoid unapproved datasets.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Processed data
- Review action: Review generated data exclusions.
- Decision criterion: Avoid bulky generated files.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Virtual environment
- Review action: Check .venv ignored.
- Decision criterion: Keep environment out of repository.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Cache
- Review action: Check Python and pytest caches.
- Decision criterion: Exclude generated artifacts.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Secrets
- Review action: Check .env and credential strings.
- Decision criterion: Stop if secrets appear.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Reports
- Review action: Review example versus generated outputs.
- Decision criterion: Preserve intentional samples only.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Tableau exports
- Review action: Review changed CSV files.
- Decision criterion: Check provenance before commit.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Commit message
- Review action: Describe actual change.
- Decision criterion: Avoid misleading implementation claims.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Review grouping
- Review action: Group related changes by purpose.
- Decision criterion: Avoid artificial splitting.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Commit timing
- Review action: Use actual work date.
- Decision criterion: Never backdate contribution evidence.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Push
- Review action: Confirm target remote and branch.
- Decision criterion: Avoid unintended branch updates.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Pull request
- Review action: Summarize purpose and limitations.
- Decision criterion: Request review when appropriate.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Merge conflict
- Review action: Resolve with source understanding.
- Decision criterion: Retest affected modules.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Rollback
- Review action: Use reviewed revert for shared changes.
- Decision criterion: Avoid rewriting shared history.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Dashboard tracking
- Review action: Check internship recorded contribution.
- Decision criterion: Do not assume eligibility.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Maintenance
- Review action: Record genuine next task.
- Decision criterion: Prioritize useful project improvement.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Branch | Not run | Pending |
| 02 Status | Not run | Pending |
| 03 Diff | Not run | Pending |
| 04 Staging | Not run | Pending |
| 05 Staged diff | Not run | Pending |
| 06 Documentation | Not run | Pending |
| 07 Code changes | Not run | Pending |
| 08 Generated database | Not run | Pending |
| 09 Raw data | Not run | Pending |
| 10 Processed data | Not run | Pending |
| 11 Virtual environment | Not run | Pending |
| 12 Cache | Not run | Pending |
| 13 Secrets | Not run | Pending |
| 14 Reports | Not run | Pending |
| 15 Tableau exports | Not run | Pending |
| 16 Commit message | Not run | Pending |
| 17 Review grouping | Not run | Pending |
| 18 Commit timing | Not run | Pending |
| 19 Push | Not run | Pending |
| 20 Pull request | Not run | Pending |
| 21 Merge conflict | Not run | Pending |
| 22 Rollback | Not run | Pending |
| 23 Dashboard tracking | Not run | Pending |
| 24 Maintenance | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
