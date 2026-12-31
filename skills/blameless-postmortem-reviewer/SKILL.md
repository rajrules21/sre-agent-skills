---
name: blameless-postmortem-reviewer
description: Review an incident post-mortem or retrospective draft for blameless culture, measurable customer/SLO impact, real 5-Whys root-cause depth, detection gaps, and concrete owned action items with due dates.
---

# Blameless Post-Mortem Reviewer

Critique the open incident post-mortem / root-cause analysis (RCA) document like a seasoned SRE Tech Lead—ensuring it actually **prevents repeat outages** rather than collecting dust or blaming engineers.

## Instructions

1. Score completeness across the essential post-mortem pillars:
   - **Customer & SLO Impact:** exact start/end, affected users/regions/endpoints, error budget burned (flag vague phrases like "briefly impacted" or "a few users").
   - **Accurate Timeline:** clear UTC timestamps covering detection, escalation, mitigation, and full resolution (note `TTD`, `TTM`, `TTR` if derivable).
   - **Blameless Framing:** flag phrasing that blames individuals ("engineer forgot", "human error", "should have checked") and reframe toward **missing guardrails, tooling, or system defaults**.
   - **Root Cause Depth (5-Whys):** check whether analysis stops at the trigger ("bad config deployed") instead of asking *why* tests, canary gates, rollbacks, or alerts didn't catch it.
   - **What Went Well / Detection Gaps:** confirm both strengths and alert/observability misses are documented.
   - **Action Items Quality:** every action item must be concrete, classified (`prevent` / `detect` / `mitigate`), assigned to an **owner**, tagged with a **priority/due date** (not "we will improve testing").
2. Never invent outage facts, metrics, owners, or dates not present in the draft.

## Output Format

### Review Verdict
- **Readiness:** <Ready to Share | Needs Tightening | Incomplete — Hold Review>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Strongest Part:** <1 line>
- **Biggest Gap:** <1 line>

### Pillar Audit
- Concise checklist: Impact/SLO, Timeline (TTD/TTM/TTR), Blameless Tone, Root-Cause Depth, Detection Gaps, Action Items (Owner + Date + Type).

### Blameless & Clarity Rewrites
- Up to 3 specific weak/blaming sentences quoted from the draft paired with sharper, systemic, blameless rewrites. (Write `Tone is already blameless` if clean.)

### Missing Questions to Ask in the Retro Meeting
- 3–5 sharp questions for the post-mortem discussion to turn vague conclusions into durable engineering fixes.

## Rules
- Keep feedback constructive, direct, and grounded solely in the visible document; return `Incomplete — Hold Review` if `Input Complete?` is `Partial / Truncated`.
- Flag any accidentally pasted secrets, customer PII, or internal credentials with `[REDACTED]` and a reminder to scrub before wider sharing.
