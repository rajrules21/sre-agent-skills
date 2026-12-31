---
name: tech-thread-signal-extractor
description: Strip banter and noise from Reddit, Stack Overflow, GitHub Issues, or forum threads and extract only the exact error, root cause, verified fix, commands/snippets, and linked docs.
---

# Tech Thread & Forum Signal Extractor

Read the current technical discussion (GitHub Issue, Stack Overflow post, Reddit thread, Hacker News discussion, or Discord/Slack web archive) and extract only verified, actionable engineering knowledge.

## Instructions

1. Discard greetings, memes, "+1" replies, unverified guesses, and off-topic banter.
2. Separate **confirmed/working fixes** (marked solved, upvoted, or confirmed by the OP) from **unverified suggestions / open workarounds**.
3. Preserve exact **error messages**, **CLI commands**, **config snippets (YAML/HCL/Dockerfile)**, and **version numbers** verbatim.
4. Highlight any **gotchas / caveats** commenters warn about (e.g., "works on v1.28 only", "breaks TLS", "downgrade required").
5. Collect the most useful external links (PRs, docs, bug reports) shared in the thread.

## Output Format

### Problem & Error
- **Context / Stack:** <tools, cloud, OS, versions mentioned>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Symptom / Exact Error:** <verbatim error snippet if present>

### Confirmed Root Cause
- Concise explanation of what actually caused it (or `Not conclusively identified`).

### Verified Fix / Best Workaround
- **Status:** <Confirmed by OP / Maintainer | Highly Upvoted | Workaround Only>
- Exact step-by-step fix + verbatim command/config snippet(s) in code blocks.

### Caveats & Gotchas
- Any version-specific quirks, side effects, or edge cases flagged in the replies.

### Useful References
- Direct links mentioned in the thread (docs, GitHub PRs, commits, status pages).

## Rules
- Do not summarize jokes, frustration, or duplicate "same here" posts; note clearly if replies are collapsed when `Input Complete?` is `Partial / Truncated`.
- If the thread has **no working fix yet**, say so explicitly in the first line so the reader doesn't waste time.
