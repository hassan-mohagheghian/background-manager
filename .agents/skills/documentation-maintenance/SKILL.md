---
name: documentation-maintenance
description: Keep Tigridia's canonical docs, ADRs, links, status labels, and agent workspace files consistent and updated when behavior, interfaces, decisions, or processes change. Use after feature/architecture/process changes or when fixing broken links, stale assumptions, and duplicated content.
---

# Documentation Maintenance

## Activation conditions
- Any change to behavior, interfaces, guarantees, decisions, workflows, skills, roles, or project
  structure.
- Reviewing/fixing broken links, stale status labels, duplicated/conflicting instructions.
- Not for prose polish that doesn't affect accuracy/consistency.

## Required context
- Change/PR summary and affected canonical docs; [../../docs/README.md](../../../docs/README.md),
  [../../docs/open-questions.md](../../../docs/open-questions.md), ADR index, and validation tool
  (`scripts/validate_workspace.py`).

## Workflow
1. **Identify affected canonical docs:** map change → product/architecture/design/engineering/agent
   docs and ADRs; link instead of duplicating. Check whether behavior/interfaces/guarantees changed.
2. **Update single source of truth:** edit canonical doc/ADR; avoid copying rules into multiple
   places (skills/roles/AGENTS should reference not duplicate). Keep root `AGENTS.md` concise.
3. **Maintain status/evidence:** mark facts vs hypotheses vs open questions; keep links to sources
   and verification dates for platform/technical claims; update `docs/open-questions.md` and ADR
   statuses; don't claim unverified compatibility/benchmarks.
4. **Keep navigation/link integrity:** update `docs/README.md` index, role/skill/workflow indexes,
   and relative links; Mermaid diagrams should stay valid/simple.
5. **Keep agent files consistent:** if adding/renaming a skill, update
   `docs/agents/skills-index.md` and create/refresh `.claude/skills/<name>` symlink; if adding a
   tool-specific file, verify official format and update `docs/agents/platform-support.md`.
6. **Avoid duplication/contradiction:** search for repeated rule wording and replace with links;
   verify conflicting statements (e.g., guarantees, replay semantics, approval rules).
7. **Validate:** run `python3 scripts/validate_workspace.py` / `make validate`; fix broken links,
   frontmatter, missing files; record what was checked.
8. **Report:** summarize docs changed, reason, validation results, unresolved questions.

## Constraints
- Do not rewrite `proposal.md`; it is historical input. Do not delete/rename docs/skills/ADRs without
  human approval. Do not invent decisions or retroactively change ADR history (supersede instead).

## Expected outputs
- Updated canonical docs/ADRs/indexes/links, validation output, list of changed files and any
  remaining open questions/stale sections.

## Quality checklist
- [ ] Affected canonical docs/ADRs updated; no duplicated conflicting rules.
- [ ] Facts/hypotheses/open questions and source/date evidence kept accurate.
- [ ] Links/indexes/platform log/symlinks updated as needed.
- [ ] `proposal.md` untouched; no invented decisions.
- [ ] Validation passes and is reported.
