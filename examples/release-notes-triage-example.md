# Example: `release-notes-triage`

> **Note:** Illustrative sample demonstrating the exact output format of [`skills/release-notes-triage/SKILL.md`](../skills/release-notes-triage/SKILL.md) on a synthetic minor release changelog for a Kubernetes ingress controller + CLI tool.

## Sample Input (Changelog Excerpt)

```text
ingress-platform v2.8.0
- BREAKING: Removed deprecated `--legacy-metrics-port` flag; use `--metrics-addr=:9090`.
- Default behavior changed: `proxy-body-size` now defaults to `16m` (was `1m`).
- Deprecated: Annotation `ingress.example.io/ssl-redirect-code` will be removed in v3.0.0;
  use `ssl-redirect-status-code`.
- Security: Upgraded bundled `openssl` to 3.0.15 to patch CVE-2024-XXXX (High).
  Container images must be rebuilt/re-pulled to receive the fix.
- Fixed typo in README example and updated Slack badge color.
- Perf: Added exponential backoff + jitter on upstream token refresh (reduces 429 spikes).
```

## Skill Output

### Release Snapshot
- **Project / Tool:** `ingress-platform`
- **Version:** `v2.7.x` → `v2.8.0`
- **Upgrade Risk:** **High** — removed CLI flag (`--legacy-metrics-port`), changed request-size default, and ships a High-severity security patch.

### Breaking Changes (Action Required)
- **Removed `--legacy-metrics-port` flag** → Affects any Deployment/Helm values still passing the old flag (pod will fail to start with unknown-flag error) → Replace with `--metrics-addr=:9090`.
- **Default behavior changed: `proxy-body-size` (`1m` → `16m`)** → Affects clusters relying on the old `1m` default as an implicit upload guardrail → Explicitly set `proxy-body-size: "1m"` (or your intended cap) in Helm values / Ingress config.

### Deprecations & Upcoming Removals
- `ingress.example.io/ssl-redirect-code` — deprecated (verify exact start version against docs), removed in `v3.0.0`, replacement: `ingress.example.io/ssl-redirect-status-code`.

### Security & CVE Fixes
- **`CVE-2024-XXXX` (High)** — `openssl` bumped to `3.0.15`. Requires pulling the new `v2.8.0` container image (or rebuilding derived images) and updating your SBOM/vulnerability scan baseline.

### Notable Operational Wins
- Exponential backoff with jitter added to upstream token refresh, reducing burst `429` throttling.

### Quick Upgrade Checklist
- [ ] Search manifests/Helm values for `--legacy-metrics-port` and migrate to `--metrics-addr=:9090`.
- [ ] Pin `proxy-body-size` explicitly so the new `16m` default does not change gateway limits unexpectedly.
- [ ] Plan migration off `ingress.example.io/ssl-redirect-code` ahead of `v3.0.0`.
- [ ] Run `helm upgrade --dry-run --debug` (verify chart flags against docs) and roll out to staging first.
- [ ] Re-scan the `v2.8.0` image with `trivy` / regenerate SBOM with `syft` to confirm patched `openssl` `3.0.15`.
