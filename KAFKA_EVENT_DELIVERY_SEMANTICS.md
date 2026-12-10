# Kafka event delivery semantics

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `streaming/producer.py`
- `streaming/consumer.py`
- `streaming/sinks.py`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Broker
- Review action: Check configured bootstrap servers.
- Decision criterion: Verify connectivity in test environment.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Main topic
- Review action: Inspect kafka.topic.
- Decision criterion: Confirm producer and consumer agree.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. Reject topic
- Review action: Inspect kafka.dlq_topic.
- Decision criterion: Require distinct topic names.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Consumer group
- Review action: Inspect configured consumer_group.
- Decision criterion: Use isolated test group.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Auto commit
- Review action: Inspect enable.auto.commit setting.
- Decision criterion: Confirm explicit commit behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Batch size
- Review action: Review run batch_size parameter.
- Decision criterion: Measure representative batch load.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Poll timeout
- Review action: Inspect consume timeout.
- Decision criterion: Avoid treating empty poll as failure.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. JSON decode
- Review action: Send malformed bytes to pure processing test.
- Decision criterion: Confirm rejection accounting.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Event validation
- Review action: Inspect validate_event output.
- Decision criterion: Record validation reasons.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Valid event
- Review action: Use known valid fixture.
- Decision criterion: Confirm sink receives it.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Mixed batch
- Review action: Combine good and bad fixtures.
- Decision criterion: Reconcile written and rejected counts.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. DLQ flush
- Review action: Inspect flush_dlq before commit.
- Decision criterion: Confirm failed delivery prevents commit.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Sink failure
- Review action: Inject controlled sink exception.
- Decision criterion: Confirm offsets are not committed.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Commit failure
- Review action: Simulate commit exception in test.
- Decision criterion: Document possible duplicate delivery.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. At-least-once
- Review action: Review replay behavior after failure.
- Decision criterion: Do not promise exactly-once.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Restart
- Review action: Restart isolated consumer after processed batch.
- Decision criterion: Record offset behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Ordering
- Review action: Inspect behavior across multiple partitions.
- Decision criterion: Do not assume global ordering.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Duplicates
- Review action: Replay known event key.
- Decision criterion: Check chosen sink behavior.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. JSONL sink
- Review action: Inspect appended output.
- Decision criterion: Check record count and provenance.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. DuckDB sink
- Review action: Inspect local stored rows.
- Decision criterion: Check key behavior and transaction handling.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Snowflake sink
- Review action: Use approved test credentials only.
- Decision criterion: Verify write and cleanup separately.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Graceful close
- Review action: Inspect finally block.
- Decision criterion: Confirm consumer closes on failure.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Metrics
- Review action: Record batch counters and failures.
- Decision criterion: Separate broker throughput from analytics.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Live acceptance
- Review action: Run controlled broker experiment.
- Decision criterion: Mark pending until executed.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Broker | Not run | Pending |
| 02 Main topic | Not run | Pending |
| 03 Reject topic | Not run | Pending |
| 04 Consumer group | Not run | Pending |
| 05 Auto commit | Not run | Pending |
| 06 Batch size | Not run | Pending |
| 07 Poll timeout | Not run | Pending |
| 08 JSON decode | Not run | Pending |
| 09 Event validation | Not run | Pending |
| 10 Valid event | Not run | Pending |
| 11 Mixed batch | Not run | Pending |
| 12 DLQ flush | Not run | Pending |
| 13 Sink failure | Not run | Pending |
| 14 Commit failure | Not run | Pending |
| 15 At-least-once | Not run | Pending |
| 16 Restart | Not run | Pending |
| 17 Ordering | Not run | Pending |
| 18 Duplicates | Not run | Pending |
| 19 JSONL sink | Not run | Pending |
| 20 DuckDB sink | Not run | Pending |
| 21 Snowflake sink | Not run | Pending |
| 22 Graceful close | Not run | Pending |
| 23 Metrics | Not run | Pending |
| 24 Live acceptance | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
