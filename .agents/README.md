# Canonical Agent Workspace

- `skills/` is the canonical, tool-agnostic Agent Skills library (Agent Skills open standard,
  `agentskills.io`). Each skill is `<name>/SKILL.md`.
- Codex reads `.agents/skills/` natively. GitHub Copilot supports `.agents/skills/` as a project
  skill location. Claude Code reads `.claude/skills/`, where each entry is a symlink to the matching
  directory here—edit the canonical file only.
- Platform verification details and dates are in [docs/agents/platform-support.md](../docs/agents/platform-support.md).
