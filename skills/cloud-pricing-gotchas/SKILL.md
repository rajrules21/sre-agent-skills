---
name: cloud-pricing-gotchas
description: Read AWS, Azure, or GCP pricing pages and expose hidden FinOps cost traps including egress fees, NAT/data processing charges, idle resources, minimum commitments, and cheaper alternatives.
---

# Cloud Pricing & FinOps Gotcha Checker

Analyze the current cloud service pricing page (AWS, Azure, GCP, Cloudflare, etc.) and translate marketing pricing tables into what an SRE/DevOps team will actually pay on a real bill.

## Instructions

1. Extract the **headline pricing** (per hour, GB, request, or vCPU) clearly—noting the region if displayed (flag US-only pricing vs. India/global regions if relevant).
2. Actively hunt for **non-obvious / hidden charges** commonly buried in footnotes:
   - Data egress / inter-AZ / cross-region transfer fees
   - NAT Gateway / Private Endpoint / Load Balancer per-GB data processing fees
   - Idle hourly charges (public IPs, disks/snapshots, control plane fees, provisioned capacity)
   - Minimum instance/storage/retention billing durations
   - API request/operation fees, logging ingestion, and KMS/secret rotation costs
3. Identify any **Free Tier limits** and exact cliff edges where billing jumps sharply.
4. Suggest 1–3 realistic cost-control levers (spot/preemptible, scale-to-zero, ARM/Graviton/Cobalt, lifecycle policies, savings plans, or cheaper equivalent services).

## Output Format

### Headline Price Summary
- **Service & Region:** <service name + region shown>
- **Billing Model:** <per-hour | per-request | per-GB | flat tier>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Free Tier:** <limits, or `None listed`>

### Hidden Cost Traps to Watch
- Bullet list of egress, inter-AZ, idle, minimum-tier, API, or logging charges mentioned on the page (or standard traps to double-check, clearly labeled as `Check separately` if absent from the page).

### Rough Monthly Scenario (If Numbers Available)
- Quick back-of-the-envelope estimate for a **small/dev workload** vs. **steady production workload** using only numbers shown on the page.

### Cost-Optimization Levers
- 2–4 actionable ways to avoid bill shock (auto-shutdown, lifecycle rules, right-sizing, VPC endpoints, reservation options).

## Rules
- Never fabricate rates or regional prices that are not on the page; note clearly if `Input Complete?` is `Partial / Truncated` (for example collapsed footnote pricing).
- Highlight the single biggest potential surprise on the bill in **bold**.
