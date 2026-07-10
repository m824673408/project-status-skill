# project-status-skill

Generate evidence-based, audit-grade `PROJECT_STATUS.md` reports for software projects.

## What it does

project-status-skill does not merely scan files. It evaluates:

- what is implemented,
- what was actually verified,
- how strong the evidence is,
- whether the evidence supports the exact claim,
- what remains unverified.

## V2 Dual-Axis Status Model (Major Upgrade)

V1 used a single status vocabulary ("Completed", "Partially completed", etc.) that frequently led to false conclusions: code existence was misinterpreted as feature completeness, historical artifacts were treated as current-version proof, and HTTP 200 was equated to business flow success.

V2 replaces the single status with two independent dimensions:

- **Implementation status**: NOT_FOUND, PARTIAL, IMPLEMENTED, UNKNOWN
- **Verification level**: V0 (unverified) through V5 (end-to-end verified), plus VF (failed)

A feature can only be marked as "Verified Completed" when all seven Verified Completion Gate conditions are satisfied.

## Evidence Model

Every conclusion cites evidence with:
- **Evidence level** (E0-E5): defines what the evidence can prove
- **Evidence recency** (CURRENT_PASS, HISTORICAL, UNKNOWN_TIME): ensures stale evidence is not treated as current

## Claim-Evidence Gate

Before writing any major conclusion, the agent must pass the claim-evidence gate: record the claim, the available evidence, whether it fully supports the claim, what is missing, and the restricted conclusion.

## Example Conclusions

### V1 level example (static files only)

```
Frontend implementation found.
No browser verification was performed.
```

### V3 level example (runtime verification)

```
The service started successfully and the health endpoint returned 200.
Business workflows were not verified.
```

### V5 level example (full end-to-end)

```
The current version completed the full generate-send-query-compare flow
and the result matched the predefined expectation.
```

## Files

- `SKILL.md` - Main skill instructions (V2)
- `references/EVIDENCE_LEVELS.md` - Evidence level definitions and downgrade rules
- `references/VERIFICATION_CONTRACTS.md` - Minimum verification requirements by feature type
- `references/INVALID_CONCLUSIONS.md` - Anti-pattern reference for common false conclusions
- `references/PROJECT_STATUS_TEMPLATE.md` - Report template with all required sections
- `adapters/AGENTS.md` - Codex-specific adapter
- `adapters/CLAUDE.md` - Claude Code-specific adapter
- `adapters/CODEWHALE.md` - Cursor-specific adapter
- `tests/` - Golden fixture regression tests (Fixture A-H)
