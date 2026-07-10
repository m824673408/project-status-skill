# CODEWHALE.md - Cursor Adapter for project-status-skill V2

This adapter configures Cursor (IDE agent) to use the project-status skill with V2 rigorous evidence and verification gating.

## V2 Rules for Cursor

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

Cursor runs inside VS Code with access to the integrated terminal. It can execute shell commands, run tests, and inspect files through the IDE.

## Rendering Note

When rendering the PROJECT_STATUS.md, Cursor should use Markdown tables, lists, and code blocks as specified in the template.
