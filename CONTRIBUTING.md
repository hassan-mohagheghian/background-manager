# Contributing to Tigridia

Tigridia is in a pre-implementation phase. Contributions should improve the specification,
agent workspace, or validation tooling until an implementation milestone is approved.

## Before you start

1. Read [`AGENTS.md`](AGENTS.md) and the [documentation map](docs/README.md).
2. Check [open questions](docs/open-questions.md) and existing
   [ADRs](docs/architecture/decisions/README.md) so you do not silently re-decide resolved topics.
3. For larger changes, follow the relevant [workflow](docs/agents/workflows/new-feature.md) and
   open a draft PR early.

## Ground rules

- Keep changes focused and consistent with the project principles in
  [`proposal.md`](proposal.md) and [`docs/vision.md`](docs/vision.md).
- Do not add new dependencies, infrastructure, or services without a documented decision.
- Preserve the domain constraints in `AGENTS.md`; do not overstate guarantees.
- Update canonical docs rather than duplicating content across files.
- Skills live in `.agents/skills/<name>/SKILL.md`; `.claude/skills/` entries are symlinks.
  Never create a second copy of a skill.

## Development workflow

- Commits use Conventional Commit subjects (`docs(scope): ...`, `feat(scope): ...`).
- Run `make validate` before opening a pull request. CI runs the same workspace
  validation (`python3 scripts/validate_workspace.py`).
- All changes require review. Security-sensitive changes also require the security review checklist
  in [`docs/agents/workflows/security-sensitive-change.md`](docs/agents/workflows/security-sensitive-change.md).

## Reporting security issues

Do not open a public issue for vulnerabilities. Follow [`SECURITY.md`](SECURITY.md).
