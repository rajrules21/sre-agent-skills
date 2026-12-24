# Example: `incident-outage-digest`

> **Note:** Illustrative sample demonstrating the exact output format of [`skills/incident-outage-digest/SKILL.md`](../skills/incident-outage-digest/SKILL.md) on an anonymized, realistic DNS/ingress outage notice.

## Sample Input (Noisy Status Page Excerpt)

```text
Status Update - Managed Ingress & DNS (eu-west-1 / centralindia)
We are aware that some valued customers may currently be experiencing intermittent
connection issues. Our engineering teams are working hard to restore normal service
as soon as possible and sincerely apologize for the disruption.

Dec 18, 10:42 UTC - Resolved: Traffic has fully stabilized after rolling back
edge-config v4.18.2 to v4.18.1 and draining affected Envoy pods.
Dec 18, 10:15 UTC - Monitoring: Rollback is complete in eu-west-1; centralindia
at 80% healthy. Customers with aggressively cached negative DNS responses may need
to flush local resolvers.
Dec 18, 09:48 UTC - Identified: A malformed wildcard TLS/DNS health-check selector
in edge-config v4.18.2 caused control-plane nodes to mark healthy regional backends
unhealthy, returning HTTP 503.
Dec 18, 09:30 UTC - Investigating: Elevated 503 error rates reported on public HTTPS
endpoints across eu-west-1 and centralindia. Internal VPC/private endpoints are unaffected.
```

## Skill Output

### Summary
- **Service / Provider:** Managed Ingress & DNS
- **Status:** Resolved
- **Severity / Scope:** Public HTTPS endpoints in `eu-west-1` and `centralindia` (internal VPC/private endpoints unaffected)
- **Duration:** `2026-12-18 09:30 UTC` → `10:42 UTC` (`1h 12m`; `15:00` → `16:12 IST`)

### Customer Impact
- Intermittent `HTTP 503` responses on public HTTPS routes in `eu-west-1` and `centralindia`.
- Internal VPC and private-link traffic stayed healthy throughout.

### Timeline (UTC)
- `2026-12-18 09:30 UTC` (`15:00 IST`) — Investigating elevated `503` errors on public HTTPS endpoints.
- `2026-12-18 09:48 UTC` (`15:18 IST`) — Identified malformed wildcard TLS/DNS health-check selector in `edge-config v4.18.2`.
- `2026-12-18 10:15 UTC` (`15:45 IST`) — Rollback complete in `eu-west-1`; `centralindia` at 80% healthy; monitoring.
- `2026-12-18 10:42 UTC` (`16:12 IST`) — Fully resolved after draining affected Envoy pods.

### Root Cause
- A malformed wildcard TLS/DNS health-check selector introduced in `edge-config v4.18.2` caused control-plane nodes to mark healthy regional backends as unhealthy, resulting in `503` responses.

### Fix & Immediate Workaround
- **Provider fix:** Rolled back `edge-config v4.18.2` → `v4.18.1` and drained affected Envoy pods.
- **Action needed from us:** Flush local DNS resolvers if clients cached negative DNS responses during the window; otherwise `None required`.

### SRE Takeaways (Prevention)
- Add canary/staged rollout gates for ingress control-plane config changes (one region/cell before global push).
- Include health-check selector validation tests in pre-deploy CI to prevent false-negative backend evictions.
- Keep DNS negative-cache TTL (`SOA minimum`) short enough to speed recovery after transient outages.
- Separate public ingress SLO alerts from private/internal endpoints so blast radius is obvious within minutes.
