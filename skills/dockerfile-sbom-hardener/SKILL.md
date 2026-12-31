---
name: dockerfile-sbom-hardener
description: Audit any Dockerfile for multi-stage efficiency, non-root execution, pinned base images/digests, layer-cache order, .dockerignore hygiene, and Syft/Trivy SBOM CI integration — returning a hardened drop-in rewrite.
---

# Dockerfile & SBOM Hardener

Inspect the visible `Dockerfile` (and optional `.dockerignore` / CI build snippet) and harden it for production security, small image size, fast CI builds, and **software supply chain (SBOM) readiness**.

## Instructions

1. Evaluate these core container production checks:
   - **Base image pinning:** flag `:latest`, floating tags (`node:alpine`, `python:3`), and prefer exact version tags or SHA-256 digests (`@sha256:...`).
   - **Multi-stage builds:** keep compilers, SDKs, dev dependencies, and build caches out of the final runtime stage (recommend `slim`, `alpine`, or `distroless` when appropriate).
   - **Non-root user:** verify `USER` is set to a non-root UID/name (never leave runtime as `root`).
   - **Layer caching:** copy dependency manifests (`requirements.txt`, `package*.json`, `go.mod`/`go.sum`) before copying full application source.
   - **Secrets & hygiene:** flag `ENV`/`ARG` holding secrets, `ADD` downloading remote URLs, uncleaned apt/apk caches, missing `--no-install-recommends`, and missing `.dockerignore` entries (`.git`, `.env`, `node_modules`, tests).
   - **Healthcheck / signals:** note exec-form `ENTRYPOINT`/`CMD` for clean `SIGTERM` handling (no shell wrapper swallowing signals).
2. Always include a **Supply Chain & SBOM** recommendation covering:
   - Generating an **SPDX or CycloneDX SBOM** with **Syft** or **Trivy** right after the build
   - Scanning the built image for High/Critical CVEs before pushing to registry
   - Immutable Git SHA tagging instead of `:latest`
3. Redact any accidentally embedded tokens or passwords with `[REDACTED]` and warn urgently to rotate them.

## Output Format

### Hardening Score & Verdict
- **Production Readiness:** <Strong | Needs Hardening | Unsafe for Prod>
- **Input Complete?:** <Yes | Partial / Truncated — N lines / ~B bytes visible>
- **Top 3 Issues:** <1-line bullets>

### Findings Checklist
- Concise table or bullets covering: Base Image Pinning, Multi-Stage Build, Non-Root User, Layer Caching, Secrets/Hygiene, Signal Handling (`SIGTERM`), and SBOM/CVE Gate.

### Hardened Dockerfile Rewrite
- Clean, commented drop-in replacement preserving the app's runtime intent (mark any guessed ports/entrypoint paths clearly as `Verify against repo`).

### Recommended CI SBOM Snippet
- Minimal GitHub Actions / CLI snippet using **Syft** (`anchore/sbom-action`) or **Trivy** (`trivy image --format cyclonedx` / vulnerability gate) to emit and upload an SBOM artifact alongside the Git-SHA image tag.

## Rules
- Never fabricate app startup commands or hidden build dependencies—flag assumptions clearly as `Verify against repo`.
- If `Input Complete?` is `Partial / Truncated` (for example `.dockerignore` or multi-stage context is missing), state the gap explicitly instead of claiming `Strong`.
- Never claim a rewrite removes all CVEs without running a real image scan.
