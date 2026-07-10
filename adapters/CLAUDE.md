# CLAUDE.md - Claude Code Adapter for project-status-skill V2

This adapter configures Claude Code (CLI) to use the project-status skill with V2 rigorous evidence and verification gating.

## V2 Rules for Claude Code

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

Claude Code runs in a terminal environment with full shell access. It can execute commands such as `rg`, `git`, `python`, `npm test`, and `curl` natively.

## Rendering Note

When rendering the PROJECT_STATUS.md, Claude Code should use Markdown tables, lists, and code blocks as specified in the template.
