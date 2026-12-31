---
name: cicd-job-failure-diagnoser
description: Inspect a failing GitHub Actions, Azure DevOps, GitLab CI, or Jenkins job log page and pinpoint the first real root error, failure category, likely cause, and exact fix.
---

# CI/CD Job Failure Diagnoser

Analyze the visible CI/CD build or deployment log page and skip cascading noise at the bottom of the log. Find the **first real error** that caused the pipeline to fail.

## Instructions

1. Scan from the top of the failure sequence downward—distinguish the **triggering root error** from follow-up cleanup errors or exit code `1` wrappers.
2. Classify the failure into one primary category:
   - `Auth / Permissions / Secret`
   - `Network / DNS / Proxy / Rate Limit`
   - `Quota / Disk / Memory (OOM)`
   - `Dependency / Version Mismatch`
   - `Config / Syntax / Schema`
   - `Test / Lint / Security Gate`
   - `Infra / Cloud State Lock`
3. Check for classic CI/CD traps: expired tokens/OIDC misconfig, missing env vars, Docker Hub rate limits, Terraform state locks, runner disk full, CRLF/path issues, or flaky upstream APIs.
4. Provide the smallest, safest fix—plus how to verify locally before re-running the whole pipeline.
5. Never print or repeat any secret values if a token accidentally appears in the log—replace with `[REDACTED]` and flag it urgently as a secret leak.

## Output Format

### Failure Snapshot
- **Pipeline / Step:** <job or step name>
- **Category:** <primary failure bucket>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Transient / Flaky?:** <Likely Transient (safe to retry) | Deterministic (code/config fix needed)>

### First Real Error
```text
<exact triggering error lines, redacted if any secret appears>
```

### Root Cause Explanation
- 2–3 crisp sentences explaining *why* it failed (not just restating the error).

### Exact Fix
- Concrete code, YAML, CLI, or permission change needed.

### Local Verification / Retry Check
- Quick command or check to confirm the fix before pushing again.

## Rules
- Flag any accidentally exposed credentials/tokens immediately at the top with a **rotation warning**.
- If `Input Complete?` is `Partial / Truncated` or the log is folded, state clearly which section needs to be expanded before declaring a deterministic root cause.
