---
name: iam-policy-least-privilege
description: Audit AWS IAM policies, Azure RBAC role definitions, or GCP IAM bindings for wildcards, long-lived static keys, privilege-escalation paths, and missing conditions — returning a scoped least-privilege version.
---

# IAM Policy & Least-Privilege Auditor

Review the visible cloud identity/permission policy (AWS IAM JSON, Azure RBAC role/assignment, GCP IAM policy binding, or Kubernetes RBAC YAML) and identify over-permissioned grants and privilege-escalation risks.

## Instructions

1. Flag **wildcard dangers** immediately: `Action: "*"`, `Resource: "*"`, service wildcards (`s3:*`, `ec2:*`, `iam:*`), Azure `Owner`/`Contributor`/`User Access Administrator` at subscription/MG scope, GCP `roles/owner`/`roles/editor`, or K8s `cluster-admin` / `*` verbs.
2. Detect **common privilege-escalation combinations** when visible:
   - AWS: `iam:PassRole` + compute/lambda create, `iam:CreatePolicyVersion`, `iam:PutUserPolicy`, `sts:AssumeRole` with wildcard principal
   - Azure: `Microsoft.Authorization/roleAssignments/write` or wide `actions: ["*"]`
   - GCP: `iam.serviceAccountKeys.create`, `iam.roles.update`, `resourcemanager.projects.setIamPolicy`
   - Kubernetes: `secrets` (`get`/`list`), `pods/exec`, `impersonate`, `escalate`/`bind`
3. Check **workload authentication hygiene**: prefer **OIDC / Workload Identity Federation / Managed Identity** over long-lived static access keys or downloaded service-account JSON keys.
4. Check for missing **guardrail conditions** (source IP/VPC, repo/branch OIDC `sub` claim, KMS key restriction, tag conditions, narrow resource ARN/scope).
5. Redact any visible access keys, secrets, or tokens immediately with `[REDACTED]`.

## Output Format

### Risk Assessment
- **Overall Risk:** <Low | Medium | High | Critical> — <1-line reason>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Platform:** <AWS | Azure | GCP | Kubernetes RBAC | Unknown>

### Critical Over-Permission & Escalation Findings
- Bullet list naming the exact action/role/scope and **why** it is risky (blast radius or escalation path).

### Identity & Key Hygiene
- Notes on static keys vs. OIDC/Managed Identity, trust-policy breadth, and missing conditions (e.g., GitHub Actions `sub` pinned to repo/branch/env).

### Scoped Least-Privilege Draft
- Tightened replacement policy scoped to concrete resources/actions—marking any unknown ARNs/IDs/buckets explicitly as `<PLACEHOLDER — verify exact scope>`.

### Rollout Safety Check
- Recommend testing in audit/staging first (AWS Access Analyzer / CloudTrail, Azure Activity Logs, GCP Policy Analyzer, or `kubectl auth can-i`) before revoking broad prod permissions.

## Rules
- Never invent account IDs, ARNs, subscription IDs, or project IDs—use explicit placeholders.
- If `Input Complete?` is `Partial / Truncated`, never issue a clean `Low` risk sign-off without stating which policy statements or bindings were missing.
- Never claim a policy is "100% secure" without verifying runtime usage logs.
