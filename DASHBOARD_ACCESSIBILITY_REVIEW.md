# Dashboard accessibility review

**AtmoSync — engineering review and verification reference**

## Scope and evidence status

This document is based on the supplied Control Center No Branding project archive. It is a review procedure, not a report of newly completed implementation or tests.

The checks below are proposed acceptance activities. Record observed outcomes only after executing them in an appropriate environment.

### Source locations

- `app/design.py`
- `app/streamlit_app.py`
- `app/views`
- `.streamlit/config.toml`

## Review procedure

Use a separate working copy for destructive or synthetic test cases. Preserve the original sample files and keep external notification delivery disabled unless explicitly authorized.

### 01. Theme
- Review action: Inspect configured foreground and background.
- Decision criterion: Check contrast manually.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 02. Risk colors
- Review action: Review critical high medium low styles.
- Decision criterion: Require text labels alongside color.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 03. KPI labels
- Review action: Check labels and units.
- Decision criterion: Avoid unexplained numbers.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 04. Sidebar
- Review action: Inspect navigation names.
- Decision criterion: Check consistent terminology.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 05. Keyboard
- Review action: Navigate sidebar using keyboard.
- Decision criterion: Record inaccessible controls.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 06. Focus
- Review action: Check visible focus indicator.
- Decision criterion: Flag missing indication.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 07. Select boxes
- Review action: Review descriptive labels.
- Decision criterion: Avoid ambiguous choices.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 08. Radio groups
- Review action: Check scenario labels.
- Decision criterion: Explain differences without color.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 09. Charts
- Review action: Check axes and units.
- Decision criterion: Require readable labels.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 10. Tooltips
- Review action: Inspect hover details.
- Decision criterion: Avoid relying solely on hover.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 11. Tables
- Review action: Check column names and horizontal scrolling.
- Decision criterion: Provide readable summary.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 12. Expandable details
- Review action: Verify critical data not hidden by default.
- Decision criterion: Keep essential decisions visible.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 13. Font size
- Review action: Test browser zoom at 125 percent.
- Decision criterion: Check clipping.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 14. Small window
- Review action: Test reduced viewport.
- Decision criterion: Check layout wrapping.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 15. Large monitor
- Review action: Test wide viewport.
- Decision criterion: Avoid excessive line lengths.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 16. Animation
- Review action: Inspect logistics motion.
- Decision criterion: Propose reduced-motion option if absent.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 17. Loading
- Review action: Check spinner and status text.
- Decision criterion: Explain long computation.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 18. Empty data
- Review action: Test controlled empty fixture.
- Decision criterion: Require clear message.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 19. Error state
- Review action: Review user-visible exception output.
- Decision criterion: Avoid exposing secrets.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 20. Download controls
- Review action: Check descriptive report labels.
- Decision criterion: Distinguish PDF and CSV.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 21. Provenance
- Review action: Check simulation disclosure remains visible.
- Decision criterion: Avoid misleading live status.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 22. Screen reader
- Review action: Test with available assistive technology.
- Decision criterion: Record actual findings.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 23. Consistency
- Review action: Compare across 13 views.
- Decision criterion: Prioritize common patterns.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

### 24. Acceptance
- Review action: Record screenshots and issues.
- Decision criterion: Do not claim accessibility certification.
- Evidence to capture: observed result, relevant configuration or fixture, and any discrepancy.

## Recording results

| Check | Status | Evidence / issue reference |
| --- | --- | --- |
| 01 Theme | Not run | Pending |
| 02 Risk colors | Not run | Pending |
| 03 KPI labels | Not run | Pending |
| 04 Sidebar | Not run | Pending |
| 05 Keyboard | Not run | Pending |
| 06 Focus | Not run | Pending |
| 07 Select boxes | Not run | Pending |
| 08 Radio groups | Not run | Pending |
| 09 Charts | Not run | Pending |
| 10 Tooltips | Not run | Pending |
| 11 Tables | Not run | Pending |
| 12 Expandable details | Not run | Pending |
| 13 Font size | Not run | Pending |
| 14 Small window | Not run | Pending |
| 15 Large monitor | Not run | Pending |
| 16 Animation | Not run | Pending |
| 17 Loading | Not run | Pending |
| 18 Empty data | Not run | Pending |
| 19 Error state | Not run | Pending |
| 20 Download controls | Not run | Pending |
| 21 Provenance | Not run | Pending |
| 22 Screen reader | Not run | Pending |
| 23 Consistency | Not run | Pending |
| 24 Acceptance | Not run | Pending |

## Completion conditions

- Record the exact project revision and environment used.
- Resolve or explicitly document failed and skipped checks.
- Preserve simulated-data and heuristic-model disclosures where applicable.
- Obtain review before treating this procedure as an operational acceptance decision.
