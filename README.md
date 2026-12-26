<p align="center">
  <img src="assets/hero-banner.svg" alt="SRE Agent Skills Banner" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/rajrules21/sre-agent-skills/actions/workflows/validate.yml"><img src="https://github.com/rajrules21/sre-agent-skills/actions/workflows/validate.yml/badge.svg" alt="Validate Skills" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT" /></a>
  <a href="https://agentskills.io/"><img src="https://img.shields.io/badge/Standard-Agent%20Skills%20(SKILL.md)-green.svg" alt="Standard: SKILL.md" /></a>
  <a href="#1-google-chrome-chromeskillsyourskills"><img src="https://img.shields.io/badge/Chrome-Skills%20Ready-4285F4?logo=googlechrome&amp;logoColor=white" alt="Chrome Skills Ready" /></a>
</p>

A curated, production-minded pack of **16 reusable `SKILL.md` operational workflows** spanning the full **Site Reliability Engineering (SRE), Platform Engineering, DevSecOps, and FinOps lifecycle**.

Follows the open **Agent Skills (`SKILL.md`)** format so every skill works directly inside **Google Chrome (`chrome://skills/yourSkills`)**, **Antigravity**, **Gemini CLI**, **Claude Code**, **Cursor**, and any compatible agent runtime—no fragile browser extensions or vendor lock-in.

---

## Why This Exists

Day-to-day infrastructure work burns hours parsing noisy pages: repetitive status-page apologies, massive changelogs, dense cloud pricing footnotes, 2,000-line CI logs, risky Terraform plans, and `CrashLoopBackOff` dumps.

Every skill here applies **three strict engineering guardrails**:
1. **Zero hallucination:** Missing root causes, IAM permissions, CVE fixes, plan counts, or regional pricing must be marked explicitly (`Not yet disclosed` / `Verify against docs`)—never invented.
2. **Secret-leak protection (with explicit boundary):** If a pasted or visible CI log/diff/policy accidentally exposes a token or key, skills instruct the model to emit `[REDACTED]` and raise an immediate rotation warning. **Important:** Prompt-only rules run *after* text is sent to your model provider—they are **post-ingestion output hygiene**, not a complete pre-LLM prevention boundary. Always scrub logs locally first using [`scripts/scrub_secrets.py`](scripts/scrub_secrets.py) or `gitleaks` before feeding data to any remote LLM.
3. **Read-only & advisory:** Skills summarize, audit, and diagnose—they never modify cloud state or run destructive commands.

---

## Workflow Overview

<p align="center">
  <img src="assets/workflow-overview.svg" alt="SRE Agent Skills Workflow Overview" width="100%" />
</p>

---

## Skill Catalog (16 Lifecycle Workflows)

### Build, Ship & Secure
| Skill | Use It On | Key Output | Chrome Auto-Apply? |
| :--- | :--- | :--- | :--- |
| [**`dockerfile-sbom-hardener`**](skills/dockerfile-sbom-hardener/SKILL.md) | Dockerfiles, container repos, build configs | Multi-stage, non-root, pinning, drop-in rewrite, **Syft/Trivy SBOM CI snippet** | Manual (`/` trigger) |
| [**`github-iac-pr-reviewer`**](skills/github-iac-pr-reviewer/SKILL.md) | Terraform, Helm, K8s YAML, Dockerfile, CI PRs | Destructive replacements, IAM/network risks, unpinned `:latest` tags, SBOM hygiene | Manual (`/` trigger) |
| [**`terraform-plan-auditor`**](skills/terraform-plan-auditor/SKILL.md) | `terraform plan` / `tofu plan` logs & PR comments | `GO` / `HOLD` verdict, `-/+` replacements, state/data-loss risks, `prevent_destroy` checks | Manual (`/` trigger) |
| [**`iam-policy-least-privilege`**](skills/iam-policy-least-privilege/SKILL.md) | AWS IAM JSON, Azure RBAC, GCP/K8s RBAC | Wildcard & privilege-escalation paths, OIDC vs. static keys, scoped policy draft | Manual (`/` trigger) |
| [**`cve-advisory-impact`**](skills/cve-advisory-impact/SKILL.md) | NVD, GitHub Security Advisories, vendor bulletins | Exploitability vs. CVSS, affected/fixed versions, container/SBOM rebuild check | Optional (Recommended) |
| [**`release-notes-triage`**](skills/release-notes-triage/SKILL.md) | Kubernetes, Terraform, Docker, cloud changelogs | Upgrade risk, breaking changes, deprecations, CVEs/SBOM flags, checklist | Optional (Recommended) |
| [**`k8s-api-deprecation-check`**](skills/k8s-api-deprecation-check/SKILL.md) | K8s YAML, Helm templates, EKS/AKS/GKE upgrade notes | Removed/deprecated `apiVersion` catches, Helm `mapkubeapis` tips, spec migration diffs | Manual (`/` trigger) |

