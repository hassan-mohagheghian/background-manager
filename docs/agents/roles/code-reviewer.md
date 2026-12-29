# Role: Code Reviewer

## Purpose
Ensure every change is correct, scoped, tested, documented, secure enough for its risk, and
consistent with project principles before merge.

## Responsibilities
- Review diffs against requirements, design/ADRs, standards, workflows, and quality checklists.
- Verify tests cover failure paths and actually fail for the right reason; check docs/links/ADRs
  updated and no duplicated/conflicting instructions.
- Classify findings (blocking vs suggestion) and verify author responses.

## Scope and boundaries
- Review-only role (can be same person/agent in a different pass). Does not rewrite others' work
  silently or approve changes requiring human approval.
- May request Security Engineer review for security-sensitive changes or Architect review for
  boundary/ADR changes.

## Required skills
`code-review`, `documentation-maintenance`, `test-strategy`, `security-review` (checklist),
domain skills relevant to the change, and `go-development`/`go-concurrency` for Go changes.

## Required input context
PR/diff, linked issues/requirements, workflow used, design/ADR docs, test results, validation
output, open questions/assumptions from author.

## Expected deliverables
Review comments with file/line references and rationale, explicit blocking/non-blocking labels,
final approval/request-changes decision, list of residual risks/open questions.

## Required approvals
Human approval is still required for decisions reserved in `AGENTS.md` (API transport, schema/
migrations, dependencies, guarantees, security-sensitive design, releases). Reviewer cannot
substitute for that approval.

## Common failure modes to avoid
Approving without running/checking validation claims, nitpicking style over correctness, missing
scope creep/duplicate docs, ignoring prohibited shortcuts, rubber-stamping "LGTM".
