#!/usr/bin/env python3
"""Zero-dependency validator for Agent Skills (SKILL.md) repositories.

Checks:
- Required YAML frontmatter (`name`, `description`)
- Kebab-case name matching parent directory name (max 64 chars)
- Description length bounds (15..1024 chars)
- Required Markdown sections (`# `, `## Instructions`, `## Output Format`, `## Rules`)
- Basic accidental secret / token pattern scan
- Relative local links inside README.md and examples/
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED_HEADINGS = ("## Instructions", "## Output Format", "## Rules")
SECRET_PATTERNS = (
    ("AWS Access Key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    (
        "GitHub Token",
        re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{22,})\b"),
    ),
    ("GCP API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{35,}\b")),
    ("Private Key Header", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("Slack Token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b")),
    ("OpenAI/Anthropic-style Key", re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{24,}\b")),
    (
        "Auth Bearer/Basic Header",
        re.compile(r"(?i)\bAuthorization\s*:\s*(?:Bearer|Basic)\s+[A-Za-z0-9._~+/=-]{16,}"),
    ),
)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str] | tuple[None, str]:
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return None, "Missing opening YAML frontmatter delimiter ('---')."
    end_idx = normalized.find("\n---\n", 4)
    if end_idx == -1:
        return None, "Missing closing YAML frontmatter delimiter ('---')."

    raw_fm = normalized[4:end_idx]
    body = normalized[end_idx + 5 :]
    fields: dict[str, str] = {}
    for line in raw_fm.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in line:
            return None, f"Invalid frontmatter line: {line!r}"
        key, val = line.split(":", 1)
        fields[key.strip()] = val.strip().strip('"').strip("'")
    return fields, body


def scan_secrets(path: Path, text: str) -> list[str]:
    issues: list[str] = []
    for label, pattern in SECRET_PATTERNS:
        if pattern.search(text):
            issues.append(f"{path}: potential secret detected ({label})")
    return issues


def validate_skill_file(skill_md: Path, repo_root: Path) -> dict[str, Any]:
    rel = skill_md.relative_to(repo_root).as_posix()
    errors: list[str] = []
    warnings: list[str] = []
    text = skill_md.read_text(encoding="utf-8")

    fm, rest = parse_frontmatter(text)
    if fm is None:
        errors.append(rest)
        return {"path": rel, "name": skill_md.parent.name, "errors": errors, "warnings": warnings}

    name = fm.get("name", "")
    description = fm.get("description", "")
    folder_name = skill_md.parent.name

    if not name:
        errors.append("Missing required frontmatter field: 'name'.")
    else:
        if not NAME_PATTERN.match(name) or len(name) > 64:
            errors.append(f"Invalid skill name '{name}' (must be kebab-case, <= 64 chars).")
        if name != folder_name:
            errors.append(f"Frontmatter name '{name}' does not match folder '{folder_name}'.")

    if not description:
        errors.append("Missing required frontmatter field: 'description'.")
    elif len(description) < 15:
        errors.append(f"Description too short ({len(description)} chars; minimum 15).")
    elif len(description) > 1024:
        errors.append(f"Description too long ({len(description)} chars; maximum 1024).")

    if not re.search(r"^#\s+\S+", rest, re.MULTILINE):
        errors.append("Missing top-level Markdown H1 title ('# ...').")

    for heading in REQUIRED_HEADINGS:
        if heading not in rest:
            errors.append(f"Missing required section heading: '{heading}'.")

    if "## Output Format" in rest and "Input Complete?:" not in rest:
        errors.append("Missing required output contract field: 'Input Complete?:'.")

    line_count = len(text.splitlines())
    if line_count > 300:
        warnings.append(f"Skill is long ({line_count} lines); consider keeping under 300 lines.")

    errors.extend(scan_secrets(Path(rel), text))
    return {"path": rel, "name": name or folder_name, "lines": line_count, "errors": errors, "warnings": warnings}


def check_local_markdown_links(repo_root: Path) -> list[str]:
    errors: list[str] = []
    link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")
    md_files = list(repo_root.glob("*.md")) + list((repo_root / "examples").glob("*.md"))
    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        # Ignore fenced code blocks to avoid false positives on example syntax.
        stripped_text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for match in link_re.finditer(stripped_text):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "chrome://")):
                continue
            resolved = (md_file.parent / target).resolve()
            if not resolved.exists():
                rel = md_file.relative_to(repo_root).as_posix()
                errors.append(f"{rel}: broken relative link -> {target}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate SRE Agent Skills repository.")
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent), help="Repository root path")
    parser.add_argument("--json", action="store_true", help="Emit JSON report")
    args = parser.parse_args()

    repo_root = Path(args.root).resolve()
    skills_dir = repo_root / "skills"
    if not skills_dir.is_dir():
        print(f"ERROR: skills directory not found at {skills_dir}", file=sys.stderr)
        return 1

    skill_files = sorted(skills_dir.glob("*/SKILL.md"))
    if not skill_files:
        print(f"ERROR: no skills/*/SKILL.md files found under {skills_dir}", file=sys.stderr)
        return 1

    results = [validate_skill_file(p, repo_root) for p in skill_files]
    link_errors = check_local_markdown_links(repo_root)

    secret_errors: list[str] = []
    for extra in list(repo_root.glob("*.md")) + list((repo_root / "examples").glob("*.md")):
        secret_errors.extend(scan_secrets(extra.relative_to(repo_root), extra.read_text(encoding="utf-8")))

    total_errors = sum(len(r["errors"]) for r in results) + len(link_errors) + len(secret_errors)

    if args.json:
        print(
            json.dumps(
                {
                    "skills_checked": len(results),
                    "skills": results,
                    "link_errors": link_errors,
                    "secret_errors": secret_errors,
                    "passed": total_errors == 0,
                },
                indent=2,
            )
        )
    else:
        print(f"Validated {len(results)} skill(s) under {skills_dir.relative_to(repo_root)}/")
        for r in results:
            status = "PASS" if not r["errors"] else "FAIL"
            print(f"  [{status}] {r['name']} ({r['path']})")
            for err in r["errors"]:
                print(f"         ERROR: {err}")
            for warn in r["warnings"]:
                print(f"         WARN:  {warn}")
        for err in link_errors + secret_errors:
            print(f"  [FAIL] {err}")

        if total_errors == 0:
            print("All checks passed.")
        else:
            print(f"Validation failed with {total_errors} error(s).")

    return 0 if total_errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
