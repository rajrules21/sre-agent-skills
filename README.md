# SRE Agent Skills

[![Validate Skills](https://github.com/rajrules21/sre-agent-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/rajrules21/sre-agent-skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Standard: SKILL.md](https://img.shields.io/badge/Standard-Agent%20Skills%20(SKILL.md)-green.svg)](https://agentskills.io/)
[![Compatible: Chrome Skills](https://img.shields.io/badge/Chrome-Skills%20Ready-4285F4?logo=googlechrome&logoColor=white)](chrome://skills/yourSkills)

A curated, production-minded pack of **8 reusable `SKILL.md` operational workflows** for **Site Reliability Engineers (SRE), Platform Engineers, and DevOps/DevSecOps teams**.

Follows the open **Agent Skills (`SKILL.md`)** format so every skill works directly inside **Google Chrome (`chrome://skills/yourSkills`)**, **Antigravity**, **Gemini CLI**, **Claude Code**, **Cursor**, and any compatible agent runtime—no fragile browser extensions or vendor lock-in.

---

## Why This Exists

Day-to-day infrastructure work burns hours parsing noisy pages: repetitive status-page apologies, massive changelogs, dense cloud pricing footnotes, 2,000-line CI logs, and sprawling GitHub Issues.

Every skill here applies **three strict engineering guardrails**:
1. **Zero hallucination:** Missing root causes, IAM permissions, CVE fixes, or regional pricing must be marked explicitly (`Not yet disclosed` / `Verify against docs`)—never invented.
2. **Secret-leak protection:** If a pasted or visible CI log/diff accidentally exposes a token or key, skills instruct the model to emit `[REDACTED]` and raise an immediate rotation warning.
3. **Read-only & advisory:** Skills summarize, review, and diagnose—they never modify cloud state or run destructive commands.

---

## Workflow Overview

```mermaid
flowchart LR
    A["Noisy Browser Page<br/>(Status, PR, CVE, Pricing, CI Log)"] --> B["SKILL.md<br/>(Chrome Skills / Agent Runtime)"]
    B --> C["Guardrails<br/>(No Hallucination + Secret Redaction)"]
    C --> D["Structured SRE Brief<br/>(Impact, Risk, Fix, Checklist)"]
```

---

## Skill Catalog (8 Production Workflows)

| Skill | Use It On | Key Output | Chrome Auto-Apply? |
| :--- | :--- | :--- | :--- |
| [**`incident-outage-digest`**](skills/incident-outage-digest/SKILL.md) | Status pages, outage updates, post-mortems | Impact, UTC+IST timeline, root cause, fix/action, prevention takeaways | Optional (Recommended) |
| [**`release-notes-triage`**](skills/release-notes-triage/SKILL.md) | Kubernetes, Terraform, Docker, cloud changelogs | Upgrade risk, breaking changes, deprecations, CVEs/SBOM flags, checklist | Optional (Recommended) |
| [**`cve-advisory-impact`**](skills/cve-advisory-impact/SKILL.md) | NVD, GitHub Security Advisories, vendor bulletins | Exploitability vs. CVSS, affected/fixed versions, container/SBOM rebuild check | Optional (Recommended) |
| [**`github-iac-pr-reviewer`**](skills/github-iac-pr-reviewer/SKILL.md) | Terraform, Helm, K8s YAML, Dockerfile, CI PRs | Destructive replacements, IAM/network risks, unpinned `:latest` tags, SBOM hygiene | Manual (`/` trigger) |
| [**`cloud-pricing-gotchas`**](skills/cloud-pricing-gotchas/SKILL.md) | AWS, Azure, GCP, Cloudflare pricing pages | Headline rates, hidden egress/NAT/idle traps, free-tier cliffs, FinOps levers | Manual (`/` trigger) |
| [**`tech-thread-signal-extractor`**](skills/tech-thread-signal-extractor/SKILL.md) | GitHub Issues, Stack Overflow, Reddit threads | Exact error, root cause, confirmed fix vs. unverified workaround, caveats | Manual (`/` trigger) |
| [**`cicd-job-failure-diagnoser`**](skills/cicd-job-failure-diagnoser/SKILL.md) | Failing GitHub Actions, ADO, GitLab CI logs | First real root error, category, secret-leak warning, exact YAML/CLI fix | Manual (`/` trigger) |
| [**`runbook-docs-converter`**](skills/runbook-docs-converter/SKILL.md) | Dense vendor setup & migration docs | 5-step runbook: prereqs/IAM, dry-run, apply, verify, rollback + doc gaps | Manual (`/` trigger) |

> **Tip:** Enable **auto-apply** in Chrome only for narrow page types (status pages, release notes, CVEs). Keep PR review, log diagnosis, and runbook conversion on manual `/` trigger so they only run when you want them.

---

## Real-World Example Outputs

See exact input → output formatting on anonymized, realistic SRE scenarios:

- [**Incident & Outage Digest Example**](examples/incident-outage-digest-example.md) — Regional DNS/ingress `503` outage distilled into UTC+IST timeline, scope, fix, and canary takeaways.
- [**Release Notes Triage Example**](examples/release-notes-triage-example.md) — Kubernetes ingress minor bump surfacing a removed flag, changed default, and High-severity OpenSSL CVE/SBOM rebuild.
- [**CI/CD Failure Diagnoser Example**](examples/cicd-job-failure-diagnoser-example.md) — Terraform remote state lock failure separated from cascading `exit code 1` noise, with safe `force-unlock` and `concurrency` YAML fix.

---

## Quick Start

### 1. Google Chrome (`chrome://skills/yourSkills`)
1. Download or clone this repository.
2. Open **`chrome://skills/yourSkills`** (or Chrome Menu → **Extensions and skills** → **Manage skills**).
3. Import any `skills/<skill-name>/SKILL.md` file (or click **Create skill** and paste its contents).
4. Invoke it inside the Gemini sidebar with **`/`** (or **`+`**), or toggle **auto-apply** selectively.

### 2. Coding Agents (Antigravity / Gemini CLI / Claude Code / Cursor)
Clone the repo and point your agent's skills directory at `skills/` (or copy individual folders):

```bash
git clone https://github.com/rajrules21/sre-agent-skills.git
```

Each folder (`skills/<name>/SKILL.md`) adheres to the standard YAML frontmatter (`name`, `description`) + structured Markdown body layout.

---

## Repository Structure

```text
sre-agent-skills/
├── .github/
│   ├── ISSUE_TEMPLATE/new-skill.yml   # Structured skill proposal template
│   └── workflows/validate.yml         # CI: SKILL.md schema, link & secret checks
├── examples/                          # Anonymized real-world input/output samples
├── scripts/
│   └── validate_skills.py             # Zero-dependency repo validator
├── skills/                            # 8 standalone SKILL.md packages
│   ├── cicd-job-failure-diagnoser/SKILL.md
│   ├── cloud-pricing-gotchas/SKILL.md
│   ├── cve-advisory-impact/SKILL.md
│   ├── github-iac-pr-reviewer/SKILL.md
│   ├── incident-outage-digest/SKILL.md
│   ├── release-notes-triage/SKILL.md
│   ├── runbook-docs-converter/SKILL.md
│   └── tech-thread-signal-extractor/SKILL.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
└── SECURITY.md
```

---

## Local Validation

Every push and pull request runs [`scripts/validate_skills.py`](scripts/validate_skills.py) via GitHub Actions to verify:
- Valid YAML frontmatter (`name`, `description`, kebab-case folder match, length bounds)
- Required Markdown sections (`# Title`, `## Instructions`, `## Output Format`, `## Rules`)
- Zero broken relative links across docs and examples
- Basic accidental secret / token pattern checks

Run it locally with Python 3 (no external packages needed):

```bash
python scripts/validate_skills.py
```

---

## Contributing & Security

- Propose a new skill via the [New Skill issue template](.github/ISSUE_TEMPLATE/new-skill.yml) or read [`CONTRIBUTING.md`](CONTRIBUTING.md).
- Always scrub tokens, private keys, and internal account IDs before passing production data to external LLMs. See [`SECURITY.md`](SECURITY.md).

## License

[MIT](LICENSE) © 2026 Rajeev Mishra
