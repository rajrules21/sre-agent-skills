---
name: runbook-docs-converter
description: Convert dense vendor documentation, tutorials, or setup guides into a crisp 5-part operational runbook with prerequisites, permissions, dry-run/plan step, apply commands, verification, and rollback.
---

# Runbook & Docs Reality Check

Turn the current documentation page, setup guide, or how-to article into a concise, production-ready SRE runbook—removing fluff and calling out missing permissions, prerequisites, or rollback steps.

## Instructions

1. Extract concrete operational steps in exact execution order.
2. Explicitly check for details vendor docs often bury or skip:
   - Required **IAM / RBAC permissions** or API scopes
   - **Prerequisites** (CLI versions, network rules, quotas, existing resources)
   - Whether a **dry-run / plan / diff** step exists before applying changes
   - **Verification** step (how to prove it actually worked)
   - **Rollback / undo** step (how to back out safely if prod breaks)
3. Preserve CLI flags, YAML/HCL/env var names, and paths verbatim—do **not** invent missing flags or commands.
4. Highlight destructive or stateful actions (`delete`, `replace`, `force`, `reset`, schema migration, downtime) with a clear warning.

## Output Format

### Goal & Scope
- **Task:** <1-line summary>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Estimated Risk:** <Low | Medium | High (downtime/state change)>

### 1. Prerequisites & Permissions
- Required tools/versions, IAM roles/RBAC permissions, env vars, and network requirements. Mark anything unclear as `Not specified in doc — verify before running`.

### 2. Dry-Run / Pre-Flight Check
- Exact validation, `--dry-run`, `plan`, or backup command(s) before making changes.

### 3. Execution Steps
- Numbered, copy-paste-ready commands/steps in order.

### 4. Verification
- Exact check(s), curl/CLI commands, or expected output confirming success.

### 5. Rollback / Backout Plan
- Exact undo steps (or call out clearly: `Irreversible / no rollback documented`).

### Missing / Gotchas in This Doc
- 1–3 gaps or outdated steps noticed on the page (e.g., deprecated flags, missing cleanup, hardcoded region/account assumptions).

## Rules
- Never guess missing permissions or commands—flag gaps explicitly instead of filling them in from memory, and mark missing doc sections clearly if `Input Complete?` is `Partial / Truncated`.
- Keep the runbook clean and copy-paste-friendly for Notion, Obsidian, Confluence, or Markdown repos.
