# Security Policy

## Scope & Design Guardrails

Every skill in this repository is designed to be **read-only and advisory**:

- Skills never execute shell commands, modify cloud infrastructure, or rotate credentials autonomously.
- Skills instruct AI assistants to emit `[REDACTED]` if an exposed token appears, **strictly as post-ingestion output hygiene and a rotation trigger**—prompt instructions cannot intercept open browser tab text or pasted logs before they reach your LLM provider.
- Skills enforce **no-fabrication guardrails** (missing root causes, CVE fixes, or IAM permissions must be flagged explicitly instead of guessed).

## Before Sharing Logs or PRs (Pre-LLM Boundary)

`SKILL.md` redaction is **not** a substitute for upstream CI secret hygiene (OIDC, masked CI secrets) or client-side scrubbing. Always sanitize sensitive tokens, private keys, customer PII, and internal account identifiers **locally first** before feeding production logs, status reports, or Terraform plans into any browser-based or cloud LLM tool:

- Use the included zero-dependency scrubber: `python scripts/scrub_secrets.py raw.log > clean.log`
- Or run `gitleaks detect --no-git -s ./logs` prior to sharing.

## Reporting a Vulnerability

If you discover a prompt-injection flaw, unsafe instruction, or accidentally committed secret in this repository, please open a private security advisory via GitHub Security Advisories on this repository rather than posting sensitive details publicly.
