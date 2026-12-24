# Example: `terraform-plan-auditor`

> **Note:** Illustrative sample demonstrating the exact output format of [`skills/terraform-plan-auditor/SKILL.md`](../skills/terraform-plan-auditor/SKILL.md) on a synthetic `terraform plan` excerpt.

## Sample Input

```text
  # aws_db_instance.orders must be replaced
-/+ resource "aws_db_instance" "orders" {
      ~ identifier = "orders-db" -> "orders-prod-db" # forces replacement
    }

  # aws_security_group_rule.app_ingress will be updated in-place
  ~ resource "aws_security_group_rule" "app_ingress" {
      ~ cidr_blocks = ["10.0.0.0/16"] -> ["0.0.0.0/0"]
    }

Plan: 1 to add, 1 to change, 1 to destroy.
```

## Skill Output

### Approval Verdict
- **Recommendation:** **HOLD — NEEDS FIX**
- **Plan Summary:** `1 to add, 1 to change, 1 to destroy`
- **Downtime / Data-Loss Risk:** **High**

### Destructive & Replacement Changes (`-/+`, `+/-`, `-`)
- **`aws_db_instance.orders` (`-/+` forces replacement):** Renaming `identifier` from `"orders-db"` to `"orders-prod-db"` destroys and recreates the RDS database instance—causing **downtime and permanent data loss** unless restored from a snapshot.

### Security & Networking Changes
- **`aws_security_group_rule.app_ingress`:** Widens `cidr_blocks` from internal VPC `10.0.0.0/16` to the **public internet (`0.0.0.0/0`)**. Confirm this was intentional and not a misconfigured variable.

### Safe In-Place Updates (`~`)
- None shown (the only in-place update widens public network exposure).

### Pre-Apply Checklist
- [ ] Do **not** merge/apply until the `identifier` rename is reverted (or an explicit snapshot + blue/green migration plan is approved).
- [ ] Add `lifecycle { prevent_destroy = true }` on `aws_db_instance.orders` to block accidental future replacements.
- [ ] Verify whether `aws_security_group_rule.app_ingress` should remain scoped to `10.0.0.0/16` (or sit behind a Load Balancer / WAF SG).
- [ ] Confirm target AWS account/workspace and take a manual RDS snapshot before any database change.
