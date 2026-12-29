# ADR-0004: AGENTS.md + Agent Skills Workspace Standard

- **Status:** Accepted (planning) — formats verified against official docs on 2026-12-29
- **Date:** 2026-12-29
- **Related:** [../../agents/platform-support.md](../../agents/platform-support.md)

## Context

We need one coherent instruction/skill system usable by Codex, Claude Code, Cursor, GitHub
Copilot, and other compatible agents without duplicating content across tool-specific files.

## Options considered

- **Fragmented per-tool files (CLAUDE.md, .cursor/rules, copilot-instructions, etc.) as primary:**
  guarantees format fit but causes duplication/drift and contradictions.
- **Single shared system:** root `AGENTS.md` as canonical instructions; Agent Skills open standard
  under `.agents/skills/`; minimal tool-specific shims where required/valuable:
  `CLAUDE.md` imports `AGENTS.md`; `.claude/skills/` symlinks canonical skills because Claude Code
  loads project skills from there; `.github/copilot-instructions.md` adds Copilot-specific review
  guidance. Cursor natively reads AGENTS.md, so no duplicate `.cursor/rules` by default.

## Decision

Adopt shared `AGENTS.md` + `.agents/skills/*/SKILL.md` with minimal shims. Tool-specific files
must not duplicate shared rules; they only bridge formats or add tool-specific behavior. Platform
formats must be verified against official documentation and recorded with dates in
[../../agents/platform-support.md](../../agents/platform-support.md).

## Consequences

- Depends on agent platforms supporting AGENTS.md/Agent Skills; symlink support in Claude Code is
  documented but runtime behavior should be smoke-tested by users per
  [../../agents/platform-support.md](../../agents/platform-support.md).
- If a specific platform drops support, add a thin adapter and update the platform-support log.