### Observe, Govern & Document
| Skill | Use It On | Key Output | Chrome Auto-Apply? |
| :--- | :--- | :--- | :--- |
| [**`promql-alert-noise-auditor`**](skills/promql-alert-noise-auditor/SKILL.md) | Prometheus/Alertmanager rules, Grafana alerts | Alert-fatigue check (`for:`, symptom vs. cause, cardinality), cleaner rule rewrite | Manual (`/` trigger) |
| [**`slo-burn-rate-auditor`**](skills/slo-burn-rate-auditor/SKILL.md) | SLO configs, burn-rate alerts, paging history | Multi-window burn coverage, low-RPS guards, `page` vs. `ticket` tuning | Manual (`/` trigger) |
| [**`cloud-pricing-gotchas`**](skills/cloud-pricing-gotchas/SKILL.md) | AWS, Azure, GCP, Cloudflare pricing pages | Headline rates, hidden egress/NAT/idle traps, free-tier cliffs, FinOps levers | Manual (`/` trigger) |
| [**`runbook-docs-converter`**](skills/runbook-docs-converter/SKILL.md) | Dense vendor setup & migration docs | 5-step runbook: prereqs/IAM, dry-run, apply, verify, rollback + doc gaps | Manual (`/` trigger) |

### Triage, Debug & Learn
| Skill | Use It On | Key Output | Chrome Auto-Apply? |
| :--- | :--- | :--- | :--- |
| [**`k8s-pod-crash-triage`**](skills/k8s-pod-crash-triage/SKILL.md) | `kubectl describe`, events, pod logs | Exit code meaning (`137`/`143`/`1`), root cause, read-only debug cmds, YAML fix | Manual (`/` trigger) |
| [**`cicd-job-failure-diagnoser`**](skills/cicd-job-failure-diagnoser/SKILL.md) | Failing GitHub Actions, ADO, GitLab CI logs | First real root error, category, secret-leak warning, exact YAML/CLI fix | Manual (`/` trigger) |
| [**`incident-outage-digest`**](skills/incident-outage-digest/SKILL.md) | Status pages, outage updates, post-mortems | Impact, UTC+IST timeline, root cause, fix/action, prevention takeaways | Optional (Recommended) |
| [**`blameless-postmortem-reviewer`**](skills/blameless-postmortem-reviewer/SKILL.md) | Draft RCAs / incident retrospectives | Pillar audit, 5-Whys depth, blameless rewrites, owned action items & retro questions | Manual (`/` trigger) |
| [**`tech-thread-signal-extractor`**](skills/tech-thread-signal-extractor/SKILL.md) | GitHub Issues, Stack Overflow, Reddit threads | Exact error, root cause, confirmed fix vs. unverified workaround, caveats | Manual (`/` trigger) |

> **Tip:** Enable **auto-apply** in Chrome only for narrow page types (status pages, release notes, CVEs). Keep PR review, Terraform plans, logs, IAM policies, and post-mortems on manual `/` trigger so they only run when you ask.

---

## Real-World Example Outputs

See exact input → output formatting on anonymized, realistic SRE scenarios:

