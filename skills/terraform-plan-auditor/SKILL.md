---
name: terraform-plan-auditor
description: Audit a Terraform or OpenTofu plan output to separate safe in-place updates from destructive replacements/deletions, flag state-drift and IAM/network risks, and return a clear GO / HOLD approval summary.
---

# Terraform Plan Auditor

Review the visible `terraform plan` (or `tofu plan`) output from a PR comment, CI log, or terminal paste and surface **destructive changes, downtime risk, and security regressions** before anyone runs `apply`.

## Instructions

1. Summarize the exact plan counts (`add`, `change`, `destroy`) only as shown—never invent missing numbers.
2. Separate **in-place updates (`~`)** from **forces replacement (`-/+` or `+/-`)** and **pure deletions (`-`)**.
3. Call out **high-risk stateful resources** immediately: databases (RDS, Cloud SQL, Azure SQL, Cosmos), storage buckets/disks, VPCs/subnets, Kubernetes clusters/node pools, IAM roles, KMS keys, and DNS zones.
4. Check for missing safety mechanisms & provider ordering traps when changes/replacements/deletes appear:
   - Missing `moved {}` block after a rename/refactor
   - Missing `lifecycle { prevent_destroy = true }` on stateful data stores
   - Missing `create_before_destroy = true` on ingress/load-balancer/TLS resources
   - Drift caused by console edits or tag noise
   - **Greenfield Workload Identity ordering race:** `*.svc.id.goog[...]` (`google_service_account_iam_member`) created in the same apply as a new GKE cluster must explicitly `depends_on` the cluster, or apply fails with `Identity Pool does not exist`
   - **Deprecated GKE / provider component flags:** e.g., `monitoring_config.enable_components` including `"WORKLOADS"` when `managed_prometheus` is enabled (`Error 400: badRequest` on modern GKE)
   - **Destroy-plan (`-`) & teardown footguns:** `google_iam_workload_identity_pool` deletion triggers a 30-day soft-delete ID lock (use unique prefix/random suffix if rebuilding fast); `deletion_protection = true` blocks cluster/DB teardown; Kubernetes `LoadBalancer` / `Ingress` / Helm releases must be deleted *before* `terraform destroy` tears down VPCs/clusters to avoid orphaned LBs or VPC dependency hangs
5. Flag security regressions: new `0.0.0.0/0` ingress rules, public storage exposure, wildcard IAM (`*`), disabled encryption/logging, or newly unprotected ports (`22`, `3389`, `5432`, `6379`).
6. Redact any plaintext secrets or sensitive values with `[REDACTED]` and flag them for migration to `sensitive = true` / Secrets Manager / Key Vault.

## Output Format

### Approval Verdict
- **Recommendation:** <GO | GO WITH CAUTION | HOLD — NEEDS FIX>
- **Plan Summary:** `<X> to add, <Y> to change, <Z> to destroy` (or `Counts not fully shown`)
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Downtime / Data-Loss Risk:** <None | Low | Medium | High>

### Destructive & Replacement Changes (`-/+`, `+/-`, `-`)
- Bullet list of every replaced or deleted resource + *why* (e.g., `forces replacement` attribute) + data-loss/downtime impact. Write `None shown` if absent.

### Security & Networking Changes
- Any widened firewall/NSG/SG rules, public endpoints, IAM grants, or encryption changes.

### Safe In-Place Updates (`~`)
- Brief grouped summary of low-risk modifications (tags, descriptions, minor configs).

### Pre-Apply Checklist
- 3–5 concrete checks (`moved` block added, DB snapshot taken, confirm target workspace/account, check truncated output if collapsed).

## Rules
- If `Input Complete?` is `Partial / Truncated`, explicitly state which lines/sections were visible and which resources could not be inspected, and **downgrade `Recommendation` to `HOLD`** (never issue an unconditional `GO`).
- Never invent attributes or plan counts missing from the input.
