---
name: k8s-pod-crash-triage
description: Diagnose Kubernetes pod failures from kubectl describe, events, or logs (CrashLoopBackOff, OOMKilled, ImagePullBackOff, Pending, probe errors) and return root cause, exit code meaning, read-only debug commands, and targeted YAML fix.
---

# Kubernetes Pod Crash & Failure Triage

Analyze the visible `kubectl describe pod`, `kubectl get events`, Helm error, or container logs and isolate the exact failure phase and remediation path without guessing missing cluster details.

## Instructions

1. Identify the exact **Pod phase / waiting or terminated reason** (`CrashLoopBackOff`, `OOMKilled`, `ImagePullBackOff`, `ErrImagePull`, `Pending`, `CreateContainerConfigError`, `Init:Error`, failing `Readiness`/`Liveness` probe).
2. Translate common **container exit codes** accurately when present:
   - `0` — clean exit (check if a long-running entrypoint exited immediately)
   - `1` — application error / unhandled exception
   - `126` / `127` — permission denied / command or binary not found
   - `137` — killed by `SIGKILL` (distinguish **container `limits.memory` cgroup OOM** vs. **node-level kernel OOM killer** or `terminationGracePeriodSeconds` timeout: always inspect both **pod `Last State` / `Reason` (`OOMKilled`)** and **node `MemoryPressure` / kubelet `SystemOOM` / `dmesg` telemetry** before naming the cause; if node telemetry is absent, mark container-limit vs. node OOM as `Not yet disclosed — verify node conditions`)
   - `143` — graceful `SIGTERM` shutdown (eviction, rollout, or failed liveness probe)
3. Check common Kubernetes traps: missing ConfigMap/Secret key, PVC bind/access-mode mismatch, node selector/taint/affinity blocking scheduling, insufficient CPU/memory requests, registry pull secret missing, or overly tight `initialDelaySeconds` / `failureThreshold`.
4. Always separate **read-only verification commands** from **state-changing YAML edits**.
5. Redact any leaked environment variable values or tokens with `[REDACTED]`.

## Output Format

### Failure Snapshot
- **Workload / Pod:** <name + namespace if shown>
- **State / Reason:** <exact status + exit code>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Likely Root Cause:** <1-line summary, or `Not yet disclosed`>

### What Happened (Evidence)
- Bullet points citing only exact lines from `Events`, `Last State`, or logs visible on the page. For **Exit `137`**, explicitly list both reads checked: (1) container `Last State` / `limits.memory` and (2) node `MemoryPressure` / kernel OOM logs (or `Not yet disclosed`).

### Read-Only Debug Commands
- 2–4 safe `kubectl` commands (`logs --previous`, `describe`, `get events`, `top pod`) to confirm the diagnosis.

### Targeted Fix
- Exact YAML/Helm/Config change (with clear caveat if a limit bump treats a symptom rather than a memory leak).

### Prevention Tip
- 1–2 practical guardrails (startup probe, PDB, resource parity, immutable image tags, registry mirror).

## Rules
- Never fabricate log lines, node names, or YAML fields not visible on the page; if `Input Complete?` is `Partial / Truncated` (for instance missing node telemetry on Exit `137`), report the exact verification gap rather than guessing.
- Never repeat secret values—emit `[REDACTED]` and flag credential rotation if exposed.
- Warn clearly before recommending any `delete` or `restart` command on stateful pods.
