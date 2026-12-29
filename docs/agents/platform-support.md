# Agent Platform Support and Verification Log

> **Verified date: 2026-12-29.** Formats were checked against official documentation available at
> this date. Runtime loading/behavior in a specific installed agent version was **not** executed in
> this repository environment; smoke-test with your tool/version if behavior matters. Re-verify
> before changing platform-specific files and update this log with date + URL.

## Supported platforms and files

| Platform | Instruction mechanism used | Skills mechanism used | Tool-specific files in repo | Verification notes / source |
| --- | --- | --- | --- | --- |
| **Shared / open standard** | `AGENTS.md` at repo root (nested allowed; nearest file takes precedence) | Agent Skills open standard: `<skill>/SKILL.md` with YAML `name` + `description`; optional `scripts/`, `references/`, `assets/` | `AGENTS.md`, `.agents/skills/` | https://agents.md/ ; https://agentskills.io/specification (accessed 2026-12-29). Spec: name ≤64 lowercase alphanumeric/hyphens matching dir, description ≤1024 chars, body <500 lines recommended. |
| **OpenAI Codex** | Reads `AGENTS.md` chain from repo root to cwd/global; combined size capped by `project_doc_max_bytes` (32 KiB default) | Reads repo skills from `.agents/skills/` (scans cwd → repo root); `SKILL.md` requires `name`/`description` | None needed; uses `AGENTS.md` + `.agents/skills/` | https://developers.openai.com/codex/agent-configuration/agents-md ; https://developers.openai.com/codex/build-skills (accessed 2026-12-29). Codex CLI ≥0.176 omits descriptions from initial skill list by default; explicit `$skill-name` invocation works. |
| **Claude Code** | `CLAUDE.md` project memory supports `@path` imports; `CLAUDE.md` can import `AGENTS.md`. Claude reads `AGENTS.md` directly only when no `CLAUDE.md`/local exists (v2.1.277+) or setting changed, so `CLAUDE.md` starts with `@AGENTS.md` | Project skills at `.claude/skills/<skill-name>/SKILL.md`; a `<skill-name>` entry may be a symlink to a directory elsewhere and is loaded once | `CLAUDE.md` (import only) + `.claude/skills/<name>` symlinks → `../../.agents/skills/<name>` | https://code.claude.com/docs/en/memory.md ; https://code.claude.com/docs/en/skills.md (accessed 2026-12-29). CLAUDE.md under 200 lines recommended; symlinked skill folders explicitly documented. |
| **Cursor** | Reads `AGENTS.md` in project root and subdirectories (combined with parent; more specific takes precedence) as alternative to `.cursor/rules` | Not relied upon in this repo; Cursor rules are `.mdc` files in `.cursor/rules/` | **No `.cursor/rules` created** to avoid duplicating `AGENTS.md`. If path-scoped rule behavior is needed, add `.mdc` with `description`/`globs`/`alwaysApply` frontmatter then update this log. | https://cursor.com/docs/context/rules (accessed 2026-12-29; page documented `.mdc` frontmatter and AGENTS.md support). Note: page content appeared to reference "Grok Build" surfaces; confirm against your Cursor version before relying on advanced rule behavior. |
| **GitHub Copilot** | Repository-wide `.github/copilot-instructions.md`; path-specific `.github/instructions/NAME.instructions.md` with `applyTo` frontmatter; also supports `AGENTS.md` (nearest file takes precedence) for agents; single root `CLAUDE.md`/`GEMINI.md` alternative | Project skills supported in `.github/skills`, `.claude/skills`, or `.agents/skills` (surface/version dependent) | `.github/copilot-instructions.md` (concise Copilot review/change guidance referencing `AGENTS.md`); uses `.agents/skills/` | https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions ; https://docs.github.com/en/copilot/concepts/agents/about-agent-skills (accessed 2026-12-29). |
| **Other AGENTS.md-aware tools** (e.g., opencode, Zed, Gemini CLI with config, etc.) | `AGENTS.md` | Variable; `.agents/skills/` standard locations may be supported by some tools | Shared files only | https://agents.md/ lists supported tools (accessed 2026-12-29). Do not claim compatibility beyond documented support. |

## Design decisions to avoid duplication

1. **Single instruction source:** `AGENTS.md` is canonical. `CLAUDE.md` contains only an import
   plus Claude-specific note; `.github/copilot-instructions.md` contains only Copilot-specific
   review/change focus and points to `AGENTS.md`.
2. **Single skill source:** `.agents/skills/` is canonical. `.claude/skills/` entries are relative
   symlinks because Claude Code loads project skills from `.claude/skills/`. Codex and Copilot read
   `.agents/skills/` directly per their docs. Do not copy skill directories.
3. **No `.cursor/rules` by default:** Cursor reads `AGENTS.md`; duplicate rules risk drift. Add
   `.mdc` only if verified path-scoped behavior is needed.
4. **No vendor plugin bundles/config:** not needed for this stage and would add unverified
   distribution surface.

## Windows/symlink caveat

Git on Windows may not create symlinks unless `core.symlinks=true`/Developer Mode is enabled. If
Claude Code on Windows cannot see `.claude/skills`, re-create local symlinks or use WSL; do not
commit copied duplicate skill directories. Document any portable alternative before changing.

## Verification status

| Check | Status |
| --- | --- |
| Official docs for AGENTS.md + Agent Skills | Verified 2026-12-29 |
| Codex AGENTS.md + `.agents/skills` locations | Verified 2026-12-29 |
| Claude Code CLAUDE.md @import + `.claude/skills` symlink support | Verified 2026-12-29; symlink layout created locally |
| Cursor `.cursor/rules` `.mdc` format + AGENTS.md support | Verified from official page 2026-12-29; page content inconsistency noted above |
| Copilot repo instructions + agent skills locations | Verified 2026-12-29 |
| Runtime loading inside each CLI/IDE | **Not verified** (tools not installed/tested in this environment) |
| Windows symlink behavior | **Not verified** |
