---
name: k8s-api-deprecation-check
description: Inspect Kubernetes YAML manifests, Helm templates, CRD definitions, or cluster upgrade notes against target EKS, AKS, or GKE versions to catch deprecated and removed APIs before upgrading.
---

# Kubernetes API Deprecation Pre-Flight Check

Analyze the visible Kubernetes manifests, Helm charts/templates, Terraform Kubernetes resources, or cluster release notes against a target Kubernetes minor version (EKS, AKS, or GKE) to surface **removed** and **deprecated** API versions before a control-plane upgrade breaks deployments.

## Instructions

1. Extract every resource's **`apiVersion`**, **`kind`**, and resource **`name` / `namespace`** visible on the page.
2. Check against known Kubernetes API deprecation and removal milestones (always verifying exact target version when stated, or flagging `Verify target K8s version` if omitted):
   - **Removed in v1.22:** `networking.k8s.io/v1beta1` (`Ingress`), `apiextensions.k8s.io/v1beta1` (`CustomResourceDefinition`), `rbac.authorization.k8s.io/v1beta1`, `admissionregistration.k8s.io/v1beta1`.
   - **Removed in v1.25:** `policy/v1beta1` (`PodSecurityPolicy` & `PodDisruptionBudget`), `batch/v1beta1` (`CronJob`), `autoscaling/v2beta1` (`HorizontalPodAutoscaler`).
   - **Removed in v1.26:** `autoscaling/v2beta2` (`HorizontalPodAutoscaler`), `flowcontrol.apiserver.k8s.io/v1beta1`.
   - **Removed in v1.29 / v1.32:** `flowcontrol.apiserver.k8s.io/v1beta2` (removed `1.29`), `flowcontrol.apiserver.k8s.io/v1beta3` (removed `1.32`).
   - Flag any beta/alpha API versions (`v1beta*`, `v1alpha*`) or GKE/EKS/AKS vendor CRDs (`monitoring.googleapis.com`, AWS Load Balancer Controller, Azure AGIC/CSI) that need version-compatibility confirmation.
3. Highlight **silent Helm & GitOps traps**:
   - Even if manifests are updated, **Helm release Secret objects** stored in-cluster retain old `apiVersion` metadata unless migrated (`helm-mapkubeapis`) before upgrading EKS/AKS/GKE.
   - `kubectl apply` and Argo CD dry-runs won't always warn until the control plane rejects the old GroupVersionKind.
4. Provide exact **before -> after** field changes (not just changing the `apiVersion` string—e.g. `Ingress` `backend.service.name`/`port.number` and required `pathType`, `HPA` `autoscaling/v2` `metrics` block changes).
5. Redact any leaked credentials, kubeconfig tokens, or pull secrets with `[REDACTED]`.

## Output Format

### Upgrade Readiness Verdict
- **Upgrade Risk:** <Blocked (Removed APIs Present) | Warning (Deprecated APIs Present) | Needs Live Cluster Scan | Clean>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Target Cluster / Version:** <stated EKS/AKS/GKE version or `Not stated — verify target version`>

### Affected Resources Table
| Resource (`kind/name`) | Current `apiVersion` | Status (`Removed` / `Deprecated`) | Replacement `apiVersion` | Field Changes Required? |
| :--- | :--- | :--- | :--- | :--- |

### Exact Migration Diffs
- Minimal YAML fixes showing changed `apiVersion` and adjusted spec fields.

### Cluster & Helm Pre-Flight Commands (Read-Only)
- Safe verification tools/commands to catch live objects + Helm release metadata missed in static Git (`pluto detect-helm`, `kubent`, `kubectl get --raw /metrics` deprecation warnings).

## Rules
- Never guess whether a live cluster contains old Helm releases or orphaned CRDs not visible in the pasted files—explicitly tell the operator to run `pluto` or `kubent` against the target cluster, and downgrade `Clean` if `Input Complete?` is `Partial / Truncated`.
- Never repeat embedded secrets or bearer tokens—emit `[REDACTED]` and raise a rotation warning.
