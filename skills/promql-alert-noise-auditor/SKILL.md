---
name: promql-alert-noise-auditor
description: Review Prometheus/Alertmanager rules, PromQL expressions, or Grafana alert configs to catch alert-fatigue traps (missing `for:`, cause-based paging, high-cardinality labels, static thresholds) and return a cleaner rule.
---

# PromQL & Alert Noise Auditor

Evaluate the visible Prometheus alert rule YAML, PromQL query, Alertmanager config, or Grafana alerting rule to eliminate noisy pages, blind spots, and high-cardinality pitfalls.

## Instructions

1. Check **paging discipline (symptom vs. cause)**:
   - Flag alerts that page humans for non-actionable causes (e.g. single pod CPU > 80% when latency/errors are healthy) vs. **user-facing symptoms** (error rate, latency SLO burn, queue backlog, saturation about to exhaust).
2. Check **timing & flapping controls**:
   - Missing or too-short `for:` duration (causes flapping pages on 1-minute spikes)
   - Missing `keep_firing_for` or Alertmanager `group_by` / `inhibit_rules` hints
   - Dangerously large `range` windows vs. scrape interval mismatches (e.g. `rate(m[30s])` on a `30s` scrape)
3. Check **PromQL correctness & cardinality**:
   - Using `rate()` on gauges or `increase()` incorrectly
   - Missing division-by-zero protection (`> 0` or `clamp_min`)
   - High-cardinality labels (`pod`, `instance`, `request_id`, `user_id`) left unaggregated inside alert grouping
   - Missing `absent()` / dead-man-switch detection for critical exporters/services
4. Check **actionability annotations**:
   - Presence of `severity`, `service`/`team`, clear human `summary` with `{{ $value }}`, and a **`runbook_url`** link.

## Output Format

### Noise & Reliability Verdict
- **Alert Quality:** <Production-Ready | Noisy / Flappy | Blind Spot Risk | Broken Query>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Primary Issue:** <1-line summary>

### Findings
- Bullet list covering: Symptom vs. Cause, Flapping / `for:` Window, PromQL Correctness, Label Cardinality, and Actionability (runbook/severity/labels).

### Improved Alert Rule Rewrite
- Clean Prometheus/YAML rewrite with safer `expr`, explicit `for:`, `labels`, and actionable `annotations` (`summary`, `description`, `runbook_url` placeholder).

### Quick Validation Notes
- What to test before paging on-call (e.g. `promtool check rules`, run query over the past 14–30 days to count historical fires, route to Slack warning first before PagerDuty).

## Rules
- Never fabricate metric names or label keys that aren't in the rule—flag missing labels clearly as `Verify metric schema`, and withhold `Production-Ready` if `Input Complete?` is `Partial / Truncated`.
- Keep SLO burn-rate suggestions practical and proportional (don't force multi-window burn-rate alerts onto simple cron/heartbeat checks).
