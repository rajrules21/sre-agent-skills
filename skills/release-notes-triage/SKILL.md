---
name: release-notes-triage
description: Scan cloud, Kubernetes, Terraform, Docker, CI/CD, or runtime release notes and extract only breaking changes, deprecations, security fixes, and exact upgrade/migration commands.
---

# Release Notes Triage

Review the current release notes, changelog, GitHub release page, or upgrade guide and filter out minor cosmetic updates. Surface only what matters to an SRE/DevOps engineer operating production workloads.

## Instructions

1. Classify every important change into one of four buckets: **Breaking Changes**, **Deprecations / Removals**, **Security / CVE Fixes**, or **High-Value Operational Improvements**.
2. Flag exact version numbers, API versions, Helm chart values, provider attributes, CLI flags, or minimum dependency bumps.
3. Call out any changes that affect **Terraform state**, **Kubernetes manifests**, **Docker base images**, **IAM/RBAC permissions**, or **billing/quotas**.
4. Skip typo fixes, documentation tweaks, and minor UI polish unless they impact automation or workflows.
5. Do not invent commands or flags that aren't supported by the page—mark uncertain items as `Verify against docs`.

## Output Format

### Release Snapshot
- **Project / Tool:** <name>
- **Version:** <old → new, if shown>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Upgrade Risk:** <Low | Medium | High> — <1-line reason>

### Breaking Changes (Action Required)
- For each item: **What changed** → **Who is affected** → **Required fix / migration step**
- Write `None noted` if absent.

### Deprecations & Upcoming Removals
- **Item / API / Flag** — deprecated in `<ver>`, removed in `<ver>`, replacement: `<new>`

### Security & CVE Fixes
- CVE IDs (if listed), severity, affected components, and whether it requires rebuilding container images / updating an SBOM.

### Notable Operational Wins
- Up to 5 bullets covering performance, memory/CPU, observability, retries, or reliability improvements worth adopting.

### Quick Upgrade Checklist
- Step-by-step commands or checks (backup/plan, staging test, exact CLI/Helm/Terraform commands, rollback note).

## Rules
- Keep output crisp and scannable with tables or bullets; state clearly if `Input Complete?` is `Partial / Truncated`.
- Highlight any mention of `default behavior changed`, `removed`, `renamed`, `requires`, or `CVE` immediately near the top.
