---
name: implementation-planning
description: Turn a Tigridia request into a scoped, verifiable plan with files to change, approach, validation steps, risks, approvals, and open questions before editing. Use for non-trivial features, docs changes, refactors, investigations, or any work spanning multiple files; not for trivial single-line fixes.
---

# Implementation Planning

## Activation conditions
- Any non-trivial task (multi-file change, new feature, schema/API change, investigation, refactor)
  before editing begins.
- A user request is ambiguous, touches open decisions, or requires approvals.
- Not needed for a trivial typo/link fix with obvious validation.

## Required context
- The user request/acceptance criteria, `AGENTS.md`, relevant docs/ADRs, open questions, current
  milestone in `docs/engineering/development-plan.md`, and the matching workflow/skill(s).
- Current repo state (`git status`, relevant files) so the plan matches reality.

## Workflow
1. **Clarify goal and constraints:** restate outcome, scope boundaries, out-of-scope items,
   requirements/IDs, and any open decisions. If a required decision is open or approval is needed,
   stop and ask before planning implementation detail.
2. **Orient:** identify affected docs/packages/skills/roles/workflow; read only what is relevant.
   Check existing patterns and avoid duplicating canonical content.
3. **List change plan:** files/directories to create/modify/delete with purpose; approach and key
   design choices; explicit non-goals.
4. **Plan validation:** exact commands/checks (e.g., `make validate`, later build/test/race/vet),
   docs/link checks, tests to add (success + failure paths), and evidence to report.
5. **Identify risks/unknowns:** assumptions, security/sensitive-data concerns, reliability/replay/
   verification impacts, migration/compatibility risks, approvals needed (per `AGENTS.md`).
6. **Keep it small:** choose the smallest coherent vertical change; split follow-ups instead of
   drive-by refactors. Include rollback/recovery notes where relevant.
7. **Confirm and execute:** present the plan briefly to the user for non-trivial/uncertain tasks;
   then follow the plan and update it if findings change scope.
8. **Close out:** report what changed, validation run/results, and remaining open questions.

## Constraints
- Do not start product implementation before an approved milestone; no assumptions presented as
  facts; no unapproved dependencies/infra/schemas/API decisions.
- Do not skip planning for large changes; do not over-plan trivial changes.

## Expected outputs
- Concise plan containing: goal/scope, files/approach, validation plan, risks/approvals/open
  questions; then a final summary after execution.

## Quality checklist
- [ ] Scope/non-goals and acceptance criteria clear.
- [ ] Affected canonical docs/skills identified; no duplication.
- [ ] Validation commands and failure-path tests listed.
- [ ] Risks/assumptions/approvals/open decisions explicit.
- [ ] Smallest coherent change chosen; follow-ups separated.
