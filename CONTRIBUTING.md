# Contributing

Thanks for helping expand **SRE Agent Skills**! Contributions of new production-tested skills, sharper guardrails, and realistic anonymized examples are welcome.

## Adding a New Skill

1. Create a folder under `skills/<kebab-case-name>/`.
2. Add `SKILL.md` with valid YAML frontmatter:

   ```yaml
   ---
   name: my-new-skill
   description: One-sentence description explaining what the skill reads and outputs.
   ---
   ```

3. Keep the body structured with:
   - `# Title`
   - `## Instructions` (clear, concrete SRE logic)
   - `## Output Format` (scannable, predictable sections)
   - `## Rules` (anti-hallucination, secret redaction, scope guardrails)
4. Keep skills **focused and concise**—one operational job per skill outperforms mega-prompts.
5. Run the validator locally before opening a PR:

   ```bash
   python scripts/validate_skills.py
   ```

6. Add the new skill to the catalog table in `README.md`.

## Quality Bar

- **No invented output:** Instructions must require explicit `Not stated` / `Verify against docs` markers instead of guessing flags, prices, or root causes.
- **Secret safety:** Any skill touching logs, diffs, or configs must instruct the model to redact secrets (`[REDACTED]`).
- **Real operational value:** Skip generic "summarize this page" skills—solve a recurring SRE, Platform, DevSecOps, or FinOps pain point.
- **No PII or real internal data** in examples.
