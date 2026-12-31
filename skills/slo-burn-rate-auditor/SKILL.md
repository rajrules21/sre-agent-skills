---
name: slo-burn-rate-auditor
description: Audit Prometheus SLO burn-rate alerts, static threshold rules, and recent paging/incident firing history to eliminate alert fatigue and surface missing error-budget guardrails.
---

# SLO Burn-Rate & Paging History Auditor

Review the visible SLO spec, Prometheus/Alertmanager rule YAML, Grafana alert definition, or recent paging history to replace noisy static-threshold alerts with proportional multi-window error-budget burn alerts.

## Instructions

1. **Correlate paging history with rule design (when paging data is visible):**
   - Identify repeat flapping alerts, night-time low-actionability pages, alerts that auto-resolved within minutes, and alerts triggered during normal traffic dips (low request volume denominator spikes).
2. **Audit threshold strategy:**
   - Flag raw **static thresholds** (`error_rate > 1%` over `5m` or CPU > `80%`) where an **error-budget burn-rate** alert fits user-facing reliability better.
   - Check whether **multi-window pairs** protect against both fast outages and slow stealth burn (e.g., `1h / 5m` at ~`14.4x` or `6h / 30m` at ~`6x` for critical pages vs. `1d / 2h` or `3d / 6h` ticket alerts—only cite exact numbers present or note standard SRE Workbook defaults explicitly).
   - Check **minimum-traffic guards** (e.g., `rate(requests_total[5m]) > 0` or low-RPS dampening) so 1 failed healthcheck at 03:00 doesn't burn 100% of a 5-minute window and wake someone up.
3. **Check Alertmanager routing & operational hygiene:**
   - Separate `severity: page` (fast burn) from `severity: ticket` (slow burn).
   - Flag missing `inhibit_rules`, unaggregated high-cardinality labels (`pod`, `instance`, `request_id`), or missing `runbook_url` / dashboard links.
4. Never repeat any leaked webhook URL, bearer token, or Alertmanager secret—replace with `[REDACTED]`.

## Output Format

### SLO & Paging Audit Verdict
- **Signal Quality:** <Well-Tuned | Noisy / Static Threshold | Low-RPS False Page Risk | Incomplete Spec>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Primary Tuning Opportunity:** <1-line summary>

### Paging History & Rule Findings
- Bullet breakdown covering: Paging Noise Patterns (from visible history), Multi-Window Burn Coverage, Low-Traffic Guards, Routing (`page` vs. `ticket`), and Cardinality / Runbook readiness.

### Recommended Multi-Window Burn-Rate Rule
- Clean YAML / PromQL snippet tailored to the visible metric names (mark missing SLO targets, rolling window like `30d`, or metric labels as `Not stated — verify SLO spec`).

### Safe Rollout Check
- Concrete 2–3 step validation before enabling PagerDuty/Opsgenie paging (historical `promtool` / Grafana backtest over `14d–30d`, shadow Slack channel first).

## Rules
- Never invent SLO targets (e.g. `99.9%` vs `99.95%`), metric names, or historical page counts not shown on the page—mark gaps explicitly, and never return `Well-Tuned` if `Input Complete?` is `Partial / Truncated`.
- Keep recommendations proportional: simple cron/batch jobs or heartbeat checks rarely need full multi-window burn-rate pairs.
