<p align="center">
  <img src="assets/hero-banner.svg" alt="SRE Agent Skills Banner" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/rajrules21/sre-agent-skills/actions/workflows/validate.yml"><img src="https://github.com/rajrules21/sre-agent-skills/actions/workflows/validate.yml/badge.svg" alt="Validate Skills" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT" /></a>
  <a href="https://agentskills.io/"><img src="https://img.shields.io/badge/Standard-Agent%20Skills%20(SKILL.md)-green.svg" alt="Standard: SKILL.md" /></a>
  <a href="#1-google-chrome-chromeskillsyourskills"><img src="https://img.shields.io/badge/Chrome-Skills%20Ready-4285F4?logo=googlechrome&amp;logoColor=white" alt="Chrome Skills Ready" /></a>
</p>

A curated, production-minded pack of **19 reusable `SKILL.md` operational workflows** spanning the full **Site Reliability Engineering (SRE), Platform Engineering, DevSecOps, and FinOps lifecycle**.

Follows the open **Agent Skills (`SKILL.md`)** format so every skill works directly inside **Google Chrome (`chrome://skills/yourSkills`)**, **Antigravity**, **Gemini CLI**, **Claude Code**, **Cursor**, and any compatible agent runtime—no fragile browser extensions or vendor lock-in.

---

## Why This Exists

Day-to-day infrastructure work burns hours parsing noisy pages: repetitive status-page apologies, massive changelogs, dense cloud pricing footnotes, 2,000-line CI logs, risky Terraform plans, and `CrashLoopBackOff` dumps.

Every skill here applies **four strict engineering guardrails**:
1. **Zero hallucination & `Input Complete?` contract:** Every output declares **`Input Complete?`** (`Yes | Partial / Truncated — N lines / ~B bytes visible`). Missing root causes, IAM permissions, CVE fixes, or regional rates must be marked explicitly (`Not yet disclosed` / `Verify against docs`)—never invented—and truncated plans/diffs must downgrade to `HOLD` rather than giving an unqualified `GO` or `PASS`.
2. **Secret-leak protection (with explicit boundary):** If a pasted or visible CI log/diff/policy accidentally exposes a token or key, skills instruct the model to emit `[REDACTED]` and raise an immediate rotation warning. **Important:** Prompt-only rules run *after* text is sent to your model provider—they are **post-ingestion output hygiene**, not a complete pre-LLM prevention boundary. Always scrub logs locally first using [`scripts/scrub_secrets.py`](scripts/scrub_secrets.py) or `gitleaks` before feeding data to any remote LLM.
3. **Golden-file & contract regression tests:** CI verifies not only YAML frontmatter and links, but also per-skill **contract tests** ([`tests/`](tests/test_contracts.py)) so prose edits cannot quietly weaken safety rules.
4. **Read-only & advisory:** Skills summarize, audit, and diagnose—they never modify cloud state or run destructive commands.

---

## Workflow Overview

<p align="center">
  <img src="assets/workflow-overview.svg" alt="SRE Agent Skills Workflow Overview" width="100%" />
</p>

---

## Skill Catalog (19 Lifecycle Workflows)

