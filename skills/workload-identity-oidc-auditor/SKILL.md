---
name: workload-identity-oidc-auditor
description: Audit keyless CI/CD OIDC federation (GitHub Actions to GCP WIF, AWS IAM OIDC, Azure Federated Credentials) and Kubernetes Workload Identity bindings for missing ref/environment conditions, pool creation races, and blast radius.
---

# Workload Identity & OIDC Federation Auditor

Inspect Terraform/Bicep/YAML or IAM CLI outputs for **keyless CI/CD authentication (OIDC)** and **Kubernetes Pod Workload Identity** (`svc.id.goog`, IRSA, AKS Workload Identity) to close branch/fork impersonation holes and prevent greenfield provisioning races.

## Instructions

1. Audit **CI/CD OIDC trust policies (GitHub Actions / GitLab CI)**:
   - **Never allow org-wide or repo-wide-without-ref trust**: flag `attribute_condition` (GCP), `StringLike` `sub` (AWS), or `subject` (Azure) that checks only `repository_owner` or `assertion.repository == 'org/repo'` without pinning branch (`assertion.ref == 'refs/heads/main'`), tag, or protected GitHub `environment`.
   - Flag matching `pull_request` / `workflow_dispatch` actors from untrusted branches that can mint deploy credentials.
   - Recommend checking `assertion.repository_owner_id` / immutable IDs alongside `repository` to protect against repo rename/transfer hijacking where supported.
2. Check **deploy Service Account / Role blast radius**:
   - Prefer **resource-scoped** IAM bindings (specific Artifact Registry repo, S3 bucket, GKE cluster/namespace) over project/account-wide `roles/container.developer` or `roles/artifactregistry.writer`.
   - Separate **plan/CI read-only** identities from **production apply/deploy** identities.
3. Audit **Kubernetes Pod Workload Identity (`KSA -> GSA / IAM Role`)**:
   - Verify exact `namespace/serviceaccount` scoping (`project_id.svc.id.goog[namespace/ksa]`) and matching Kubernetes annotation (`iam.gke.io/role-arn` or `iam.gke.io/gcp-service-account`).
   - Flag **greenfield pool ordering races**: creating `project_id.svc.id.goog[...]` IAM bindings in the same Terraform apply as a new GKE cluster fails with `Error 400: Identity Pool does not exist` unless the IAM resource explicitly has `depends_on` on the GKE cluster (`workload_identity_config`).
   - Confirm node pool enforces `GKE_METADATA` (to block pods from calling Compute Engine default SA metadata).
4. Flag **lifecycle & soft-delete traps**:
   - Warn that deleting a GCP `google_iam_workload_identity_pool` puts its ID in a **30-day soft-delete lock** (blocking immediate rebuilds under the same ID).

## Output Format

### Federation Risk Verdict
- **Overall Risk:** <Low | Medium | High | Critical>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Keyless Status:** <No static JSON keys | Static secrets/keys detected>

### OIDC Trust & Impersonation Findings
- Exact `attribute_condition` / trust policy gaps (missing branch/env pinning, broad `principalSet`) + copy-paste fixed HCL/JSON snippet.

### Pod Workload Identity & Provisioning Checks
- KSA-to-cloud-role mapping, `depends_on` race check for `svc.id.goog`, node `GKE_METADATA` check, and 30-day pool soft-delete warning.

### Verification Steps
- Commands/checks to verify active token exchange and least-privilege roles after apply.

## Rules
- Redact any leaked tokens, private keys, or full project secrets immediately with `[REDACTED]`.
- If `Input Complete?` is `Partial / Truncated`, never issue a `Low` verdict without listing the unshown IAM bindings or trust conditions.
- Never recommend switching back to long-lived JSON/IAM access keys as a workaround.
