# Secrets and credentials policy

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `.env.example`
- `.gitignore`
- `common/config.py`
- `analytics/alerts.py`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Environment template
- Review action: Inspect .env.example.
- Decision criterion: Keep placeholders only.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Local secrets
- Review action: Store values in .env.
- Decision criterion: Never commit actual values.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Ignore rule
- Review action: Inspect .gitignore .env entry.
- Decision criterion: Verify git status before commit.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Snowflake account
- Review action: Treat account configuration as environment-specific.
- Decision criterion: Avoid publishing private details.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Snowflake user
- Review action: Use dedicated test identity where possible.
- Decision criterion: Avoid shared personal credentials.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Snowflake password
- Review action: Store outside source code.
- Decision criterion: Rotate if exposed.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Snowflake role
- Review action: Review least privilege requirements.
- Decision criterion: Avoid broad admin role for demo.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Warehouse
- Review action: Use approved test warehouse.
- Decision criterion: Monitor cost and stop unnecessary use.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Database schema
- Review action: Use isolated test schema.
- Decision criterion: Avoid production writes.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Slack webhook
- Review action: Treat URL as secret.
- Decision criterion: Do not include in screenshots.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. SMTP host
- Review action: Document configuration without credentials.
- Decision criterion: Verify approved provider.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. SMTP user
- Review action: Keep private if identifying.
- Decision criterion: Avoid sharing in report.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. SMTP password
- Review action: Keep in environment.
- Decision criterion: Rotate exposed values.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Recipient address
- Review action: Use approved test recipient.
- Decision criterion: Avoid accidental external alerts.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Dry run
- Review action: Keep alerts.dry_run true during demo.
- Decision criterion: Do not send test messages unintentionally.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Logs
- Review action: Inspect logs for secret values.
- Decision criterion: Redact before sharing.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Exceptions
- Review action: Inspect connection error output.
- Decision criterion: Avoid revealing tokens.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Screenshots
- Review action: Review terminal and dashboard captures.
- Decision criterion: Remove private identifiers.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Git history
- Review action: Scan staged changes for secrets.
- Decision criterion: Stop commit if found.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Exposure response
- Review action: Revoke and rotate exposed credential.
- Decision criterion: History deletion alone is insufficient.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Access review
- Review action: Document authorized maintainers.
- Decision criterion: Review permissions before deployment.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Local UI
- Review action: Do not assume authentication exists.
- Decision criterion: Keep local service private.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Network exposure
- Review action: Review binding before sharing.
- Decision criterion: Require security review for remote access.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Policy acceptance
- Review action: Record review without secret material.
- Decision criterion: Treat policy as proposed until adopted.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Environment template | Not run | Pending |
| 02 Local secrets | Not run | Pending |
| 03 Ignore rule | Not run | Pending |
| 04 Snowflake account | Not run | Pending |
| 05 Snowflake user | Not run | Pending |
| 06 Snowflake password | Not run | Pending |
| 07 Snowflake role | Not run | Pending |
| 08 Warehouse | Not run | Pending |
| 09 Database schema | Not run | Pending |
| 10 Slack webhook | Not run | Pending |
| 11 SMTP host | Not run | Pending |
| 12 SMTP user | Not run | Pending |
| 13 SMTP password | Not run | Pending |
| 14 Recipient address | Not run | Pending |
| 15 Dry run | Not run | Pending |
| 16 Logs | Not run | Pending |
| 17 Exceptions | Not run | Pending |
| 18 Screenshots | Not run | Pending |
| 19 Git history | Not run | Pending |
| 20 Exposure response | Not run | Pending |
| 21 Access review | Not run | Pending |
| 22 Local UI | Not run | Pending |
| 23 Network exposure | Not run | Pending |
| 24 Policy acceptance | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
