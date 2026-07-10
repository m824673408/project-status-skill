# Evidence Levels

## Overview

Every conclusion in a status report must cite evidence and state its level.
Evidence level defines what a piece of evidence can and cannot prove.

## Evidence Level Definitions

| Level | Type | What It Proves |
|---|---|---|
| E0 | No evidence | Cannot support any conclusion |
| E1 | File, code, function, or config exists | Only proves implementation exists |
| E2 | Historical logs, historical output, old screenshots | Only proves a past version may have executed |
| E3 | Current-pass command or API result | Proves the operation succeeded for the current version |
| E4 | Current-pass automated test results | Proves test-covered paths pass |
| E5 | Current-pass end-to-end verification | Proves the complete real-world flow works in a specified environment |

## Evidence Recency

Every evidence claim must be tagged with one recency attribute:

| Attribute | Meaning |
|---|---|
| CURRENT_PASS | Produced during this inspection pass |
| HISTORICAL | Existed before this pass |
| UNKNOWN_TIME | Cannot determine when it was produced |

### Recency Rules

1. HISTORICAL evidence alone cannot support "the current version works."
2. UNKNOWN_TIME evidence is treated as historical by default.
3. If the workspace has uncommitted changes, historical evidence cannot prove the current workspace version works.

## Evidence Scope Rule

Evidence must support the exact scope of the claim.

### Incorrect

> Evidence: frontend/index.html exists
> Conclusion: Frontend interaction is complete

### Correct

> Evidence: frontend/index.html exists
> Conclusion: Frontend static implementation exists; browser interaction was not verified

## Evidence Downgrade Rules

| Condition | Downgraded To |
|---|---|
| No current-pass runtime verification exists | Maximum verification level is V2 |
| Only static inspection exists | Maximum verification level is V1 |
| Historical artifacts exist but workspace differs | Treat as non-current evidence |
| Test or runtime verification fails | Use VF (Verification Failed) |
| Evidence supports only one layer of a multi-layer claim | Restrict conclusion to that layer |
