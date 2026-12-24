# Example: `k8s-pod-crash-triage`

> **Note:** Illustrative sample demonstrating the exact output format of [`skills/k8s-pod-crash-triage/SKILL.md`](../skills/k8s-pod-crash-triage/SKILL.md) on a synthetic `kubectl describe pod` output.

## Sample Input

```text
Name:         payments-api-6f9c8d7b4-xk2lm
Namespace:    prod
State:        Waiting
  Reason:     CrashLoopBackOff
Last State:   Terminated
  Reason:     OOMKilled
  Exit Code:  137
Limits:
  memory:     256Mi
Events:
  Warning  BackOff  2m (x18 over 6m)  kubelet  Back-off restarting failed container
```

## Skill Output

### Failure Snapshot
- **Workload / Pod:** `payments-api-6f9c8d7b4-xk2lm` (`prod`)
- **State / Reason:** `CrashLoopBackOff` — last terminated `OOMKilled` (Exit Code `137`)
- **Likely Root Cause:** Container exceeded its `256Mi` memory limit and was killed by the Linux OOM killer (`SIGKILL`).

### What Happened (Evidence)
- `Last State: Terminated` with `Reason: OOMKilled` and `Exit Code: 137`.
- `Limits.memory` is set to `256Mi`.
- `kubelet` restarted the container repeatedly (`x18 over 6m`) and entered `CrashLoopBackOff`.

### Read-Only Debug Commands
```bash
kubectl logs -n prod payments-api-6f9c8d7b4-xk2lm --previous --tail=100
kubectl top pod -n prod -l app=payments-api
kubectl get events -n prod --field-selector involvedObject.name=payments-api-6f9c8d7b4-xk2lm --sort-by='.lastTimestamp'
```

### Targeted Fix
- Inspect heap/memory growth first—bumping limits treats the symptom if there is a leak.
- If normal baseline usage exceeds `256Mi`, raise both `requests.memory` and `limits.memory` (keeping them aligned for predictable scheduling/QoS) in your Deployment/Helm values and roll out to staging first:
  ```yaml
  resources:
    requests:
      memory: 512Mi
    limits:
      memory: 512Mi
  ```

### Prevention Tip
- Add container memory saturation alerts (`container_memory_working_set_bytes / limit > 0.85`) and a `PodDisruptionBudget` so OOM restarts never take out all replicas simultaneously.
