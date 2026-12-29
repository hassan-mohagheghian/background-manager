# Agent Workspace Overview

This directory defines how AI coding agents and human contributors work on Tigridia. It is
tool-agnostic: platform-specific files only bridge formats.

## Components

- **Root instructions:** [`AGENTS.md`](../../AGENTS.md) (shared source of truth).
  Claude Code imports it via [`CLAUDE.md`](../../CLAUDE.md). GitHub Copilot adds review guidance in
  [`.github/copilot-instructions.md`](../../.github/copilot-instructions.md).
- **Skills:** canonical Agent Skills library in [`.agents/skills/`](../../.agents/README.md);
  indexed and consolidated in [skills-index.md](skills-index.md). Claude Code accesses the same
  directories through `.claude/skills/` symlinks.
- **Roles:** [roles/](roles/README.md) — focused responsibility contracts adopted as needed; not an
  orchestration framework.
- **Workflows:** [workflows/](workflows/README.md) — repeatable processes with validation and
  completion criteria.
- **Platform compatibility:** [platform-support.md](platform-support.md) — what was verified, from
  which official source, and when.

## Using the workspace (for agents)

1. Read `AGENTS.md` and the relevant canonical docs (starting at [../README.md](../README.md)).
2. Select the matching workflow (e.g., new feature, bug fix, architecture change) and role(s).
3. Activate the relevant skill(s) by name; follow their workflow and quality checklist.
4. Stop and ask when a decision in [../open-questions.md](../open-questions.md) is open or an
   action requires approval (see "When to ask for human approval" in `AGENTS.md`).
5. Validate with `make validate` and report exactly what ran.

## Avoiding duplication and orchestration overhead

- Do not copy root rules into skills, roles, or workflow files; reference them.
- Roles are responsibility lenses, not separate agents that must be spawned. Use one agent/person
  wearing multiple roles for small tasks; involve multiple roles only when scope genuinely crosses
  boundaries (e.g., architecture + security).
- Skills are consolidated; check [skills-index.md](skills-index.md) before adding a new one.
- Tool-specific rule files (`.cursor/rules`, `.github/instructions`) are added only for verified
  path-scoping needs; see [platform-support.md](platform-support.md).
