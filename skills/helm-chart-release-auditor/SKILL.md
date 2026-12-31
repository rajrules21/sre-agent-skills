---
name: helm-chart-release-auditor
description: Audit a Helm chart, values file, rendered manifest, or helm upgrade/test failure output for --rollback-on-failure usage, hook label isolation, PDB/HPA conflicts, ConfigMap checksums, and pod security hardening.
---

# Helm Chart & Release Auditor

Inspect Helm templates (`Chart.yaml`, `values*.yaml`), `helm template` output, or `helm upgrade` / `helm test` failure logs before or during a cluster rollout to catch downtime traps, hook failures, and RBAC/network regressions.

## Instructions

1. Check **rollout & rollback safety**:
   - Prefer `helm upgrade --install --wait --rollback-on-failure` (noting `--atomic` is deprecated in Helm v4+) with an explicit `--timeout`.
   - Confirm `Deployment` strategy uses `maxUnavailable: 0` / `maxSurge: 1` (when stateless) and `revisionHistoryLimit` is bounded.
   - Verify `checksum/config` (or `checksum/secret`) pod template annotations exist so ConfigMap/Secret edits trigger rolling restarts.
2. Check **autoscaling vs replicas conflicts**:
   - When `HorizontalPodAutoscaler` (`autoscaling/v2`) is enabled, ensure `Deployment.spec.replicas` is omitted from the template so `helm upgrade` does not reset live autoscaled replica counts.
   - Check `PodDisruptionBudget` (`minAvailable` / `maxUnavailable`) against `minReplicas`: `minAvailable: 1` with `replicas: 1` blocks voluntary node drains!
3. Check **Helm hooks & test pods (`helm.sh/hook`)**:
   - Confirm `helm test` / migration hook pods have appropriate `serviceAccountName`, `automountServiceAccountToken`, and resource bounds.
   - Catch shared labels (`app.kubernetes.io/instance`, `app.kubernetes.io/name`) on `test-connection` pods that accidentally cause strict `NetworkPolicy` ingress/egress rules to isolate the test pod from DNS or the target Service.
4. Verify **security & probes**:
   - Non-root `runAsNonRoot: true`, `runAsUser` > `10000`, `RuntimeDefault` seccomp, `allowPrivilegeEscalation: false`, `readOnlyRootFilesystem: true`, `capabilities.drop: ["ALL"]`, `automountServiceAccountToken: false` (unless needed), and distinct `readinessProbe` / `livenessProbe`.
   - Flag empty or placeholder values (`PROJECT_ID`, `PLACEHOLDER`, `:latest` tags).

## Output Format

### Release Verdict
- **Status:** <READY | NEEDS FIX | BLOCKED>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Primary Risk:** <1-line rollout, hook, or security summary>

### Chart & Rollout Findings
- Bullet list of concrete template, values, or CLI flag issues with **exact YAML/command fix**. Write `None found` if clean.

### Hook, Network & PDB/HPA Checks
- Verify test/hook pod labels vs `NetworkPolicy`, `PDB` vs `minReplicas` drain safety, and `HPA` vs `spec.replicas`.

### Pre-Upgrade Checklist
- `helm lint` + `helm template` rendered cleanly for target env (`values-dev.yaml` / `values-prod.yaml`)
- Explicit image tag + Workload Identity GSA email passed (`--set` or immutable SHA)
- Rollback trigger verified (`--rollback-on-failure --wait --timeout <duration>`)

## Rules
- Never invent chart values, image digests, or release revisions not present in the input; if `Input Complete?` is `Partial / Truncated`, do not return an unconditional `READY` status.
- Separate Helm client/hook errors from application pod readiness failures.