- [**Incident & Outage Digest Example**](examples/incident-outage-digest-example.md) — Regional DNS/ingress `503` outage distilled into UTC+IST timeline, scope, fix, and canary takeaways.
- [**Release Notes Triage Example**](examples/release-notes-triage-example.md) — Kubernetes ingress minor bump surfacing a removed flag, changed default, and High-severity OpenSSL CVE/SBOM rebuild.
- [**CI/CD Failure Diagnoser Example**](examples/cicd-job-failure-diagnoser-example.md) — Terraform remote state lock failure separated from cascading `exit code 1` noise, with safe `force-unlock` and `concurrency` YAML fix.
- [**Kubernetes Pod Crash Triage Example**](examples/k8s-pod-crash-triage-example.md) — `CrashLoopBackOff` / `OOMKilled` (exit code `137`) broken down into evidence, read-only debug commands, and safe resource fix.
- [**Terraform Plan Auditor Example**](examples/terraform-plan-auditor-example.md) — Catching a silent RDS database replacement (`-/+`) and `0.0.0.0/0` ingress widening with a clear `HOLD` verdict.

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
├── assets/
│   ├── hero-banner.svg                # README header visual
│   └── workflow-overview.svg          # 4-stage SRE execution pipeline diagram
├── examples/                          # Anonymized real-world input/output samples
├── scripts/
│   ├── scrub_secrets.py               # Zero-dependency local pre-LLM log & config secret scrubber
│   └── validate_skills.py             # Zero-dependency repo validator
├── skills/                            # 16 standalone SKILL.md packages
│   ├── blameless-postmortem-reviewer/SKILL.md
│   ├── cicd-job-failure-diagnoser/SKILL.md
│   ├── cloud-pricing-gotchas/SKILL.md
│   ├── cve-advisory-impact/SKILL.md
│   ├── dockerfile-sbom-hardener/SKILL.md
│   ├── github-iac-pr-reviewer/SKILL.md
│   ├── iam-policy-least-privilege/SKILL.md
│   ├── incident-outage-digest/SKILL.md
│   ├── k8s-api-deprecation-check/SKILL.md
│   ├── k8s-pod-crash-triage/SKILL.md
│   ├── promql-alert-noise-auditor/SKILL.md
│   ├── release-notes-triage/SKILL.md
│   ├── runbook-docs-converter/SKILL.md
│   ├── slo-burn-rate-auditor/SKILL.md
│   ├── tech-thread-signal-extractor/SKILL.md
│   └── terraform-plan-auditor/SKILL.md
├── CONTRIBUTING.md
├── CONTRIBUTORS.md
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

### Pre-LLM Secret Scrubbing (Pre-Paste vs. Post-Ingestion Boundary)

Upstream CI hygiene (OIDC auth, masked CI variables, and avoiding raw env dumps) should keep secrets out of logs in the first place. When debugging messy crash or CI logs with an AI assistant, understand the exact security boundary:

- **`SKILL.md` `[REDACTED]` is not a pre-LLM firewall:** By the time an assistant prints `[REDACTED]`, the raw text from your open browser tab or pasted prompt has **already crossed the wire to the LLM provider**. In-skill redaction is a last-resort safety net to avoid echoing leaked secrets into tickets/summaries and force credential rotation.
- **Scrub locally first:** Sanitize raw log files on your machine *before* pasting them into Chrome or any cloud LLM:

```bash
# Option 1: Built-in zero-dependency scrubber (reads file or stdin)
python scripts/scrub_secrets.py raw-ci.log > clean-ci.log
# Windows / macOS clipboard pipe example:
cat raw-ci.log | python scripts/scrub_secrets.py | clip

# Option 2: Scan a log directory locally with gitleaks before sharing
gitleaks detect --no-git -s ./logs -v
```

---

## Contributing & Security

- Propose a new skill via the [New Skill issue template](.github/ISSUE_TEMPLATE/new-skill.yml) or read [`CONTRIBUTING.md`](CONTRIBUTING.md).
- Community ideas and security reviews are recognized in [`CONTRIBUTORS.md`](CONTRIBUTORS.md).
- Always scrub tokens, private keys, and internal account IDs before passing production data to external LLMs. See [`SECURITY.md`](SECURITY.md).

## License

[MIT](LICENSE) © 2026 Rajeev Mishra