### Build, Ship & Secure
| Skill | Chrome Emoji | Use It On | Key Output | Chrome Auto-Apply? |
| :--- | :---: | :--- | :--- | :--- |
| <img src="assets/icons/dockerfile-sbom-hardener.svg" width="20" height="20" align="absmiddle" alt="" /> [**`dockerfile-sbom-hardener`**](skills/dockerfile-sbom-hardener/SKILL.md) | 🐳 | Dockerfiles, container repos, build configs | Multi-stage, non-root, pinning, drop-in rewrite, **Syft/Trivy SBOM CI snippet** | Manual (`/` trigger) |
| <img src="assets/icons/github-iac-pr-reviewer.svg" width="20" height="20" align="absmiddle" alt="" /> [**`github-iac-pr-reviewer`**](skills/github-iac-pr-reviewer/SKILL.md) | 🔀 | Terraform, Helm, K8s YAML, Dockerfile, CI PRs | Destructive replacements, IAM/network risks, SHA-pinning, SBOM hygiene | Manual (`/` trigger) |
| <img src="assets/icons/terraform-plan-auditor.svg" width="20" height="20" align="absmiddle" alt="" /> [**`terraform-plan-auditor`**](skills/terraform-plan-auditor/SKILL.md) | 🏗️ | `terraform plan` / `tofu plan` logs & PR comments | `GO` / `HOLD` verdict, `-/+` replacements, ordering races, `prevent_destroy` checks | Manual (`/` trigger) |
| <img src="assets/icons/iam-policy-least-privilege.svg" width="20" height="20" align="absmiddle" alt="" /> [**`iam-policy-least-privilege`**](skills/iam-policy-least-privilege/SKILL.md) | 🔐 | AWS IAM JSON, Azure RBAC, GCP/K8s RBAC | Wildcard & privilege-escalation paths, OIDC vs. static keys, scoped policy draft | Manual (`/` trigger) |
| <img src="assets/icons/cve-advisory-impact.svg" width="20" height="20" align="absmiddle" alt="" /> [**`cve-advisory-impact`**](skills/cve-advisory-impact/SKILL.md) | 🛡️ | NVD, GitHub Security Advisories, Trivy scans | Exploitability vs. CVSS, fixable vs. unfixed CVEs, container/SBOM rebuild check | Optional (Recommended) |
| <img src="assets/icons/release-notes-triage.svg" width="20" height="20" align="absmiddle" alt="" /> [**`release-notes-triage`**](skills/release-notes-triage/SKILL.md) | 🏷️ | Kubernetes, Terraform, Docker, cloud changelogs | Upgrade risk, breaking changes, deprecations, CVEs/SBOM flags, checklist | Optional (Recommended) |
| <img src="assets/icons/k8s-api-deprecation-check.svg" width="20" height="20" align="absmiddle" alt="" /> [**`k8s-api-deprecation-check`**](skills/k8s-api-deprecation-check/SKILL.md) | ⚠️ | K8s YAML, Helm templates, EKS/AKS/GKE upgrade notes | Removed/deprecated `apiVersion` catches, Helm `mapkubeapis` tips, spec migration diffs | Manual (`/` trigger) |
| <img src="assets/icons/helm-chart-release-auditor.svg" width="20" height="20" align="absmiddle" alt="" /> [**`helm-chart-release-auditor`**](skills/helm-chart-release-auditor/SKILL.md) | ⚓ | Helm charts, `values*.yaml`, `helm upgrade`/`test` logs | `--rollback-on-failure` hygiene, hook label isolation, PDB/HPA checks, ConfigMap checksums | Manual (`/` trigger) |
| <img src="assets/icons/k8s-networkpolicy-auditor.svg" width="20" height="20" align="absmiddle" alt="" /> [**`k8s-networkpolicy-auditor`**](skills/k8s-networkpolicy-auditor/SKILL.md) | 🕸️ | K8s `NetworkPolicy` YAML, Calico/Cilium/GKE DNS logs | NodeLocal DNS (`53`) & `hostNetwork` traps, `targetPort` fixes, hook isolation, IMDS guard | Manual (`/` trigger) |
| <img src="assets/icons/workload-identity-oidc-auditor.svg" width="20" height="20" align="absmiddle" alt="" /> [**`workload-identity-oidc-auditor`**](skills/workload-identity-oidc-auditor/SKILL.md) | 🔑 | GitHub OIDC WIF, IRSA, `svc.id.goog` IAM bindings | Branch/`ref` condition pinning, `svc.id.goog` ordering races, `GKE_METADATA`, 30-day soft-delete | Manual (`/` trigger) |

### Observe, Govern & Document
| Skill | Chrome Emoji | Use It On | Key Output | Chrome Auto-Apply? |
| :--- | :---: | :--- | :--- | :--- |
| <img src="assets/icons/promql-alert-noise-auditor.svg" width="20" height="20" align="absmiddle" alt="" /> [**`promql-alert-noise-auditor`**](skills/promql-alert-noise-auditor/SKILL.md) | 📈 | Prometheus/Alertmanager rules, Grafana alerts | Alert-fatigue check (`for:`, symptom vs. cause, cardinality), cleaner rule rewrite | Manual (`/` trigger) |
| <img src="assets/icons/slo-burn-rate-auditor.svg" width="20" height="20" align="absmiddle" alt="" /> [**`slo-burn-rate-auditor`**](skills/slo-burn-rate-auditor/SKILL.md) | 🔥 | SLO configs, burn-rate alerts, paging history | Multi-window burn coverage, low-RPS guards, `page` vs. `ticket` tuning | Manual (`/` trigger) |
| <img src="assets/icons/cloud-pricing-gotchas.svg" width="20" height="20" align="absmiddle" alt="" /> [**`cloud-pricing-gotchas`**](skills/cloud-pricing-gotchas/SKILL.md) | 💸 | AWS, Azure, GCP, Cloudflare pricing pages | Headline rates, hidden egress/NAT/idle traps, free-tier cliffs, FinOps levers | Manual (`/` trigger) |
| <img src="assets/icons/runbook-docs-converter.svg" width="20" height="20" align="absmiddle" alt="" /> [**`runbook-docs-converter`**](skills/runbook-docs-converter/SKILL.md) | 📘 | Dense vendor setup & migration docs | 5-step runbook: prereqs/IAM, dry-run, apply, verify, rollback + doc gaps | Manual (`/` trigger) |

