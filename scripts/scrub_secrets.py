#!/usr/bin/env python3
"""Zero-dependency pre-LLM log and config secret scrubber.

Run locally BEFORE pasting CI logs, kubectl dumps, or Terraform output into
browser-based or cloud LLM tools (Chrome Skills, chat assistants, coding agents).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SCRUB_RULES: tuple[tuple[str, re.Pattern[str], str], ...] = (
    (
        "Private Key Block",
        re.compile(
            r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z0-9 ]*PRIVATE KEY-----"
        ),
        "[REDACTED:PRIVATE_KEY]",
    ),
    ("AWS Access Key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b"), "[REDACTED:AWS_KEY]"),
    (
        "GitHub Token",
        re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{22,})\b"),
        "[REDACTED:GITHUB_TOKEN]",
    ),
    ("GCP API Key", re.compile(r"\bAIza[0-9A-Za-z_-]{35,}\b"), "[REDACTED:GCP_API_KEY]"),
    ("Slack Token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"), "[REDACTED:SLACK_TOKEN]"),
    (
        "AI Provider Key",
        re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{24,}\b"),
        "[REDACTED:API_KEY]",
    ),
    (
        "Auth Header",
        re.compile(r"(?i)(Authorization\s*:\s*(?:Bearer|Basic|Token)\s+)(?!\[REDACTED:)[^\s\"']+"),
        r"\1[REDACTED:AUTH_TOKEN]",
    ),
    (
        "Bearer Token",
        re.compile(r"(?i)(\bBearer\s+)(?!\[REDACTED:)[A-Za-z0-9._~+/=-]{16,}"),
        r"\1[REDACTED:BEARER_TOKEN]",
    ),
    (
        "JWT Token",
        re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\b"),
        "[REDACTED:JWT]",
    ),
    (
        "URL Credentials",
        re.compile(r"([a-zA-Z][a-zA-Z0-9+.-]*://[^/\s:@]+:)([^/\s@]+)(@)"),
        r"\1[REDACTED:URL_PASSWORD]\3",
    ),
    (
        "Query Secret Parameter",
        re.compile(
            r"(?i)([?&](?:token|access_token|api_key|apikey|secret|sig|x-amz-security-token)=)([^&\s\"']+)"
        ),
        r"\1[REDACTED:QUERY_SECRET]",
    ),
    (
        "Sensitive HTTP Header",
        re.compile(
            r"(?i)((?:X-Api-Key|X-Auth-Token|X-CSRF-Token|Proxy-Authorization|Cookie|Set-Cookie)\s*:\s*)(?!\[REDACTED:)[^\r\n]+"
        ),
        r"\1[REDACTED:HEADER_SECRET]",
    ),
    (
        "Env Secret Assignment",
        re.compile(
            r"""(?i)(\b(?:[A-Z0-9_]*(?:SECRET|TOKEN|PASSWORD|PASSWD|PWD|API_KEY|ACCESS_KEY|PRIVATE_KEY|CLIENT_SECRET|SIGNING_KEY|WEBHOOK_URL|DATABASE_URL|CONN_STR|AUTH_HEADER)[A-Z0-9_]*)\s*(?:=|:)\s*)(?!\[REDACTED:|\$\{\{|\$\(|\<|true\b|false\b|null\b|none\b|""|'')("[^"\r\n]{8,}"|'[^'\r\n]{8,}'|[^\s"'`,;]{8,})"""
        ),
        r"\1[REDACTED:ENV_SECRET]",
    ),
    (
        "Base64 Encoded Secret Blob",
        re.compile(
            r"(?<![A-Za-z0-9+/:])(?:ewog[A-Za-z0-9+/=_-]{24,}|[A-Za-z0-9+/]{36,}={1,2})(?![A-Za-z0-9+/=])"
        ),
        "[REDACTED:BASE64_BLOB]",
    ),
)


def scrub_text(text: str) -> tuple[str, dict[str, int]]:
    """Return scrubbed text and per-rule replacement counts."""
    counts: dict[str, int] = {}
    cleaned = text
    for label, pattern, replacement in SCRUB_RULES:
        cleaned, num_hits = pattern.subn(replacement, cleaned)
        if num_hits > 0:
            counts[label] = num_hits
    return cleaned, counts


def _read_input(file_arg: str) -> str:
    if file_arg == "-":
        return sys.stdin.read()
    return Path(file_arg).read_text(encoding="utf-8", errors="replace")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scrub secrets locally before feeding logs or configs to an LLM."
    )
    parser.add_argument(
        "file",
        nargs="?",
        default="-",
        help="Input file path, or '-' / omit to read from stdin.",
    )
    parser.add_argument(
        "--in-place",
        action="store_true",
        help="Overwrite the input file with scrubbed content (not allowed with stdin).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit non-zero if any secret pattern matches without printing scrubbed output.",
    )
    args = parser.parse_args()

    if args.in_place and args.file == "-":
        print("ERROR: --in-place requires a file path, not stdin.", file=sys.stderr)
        return 2

    raw = _read_input(args.file)
    scrubbed, counts = scrub_text(raw)
    total = sum(counts.values())

    if args.check:
        if total > 0:
            summary = ", ".join(f"{k}={v}" for k, v in counts.items())
            print(f"[FAIL] Found {total} potential secret(s): {summary}", file=sys.stderr)
            return 1
        print("[OK] No secret patterns detected.", file=sys.stderr)
        return 0

    if args.in_place:
        Path(args.file).write_text(scrubbed, encoding="utf-8")
    else:
        sys.stdout.write(scrubbed)

    if total > 0:
        summary = ", ".join(f"{k}={v}" for k, v in counts.items())
        print(
            f"[scrub_secrets] Redacted {total} potential secret(s) locally ({summary}). "
            "Rotate any credential that already hit shared CI logs.",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
