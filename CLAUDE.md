@AGENTS.md

## Claude Code notes

- Canonical project instructions live in `AGENTS.md`; do not add duplicate rules here.
- Project skills are in `.claude/skills/` (symlinks to `.agents/skills/`). Invoke them by name,
  e.g. `/architecture-design`, `/go-testing`, `/code-review` for the library in this repository.
- If a skill is not listed, run `/reload-skills` or restart the session.
