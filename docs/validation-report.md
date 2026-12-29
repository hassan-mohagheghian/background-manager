# Workspace Validation Report

- **Date:** 2026-12-29
- **Scope:** Documentation, AI-agent workspace, skills, roles, workflows, and workspace validation
  tooling only. No product code, migrations, SDK implementations, or deployable services exist.
- **Validator:** `make validate` → `python3 scripts/validate_workspace.py` (stdlib-only), plus
  `python3 -m py_compile scripts/validate_workspace.py`.

## Checks performed and results

| Check | Result | Notes |
| --- | --- | --- |
| Required files/directories exist and are non-empty | Pass | Root instructions, product/architecture/design/engineering docs, roles, workflows, ADRs, contract placeholders, validation tooling, CI workflow |
| Canonical skill library format | Pass | 28 skills in `.agents/skills/<name>/SKILL.md`; YAML frontmatter has `name` matching directory, valid format/length, description ≤1024 chars; required sections present; numbered workflow; checklist items |
| Claude Code skill compatibility layout | Pass | `.claude/skills/<name>` entries are relative symlinks → `../../.agents/skills/<name>`; resolved `SKILL.md` exists; no physical duplicate skill directories |
| Requested skill coverage/consolidation | Pass | 38 requested skills mapped/consolidated into 28; mapping table in [agents/skills-index.md](agents/skills-index.md); every skill is referenced in the index |
| Roles | Pass | 9 role charters under [agents/roles/](agents/roles/README.md), each with responsibilities, required skills, inputs/context, deliverables, boundaries/approvals; all listed in roles README |
| Workflows | Pass | 8 workflows under [agents/workflows/](agents/workflows/README.md), each with validation/completion criteria and human approvals |
| Relative Markdown links | Pass | All relative links across Markdown files resolve to existing files (fenced code/inline code excluded) |
| Markdown sanity | Pass | Balanced code fences; valid UTF-8; no short/stub docs flagged by validator |
| Root/agent instruction files | Pass | `AGENTS.md` concise (under 200 lines), `CLAUDE.md` imports `@AGENTS.md`, Copilot instructions reference `AGENTS.md`; no duplicated rule blocks |
| Platform verification log | Pass | [agents/platform-support.md](agents/platform-support.md) records official source URLs and verification date 2026-12-29 for shared/Codex/Claude/Cursor/Copilot formats |
| Validator script syntax | Pass | `python3 -m py_compile scripts/validate_workspace.py` succeeded |
| Final validator run | Pass | `make validate`: 114 Markdown files checked, 28 skills checked, all checks passed |

### Final validation command output (summary)

```text
$ make validate
python3 scripts/validate_workspace.py
Validated workspace at <repo-root>
Markdown files checked: 114
Skills checked: 28

All workspace checks passed.
```

## What could not be verified

- **Runtime loading in actual agent tools:** Codex CLI, Claude Code, Cursor, and GitHub Copilot were
  not installed/invoked in this environment, so end-to-end loading of `AGENTS.md`, `.claude/skills`
  symlinks, and platform skill discovery was not executed. Formats were verified against official
  documentation on 2026-12-29 only; commands/UI behavior may vary by version.
- **Windows symlink behavior:** `.claude/skills/` uses symlinks; Windows checkouts may need
  `core.symlinks`/Developer Mode or WSL. Not tested.
- **External URLs:** Official platform source URLs are cited from fetching on 2026-12-29. Competitor
  URLs in [competitive-analysis.md](competitive-analysis.md) are research starting points, not
  validated claims, and were not all programmatically link-checked.
- **Cursor rules documentation consistency:** the fetched Cursor rules page referenced "Grok Build"
  surfaces; `.cursor/rules` was intentionally not created to avoid duplicating `AGENTS.md`. Confirm
  directly against your installed Cursor version if path-scoped `.mdc` rules become necessary.
- **Product build/tests/race detector/benchmarks:** not applicable because no implementation,
  schema, SDK, or deployable service exists (and product code is prohibited in this phase). No
  performance or reliability claim has been implemented or verified.
- **Product/market claims:** market gap and differentiation remain unvalidated hypotheses; no user
  interviews or completed competitor research are recorded yet.

## Corrections made during validation

- Corrected skill-to-document relative link depth (`../../../docs/...` from `.agents/skills/<name>/`).
- Fixed a malformed link in `docs/user-personas.md`.
- Updated the validator to allow expected skill symlinks while rejecting physical duplicate copies.
- Added missing index links for the ADR template and this validation report.

## Unresolved decisions (do not silently resolve; full list in [open-questions.md](open-questions.md))

- API transport: HTTP/REST vs gRPC (ADR-0005 Open).
- MVP use case selection (UC-1 long-running agent vs UC-4 payment/financial vs UC-6 HITL).
- Project name/license/final governance; "Tigridia" is provisional.
- Worker communication protocol and execution definition format/versioning model.
- Authn/authz model, multi-tenancy scope, retention/redaction policy, key management/signing options.
- Verification rule expression format/safety model; replay call-identity binding for parallel steps.
- Market validation and competitive differentiation evidence.

## Next steps

1. Complete [competitive-analysis.md](competitive-analysis.md) with primary sources/dates and
   conduct persona interviews; update [market-gap-analysis.md](market-gap-analysis.md).
2. Select MVP use case(s); resolve ADR-0005 (API transport) and worker protocol; record decisions.
3. Review/approve proposed architecture/docs and choose license/final name.
4. Obtain human approval for Milestone 1 in [engineering/development-plan.md](engineering/development-plan.md)
   before any product code or schema/migrations are written.
5. Optionally smoke-test agent loading locally (Codex, Claude Code, Cursor, Copilot) and record
   versions/results in [agents/platform-support.md](agents/platform-support.md).
