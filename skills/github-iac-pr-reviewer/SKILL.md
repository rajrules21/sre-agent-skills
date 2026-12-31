---
name: github-iac-pr-reviewer
description: Review any GitHub Pull Request or diff involving Terraform, Kubernetes YAML, Helm, Dockerfiles, or CI/CD workflows and flag destructive changes, security risks, missing guardrails, and unpinned versions.
---

# GitHub PR / IaC Diff Reviewer

Inspect the open Pull Request, commit, or diff for infrastructure-as-code and deployment changes. Prioritize production outages, state destruction, security exposures, and reliability risks over style nitpicks.

## Instructions

1. Focus on **Terraform/OpenTofu**, **Kubernetes/Helm manifests**, **Dockerfiles**, **GitHub Actions / GitLab CI / Azure Pipelines**, and **cloud IAM/network policies**.
2. Call out any change that could trigger **resource replacement/deletion** (for example: renaming resources without `moved` blocks, changing immutable fields like subnet CIDR/KMS key/cluster name).
3. Check container, CI runner, & pipeline hygiene:
   - Unpinned image tags (`:latest`) or unpinned GitHub Actions (`@main` or mutable version tags—require **full 40-char commit SHAs** with a `# vX.Y.Z` comment, and watch for missing `v` prefixes like `@0.28.0` that fail `Unable to resolve action`)
   - Private cluster vs public CI runner mismatch: workflows calling `kubectl`/`helm` from public `ubuntu-latest` runners against a private GKE/EKS/AKS control plane will hit `:443 i/o timeout` unless authorized networks, self-hosted runners, or a bastion/tunnel are configured
   - `trivy config` / Checkov IaC false positives vs real risks: distinguish trusted private registries (`KSV-0125` for `pkg.dev` / `gcr.io`) and pod-vs-container `securityContext` overrides (`KSV-01010`, `KSV-0110`) from genuine root/hostNetwork exposures
   - Containers running as `root` or missing `readOnlyRootFilesystem` / resource `requests` & `limits`
   - Missing SBOM / vulnerability scan steps on image build workflows
4. Flag security risks immediately: public exposure (`0.0.0.0/0`), wildcard IAM (`*`), hardcoded secrets/tokens, disabled TLS verification, or overly broad RBAC (`cluster-admin`).
5. Cite the exact file/resource name when visible on the page.

## Output Format

### Risk Rating
- **Overall Risk:** <Low | Medium | High | Blocker> — <1-line reason>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Blast Radius:** <affected resources, environments, or downtime risk>

### Critical / Blocker Findings
- Bullet list of destructive, security, or outage-causing issues with **exact fix** for each. Write `None found` if clean.

### Warnings & Reliability Gaps
- Missing timeouts, retries, health/readiness probes, PDBs, backup/lifecycle rules, or `prevent_destroy` guards.

### Container / CI Hygiene
- Quick check on image pinning, non-root users, caching, secrets handling, and SBOM/scanning coverage.

### Pre-Merge Checklist
- 3–5 concrete checks (`terraform plan` shows no unexpected `destroy`/`replace`, staging smoke test, rollback path confirmed, etc.).

## Rules
- Never invent lines of code that are not visible on the page; if `Input Complete?` is `Partial / Truncated` (PR collapsed or diff truncated), explicitly state what could not be reviewed and withhold an unqualified approval.
