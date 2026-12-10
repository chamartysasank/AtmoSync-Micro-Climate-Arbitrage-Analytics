# Dead-letter queue rejection and recovery

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `streaming/consumer.py`
- `streaming/validation.py`
- `tests/test_streaming.py`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Malformed JSON
- Review action: Submit invalid JSON bytes to process_messages.
- Decision criterion: Expect bad_json rejection.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Missing identifier
- Review action: Remove required string key.
- Decision criterion: Inspect missing reason.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Wrong identifier type
- Review action: Use numeric container_id.
- Decision criterion: Inspect type reason.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Wrong numeric type
- Review action: Use string temperature.
- Decision criterion: Inspect type reason.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Null numeric
- Review action: Use null temperature.
- Decision criterion: Confirm later cleaning responsibility.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Non-object JSON
- Review action: Try array and scalar in isolated test.
- Decision criterion: Record handling gap if raised.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. UTF-8 payload
- Review action: Inspect build_dlq_message output.
- Decision criterion: Preserve original payload.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Binary payload
- Review action: Use non-UTF-8 bytes.
- Decision criterion: Verify base64 preservation.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Source topic
- Review action: Inspect rejection envelope.
- Decision criterion: Require traceable origin.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Rejection time
- Review action: Inspect rejected_at.
- Decision criterion: Require UTC-aware provenance.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Problem list
- Review action: Use multiple validation failures.
- Decision criterion: Preserve all reasons.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Handler delivery
- Review action: Use mocked producer callback.
- Decision criterion: Record delivery errors.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Flush timeout
- Review action: Simulate undelivered messages.
- Decision criterion: Expect failure before commit.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Same topic
- Review action: Configure main and DLQ identically in test.
- Decision criterion: Expect explicit rejection.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Consumer subscription
- Review action: Inspect subscription list.
- Decision criterion: Do not consume DLQ in main loop.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Offset order
- Review action: Trace sink then flush then commit.
- Decision criterion: Preserve failure semantics.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Payload privacy
- Review action: Review rejected payload before sharing.
- Decision criterion: Redact sensitive data.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Quarantine retention
- Review action: Propose limited retention policy.
- Decision criterion: Obtain operational approval.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Reprocessing
- Review action: Prepare corrected copy of rejected payload.
- Decision criterion: Keep original evidence intact.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Replay identity
- Review action: Preserve or explicitly map event identifiers.
- Decision criterion: Avoid accidental duplicate shipment readings.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Authorization
- Review action: Restrict replay operation in deployment design.
- Decision criterion: Do not assume existing access control.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Loop prevention
- Review action: Test invalid replay only in isolation.
- Decision criterion: Avoid repeated uncontrolled publication.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Recovery evidence
- Review action: Record original reason and corrected validation.
- Decision criterion: Require review before replay.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Live verification
- Review action: Test on disposable topics.
- Decision criterion: Keep status pending until broker test.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Malformed JSON | Not run | Pending |
| 02 Missing identifier | Not run | Pending |
| 03 Wrong identifier type | Not run | Pending |
| 04 Wrong numeric type | Not run | Pending |
| 05 Null numeric | Not run | Pending |
| 06 Non-object JSON | Not run | Pending |
| 07 UTF-8 payload | Not run | Pending |
| 08 Binary payload | Not run | Pending |
| 09 Source topic | Not run | Pending |
| 10 Rejection time | Not run | Pending |
| 11 Problem list | Not run | Pending |
| 12 Handler delivery | Not run | Pending |
| 13 Flush timeout | Not run | Pending |
| 14 Same topic | Not run | Pending |
| 15 Consumer subscription | Not run | Pending |
| 16 Offset order | Not run | Pending |
| 17 Payload privacy | Not run | Pending |
| 18 Quarantine retention | Not run | Pending |
| 19 Reprocessing | Not run | Pending |
| 20 Replay identity | Not run | Pending |
| 21 Authorization | Not run | Pending |
| 22 Loop prevention | Not run | Pending |
| 23 Recovery evidence | Not run | Pending |
| 24 Live verification | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