### Triage, Debug & Learn
| Skill | Chrome Emoji | Use It On | Key Output | Chrome Auto-Apply? |
| :--- | :---: | :--- | :--- | :--- |
| <img src="assets/icons/k8s-pod-crash-triage.svg" width="20" height="20" align="absmiddle" alt="" /> [**`k8s-pod-crash-triage`**](skills/k8s-pod-crash-triage/SKILL.md) | 🚑 | `kubectl describe`, events, pod logs | Exit code meaning (`137`/`143`/`1`), root cause, read-only debug cmds, YAML fix | Manual (`/` trigger) |
| <img src="assets/icons/cicd-job-failure-diagnoser.svg" width="20" height="20" align="absmiddle" alt="" /> [**`cicd-job-failure-diagnoser`**](skills/cicd-job-failure-diagnoser/SKILL.md) | 🚨 | Failing GitHub Actions, ADO, GitLab CI logs | First real root error, category, secret-leak warning, exact YAML/CLI fix | Manual (`/` trigger) |
| <img src="assets/icons/incident-outage-digest.svg" width="20" height="20" align="absmiddle" alt="" /> [**`incident-outage-digest`**](skills/incident-outage-digest/SKILL.md) | 📡 | Status pages, outage updates, post-mortems | Impact, UTC+IST timeline, root cause, fix/action, prevention takeaways | Optional (Recommended) |
| <img src="assets/icons/blameless-postmortem-reviewer.svg" width="20" height="20" align="absmiddle" alt="" /> [**`blameless-postmortem-reviewer`**](skills/blameless-postmortem-reviewer/SKILL.md) | 📝 | Draft RCAs / incident retrospectives | Pillar audit, 5-Whys depth, blameless rewrites, owned action items & retro questions | Manual (`/` trigger) |
| <img src="assets/icons/tech-thread-signal-extractor.svg" width="20" height="20" align="absmiddle" alt="" /> [**`tech-thread-signal-extractor`**](skills/tech-thread-signal-extractor/SKILL.md) | 🧵 | GitHub Issues, Stack Overflow, Reddit threads | Exact error, root cause, confirmed fix vs. unverified workaround, caveats | Manual (`/` trigger) |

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
4. **Optional — Add visual card icons in Chrome:** Chrome's `SKILL.md` importer only parses `name` and `description` from frontmatter (image/banner cards on `chrome://skills/browse` are reserved for Google's built-in catalog). To replace the default page icon on your imported cards in `Your skills`, click **Edit** on a skill card, click the smiley icon next to its name, and pick the matching emoji from the **Chrome Emoji** column in the catalog above (e.g., 🐳, 🏗️, 🔐, ⚓, 🕸️, 🔑).
5. Invoke any skill inside the Gemini sidebar with **`/`** (or **`+`**), or toggle **auto-apply** selectively.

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
│   ├── icons/                         # 19 custom SVG icon badges for GitHub catalog
│   ├── hero-banner.svg                # README header visual
│   └── workflow-overview.svg          # 4-stage SRE execution pipeline diagram
├── examples/                          # Anonymized real-world input/output samples
├── scripts/
│   ├── scrub_secrets.py               # Zero-dependency local pre-LLM log & config secret scrubber
│   └── validate_skills.py             # Zero-dependency repo & contract validator
├── tests/
│   ├── golden/skill_contracts.json    # Per-skill golden scenarios & invariant expectations
│   └── test_contracts.py              # Contract regression & scrubber test suite
├── skills/                            # 19 standalone SKILL.md packages
│   ├── blameless-postmortem-reviewer/SKILL.md
│   ├── cicd-job-failure-diagnoser/SKILL.md
│   ├── cloud-pricing-gotchas/SKILL.md
│   ├── cve-advisory-impact/SKILL.md
│   ├── dockerfile-sbom-hardener/SKILL.md
│   ├── github-iac-pr-reviewer/SKILL.md
│   ├── helm-chart-release-auditor/SKILL.md
│   ├── iam-policy-least-privilege/SKILL.md
│   ├── incident-outage-digest/SKILL.md
│   ├── k8s-api-deprecation-check/SKILL.md
│   ├── k8s-networkpolicy-auditor/SKILL.md
│   ├── k8s-pod-crash-triage/SKILL.md
│   ├── promql-alert-noise-auditor/SKILL.md
│   ├── release-notes-triage/SKILL.md
│   ├── runbook-docs-converter/SKILL.md
│   ├── slo-burn-rate-auditor/SKILL.md
│   ├── tech-thread-signal-extractor/SKILL.md
│   ├── terraform-plan-auditor/SKILL.md
│   └── workload-identity-oidc-auditor/SKILL.md
├── CONTRIBUTING.md
├── CONTRIBUTORS.md
├── LICENSE
├── README.md
└── SECURITY.md
```

---

## Local Validation

Every push and pull request runs [`scripts/validate_skills.py`](scripts/validate_skills.py) and [`tests/test_contracts.py`](tests/test_contracts.py) via GitHub Actions to verify:
- Valid YAML frontmatter (`name`, `description`, kebab-case folder match, length bounds)
- Required Markdown sections (`# Title`, `## Instructions`, `## Output Format`, `## Rules`)
- Uniform **`Input Complete?`** verdict field and per-skill **golden-file guardrail contracts**
- Zero broken relative links across docs and examples
- Pre-LLM scrubber coverage (vendor tokens, CI env assignments, sensitive headers, base64 blobs) & repo secret hygiene

Run it locally with Python 3 (no external packages needed):

```bash
python scripts/validate_skills.py
python -m unittest discover -s tests -v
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
