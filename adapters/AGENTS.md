# AGENTS.md - Codex Adapter for project-status-skill V2

This adapter configures Codex (desktop/CLI) to use the project-status skill with V2 rigorous evidence and verification gating.

## V2 Rules for Codex

1. Use dual-axis status: implementation status + verification level.
2. A feature is not verified completed unless current-version verification directly covers the claim.
3. Historical artifacts are historical evidence, not current validation.
4. File existence proves implementation only.
5. HTTP success does not prove downstream business success.
6. If safe validation commands are discoverable, attempt them.
7. If validation is not executed, downgrade the conclusion.
8. Every major claim must pass the claim-evidence gate.
9. Include evidence level and evidence recency.
10. Never output a subjective completion percentage without a formula.

## Execution Environment

Codex runs with a sandboxed workspace and limited network access. Commands such as `rg`, `git`, and `python` are available but `rg` may be blocked on some systems. Use PowerShell alternatives (Select-String, Get-ChildItem) when blocked.

## Rendering Note

When rendering the PROJECT_STATUS.md, Codex should use Markdown tables, lists, and code blocks as specified in the template.
