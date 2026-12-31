---
name: k8s-networkpolicy-auditor
description: Audit Kubernetes NetworkPolicy YAML and CNI DNS/egress paths (Calico, Cilium, GKE Dataplane V2) to catch blocked DNS lookups, port vs targetPort mismatches, unintended test-pod isolation, and metadata-server exposure.
---

# Kubernetes NetworkPolicy Auditor

Inspect `NetworkPolicy` manifests (often alongside `Service`, `Deployment`, and `helm test` pods) to ensure zero-trust isolation actually works on the target CNI without silently breaking cluster DNS, health checks, or Helm test hooks.

## Instructions

1. Verify **selector & hook-pod blast radius**:
   - Check `spec.podSelector.matchLabels` carefully: if it matches shared Helm labels (`app.kubernetes.io/name` + `app.kubernetes.io/instance`) without a workload-specific label (e.g., `app.kubernetes.io/component: api`), `helm test` or `pre-upgrade` job pods are also captured by the policy.
   - Recommend scoping the selector or excluding hooks with `matchExpressions: [{key: helm.sh/hook, operator: DoesNotExist}]`.
2. Catch **CNI DNS traps (`UDP/TCP 53`)**:
   - On GKE with Calico (`node-local-dns` / `nodelocaldns` running in `hostNetwork: true` on `169.254.20.10` or node IPs), an egress rule requiring `namespaceSelector: {kubernetes.io/metadata.name: kube-system}` alone often drops CoreDNS/NodeLocal DNS packets because link-local / host-networked traffic does not match pod labels—causing `curl: (6) Could not resolve host`!
   - Recommend adding explicit `ipBlock` allowance for `169.254.20.10/32` (or cluster DNS CIDR) on port `53` `UDP`/`TCP` when `node-local-dns` is used, or verifying with `kubectl get svc -n kube-system kube-dns` and DaemonSet `hostNetwork` status.
3. Verify **port vs `targetPort` & ingress sources**:
   - `NetworkPolicy` evaluates the **container `targetPort`** (e.g., `8080`), **not** the Service `port` (`80`). Flag rules matching port `80` when pods listen on `8080`.
   - Flag wide-open ingress (`ingress: [{}]` or port without `from:`) vs namespace/pod/Ingress-controller allowlisting.
4. Check **egress & cloud metadata isolation**:
   - Confirm `policyTypes` explicitly lists both `Ingress` and `Egress` (otherwise omitted directions remain wide open).
   - Check whether `169.254.169.254/32` (IMDS) is blocked when Workload Identity / IRSA should be enforced, and whether port `443` egress is scoped instead of unrestricted `0.0.0.0/0` where feasible.

## Output Format

### Policy Verdict
- **Status:** <PASS | RISK — BREAKS TRAFFIC | OVER-PERMISSIVE>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **CNI / Platform:** <GKE Calico / Dataplane V2 / EKS / AKS / Unknown>

### Blocking & Connectivity Risks
- DNS (`53`), `targetPort` mismatches, or `helm test`/hook pod capture issues + exact YAML diff to fix.

### Zero-Trust Hardening Gaps
- Missing `Egress` policyType, unrestricted `from:` ingress, wide `443` egress, or IMDS exposure.

### Verification Commands
- Exact `kubectl` / `helm test` / DNS lookup checks (`nslookup kubernetes.default` or `kubectl exec ... -- getent hosts <svc>`) to confirm fix in-cluster.

## Rules
- Never invent CNI plugins, cluster CIDRs, or namespace labels not shown in the manifest or diagnostics; withhold `PASS` if `Input Complete?` is `Partial / Truncated`.
- Always explicitly distinguish Service `port` from Pod `targetPort` when analyzing `ingress.ports`.
