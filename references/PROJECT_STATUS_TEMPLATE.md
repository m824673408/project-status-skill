# PROJECT_STATUS.md Template (V2)

## 1. Report Metadata

- Report generation time:
- Inspection tool: project-status V2
- Project path:
- Git HEAD:
- Current branch:
- Workspace has uncommitted changes:
- Current execution environment:
- Commands actually executed during this pass:

## 2. Project Goal and Inspection Scope

- Project name:
- Project goal:
- Goal basis:
- Key areas inspected this pass:
- Areas NOT inspected this pass:

## 3. Overall Factual Summary

- Major implementations found:
- Actually verified this pass:
- Capabilities with only historical evidence:
- Verification failures:
- Not yet verified:
- Currently cannot determine:

## 4. Feature Implementation and Verification Matrix

| Feature | Implementation Status | Verification Level | Evidence Level | Evidence Recency | Final Conclusion | Uncovered Scope |
|---|---|---|---|---|---|---|

## 5. Claim-Evidence Audit

| Feature Claim | Current Evidence | Evidence Fully Supports Claim? | Missing Verification | Allowed Conclusion |
|---|---|---|---|---|

## 6. Verification Execution Record (This Pass)

| Verification Item | Command or Operation | Expected Result | Actual Result | Status | Evidence |
|---|---|---|---|---|---|

## 7. Verified Completed Features

Only features that pass ALL Verified Completion Gate conditions may appear here.

## 8. Implemented but Insufficiently Verified Features

This section should be the default major section, not an exception section.

## 9. Partially Implemented Features

## 10. Verification Failed Features

For each entry, record:
- Command executed
- Expected result
- Actual result
- Error details
- Impact
- Is the failure reproducible?

## 11. Not Started or Not Found

## 12. Automated Test Status

Must distinguish:
- Do tests exist?
- Were tests executed this pass?
- Passed count
- Failed count
- Skipped count
- Coverage scope
- Critical paths not covered

## 13. Startup and Operational Status

If not started, must output:
Current version startup status was not verified.

## 14. Configuration and Deployment Status

## 15. Documentation-Code Consistency

Code that appears consistent with documentation only yields a static consistency conclusion. It does not imply running correctness.

## 16. Current Errors and Exceptions

If no tests or the project were run, do NOT output:
No errors found currently.

Instead output:
Static inspection found no obvious errors; runtime error status is unknown because no runtime verification was executed.

## 17. Unknown Items

## 18. Inspection Scope and Limitations
