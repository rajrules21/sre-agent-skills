---
name: incident-outage-digest
description: Distill any status page, incident update, or engineering post-mortem into a crisp SRE summary with impact, timeline, root cause, fix/workaround, and preventive takeaways.
---

# Incident & Outage Digest

Analyze the current status page, incident report, or post-mortem and produce a concise, structured SRE briefing. Ignore marketing fluff and repetitive apology boilerplate.

## Instructions

1. Extract only concrete facts present on the page. If a detail is not stated yet (for example, an active incident with no published root cause), explicitly write `Not yet disclosed`.
2. Convert timestamps to **UTC** and, when helpful, include **IST (UTC+5:30)** in parentheses.
3. Highlight any customer-facing workarounds, affected regions/SKUs, or required client-side actions (DNS flush, SDK upgrade, firewall IP change, failover).
4. Keep the total summary scannable—aim for under 300 words unless the post-mortem is unusually detailed.

## Output Format

### Summary
- **Service / Provider:** <name>
- **Status:** <Investigating | Identified | Monitoring | Resolved | Scheduled>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Severity / Scope:** <regions, tiers, APIs, or components affected>
- **Duration:** <start → end, plus total time if known>

### Customer Impact
- Bullet list of what broke (error codes, latency, failed deploys, degraded features) and what stayed healthy.

### Timeline (UTC)
- `YYYY-MM-DD HH:MM UTC` — key event or milestone (keep to the 4–7 most important updates)

### Root Cause
- Concise technical explanation of what triggered the failure and why safeguards did not catch it.

### Fix & Immediate Workaround
- **Provider fix:** <what was patched/rolled back>
- **Action needed from us:** <config change, retry, region switch, or `None required`>

### SRE Takeaways (Prevention)
- 2–4 actionable lessons (alerting gap, circuit breaker, multi-region failover, quota check, dependency pinning, rollback drill).

## Rules
- Never fabricate error codes, metrics, or root causes missing from the page; mark unprinted history as `Not yet disclosed` when `Input Complete?` is `Partial / Truncated`.
- Call out clearly if the incident is a recurring pattern or involves an upstream third-party outage.
