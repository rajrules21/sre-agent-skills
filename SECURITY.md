# Security Policy

## Scope & Design Guardrails

Every skill in this repository is designed to be **read-only and advisory**:

- Skills never execute shell commands, modify cloud infrastructure, or rotate credentials autonomously.
- Skills instruct AI assistants to **redact accidentally exposed secrets/tokens** (`[REDACTED]`) rather than repeating them in outputs.
- Skills enforce **no-fabrication guardrails** (missing root causes, CVE fixes, or IAM permissions must be flagged explicitly instead of guessed).

## Before Sharing Logs or PRs

Always scrub sensitive tokens, private keys, customer PII, and internal account identifiers before feeding production logs, status reports, or Terraform plans into any browser-based or cloud LLM tool.

## Reporting a Vulnerability

If you discover a prompt-injection flaw, unsafe instruction, or accidentally committed secret in this repository, please open a private security advisory via GitHub Security Advisories on this repository rather than posting sensitive details publicly.
