# Workflows

Use the workflow matching the task type. Every workflow requires the common steps below plus its
specific steps. If a task spans multiple workflows, run the stricter approval path (e.g., a new
feature touching schema follows both new-feature and database-change).

## Common steps (all workflows)

1. Read `AGENTS.md`, relevant docs/ADRs, open questions, and the matching skill(s).
2. Use the `implementation-planning` workflow to scope the change (files, approach, validation,
   risks, approvals).
3. If a required decision is open or human approval is needed, stop and ask before editing.
4. Implement/change docs in small increments; update canonical docs/ADRs with behavior/interface/
   decision changes.
5. Run `make validate` plus any milestone-specific checks; report exact commands/results.
6. Self-review with `code-review` skill/workflow; list assumptions and unresolved questions.

## Workflows

| Workflow | Use when |
| --- | --- |
| [new-feature.md](new-feature.md) | Adding/changing product capabilities or scaffolding |
| [bug-fix.md](bug-fix.md) | Investigating/fixing incorrect behavior |
| [architecture-change.md](architecture-change.md) | Changing components, boundaries, protocols, guarantees, ADRs |
| [database-change.md](database-change.md) | Schema, index, query, transaction, migration changes |
| [security-sensitive-change.md](security-sensitive-change.md) | Authn/z, secrets, redaction, evidence/crypto, sensitive data, dependencies |
| [performance-optimization.md](performance-optimization.md) | Improving measured performance/scalability or setting targets |
| [code-review.md](code-review.md) | Reviewing a PR/change |
| [release-preparation.md](release-preparation.md) | Preparing a release/self-hosted artifact |

## Completion rules

- A workflow is complete only when its completion criteria are met and validation results are
  reported. "Code compiles" or "docs updated" alone is not completion.
- No workflow permits skipping tests for reliability claims or weakening guarantees to pass.
