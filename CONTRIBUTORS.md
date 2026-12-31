# Contributors & Acknowledgments

Thank you to the engineers and community members whose code, ideas, and security reviews help make **SRE Agent Skills** sharper and safer for real-world operations.

## Community Ideas & Security Feedback

- **Mo Efazati** *(via LinkedIn)* — Highlighted the critical **pre-LLM vs. post-ingestion secret boundary** for prompt-based guardrails, prompting the zero-dependency local scrubber ([`scripts/scrub_secrets.py`](scripts/scrub_secrets.py)), explicit `gitleaks` guidance, and clearer threat-model documentation in [`README.md`](README.md) and [`SECURITY.md`](SECURITY.md).
- **Nishant Surasani** *(via LinkedIn)* — Suggested adding a multi-window **SLO burn-rate & paging-history auditor** ([`slo-burn-rate-auditor`](skills/slo-burn-rate-auditor/SKILL.md)) and a **Kubernetes API deprecation pre-flight checker** ([`k8s-api-deprecation-check`](skills/k8s-api-deprecation-check/SKILL.md)) for EKS, AKS, and GKE upgrades.
- **OBSIDIAN Studio** *(via [Dev.to](https://dev.to/obsidianstudio))* — Proposed the uniform **`Input Complete?`** verdict contract for truncated logs/plans, **golden-file contract regression tests**, expanding `scripts/scrub_secrets.py` beyond vendor prefixes (CI env dumps, sensitive headers, base64 payloads), and splitting **Exit `137`** container-limit vs. node-level OOM evidence in [`k8s-pod-crash-triage`](skills/k8s-pod-crash-triage/SKILL.md).

---

Want to contribute a new skill, anonymized example, or guardrail? See [`CONTRIBUTING.md`](CONTRIBUTING.md).
