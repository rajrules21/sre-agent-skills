# Example: `cicd-job-failure-diagnoser`

> **Note:** Illustrative sample demonstrating the exact output format of [`skills/cicd-job-failure-diagnoser/SKILL.md`](../skills/cicd-job-failure-diagnoser/SKILL.md) on a synthetic GitHub Actions Terraform deploy log.

## Sample Input (Noisy CI Log Excerpt)

```text
Run docker/login-action@v3
  Logging into ghcr.io...
  Login Succeeded!
Run terraform apply -auto-approve tfplan
  Error: Error acquiring the state lock
  Error message: resource temporarily unavailable
  Lock Info:
    ID:        91d2e3f4-5678-4abc-9def-0123456789ab
    Path:      prod-state/vpc.tfstate
    Operation: OperationTypeApply
    Who:       runner@gh-actions-42
    Created:   2026-12-20 06:12:04 UTC
Error: Process completed with exit code 1.
Post-job cleanup: Cache save skipped (previous step failed).
```

## Skill Output

### Failure Snapshot
- **Pipeline / Step:** `terraform apply -auto-approve tfplan`
- **Category:** `Infra / Cloud State Lock`
- **Transient / Flaky?:** `Likely Transient` (wait for concurrent run to finish—or confirm stale lock before force-unlocking)

### First Real Error
```text
Error: Error acquiring the state lock
Error message: resource temporarily unavailable
Lock Info:
  ID:        91d2e3f4-5678-4abc-9def-0123456789ab
  Path:      prod-state/vpc.tfstate
  Operation: OperationTypeApply
  Who:       runner@gh-actions-42
  Created:   2026-12-20 06:12:04 UTC
```

### Root Cause Explanation
- Another Terraform apply (`OperationTypeApply`) held the remote state lock on `prod-state/vpc.tfstate`—either because two workflow runs overlapped on the same branch or a previous runner crashed before releasing the lock. The trailing `exit code 1` and skipped cache-save step are secondary side effects.

### Exact Fix
1. **Confirm no active run exists** in GitHub Actions for `prod-state/vpc.tfstate` (never force-unlock a live apply).
2. If the earlier runner died/timed out, release the stale lock manually:
   ```bash
   terraform force-unlock 91d2e3f4-5678-4abc-9def-0123456789ab
   ```
3. Prevent future races by adding a non-canceling `concurrency` group to the workflow YAML:
   ```yaml
   concurrency:
     group: terraform-prod-vpc
     cancel-in-progress: false
   ```

### Local Verification / Retry Check
- Run `terraform plan` against the workspace to confirm state integrity and verify no partial drift occurred before re-running the workflow.
