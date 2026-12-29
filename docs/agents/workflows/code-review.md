# Workflow: Code Review

## Trigger
A pull request/change is ready for review, or an author self-reviews before requesting review.

## Roles and skills
- Role: Code Reviewer (plus domain reviewers e.g., Security Engineer, Data Engineer, Architect).
- Skills: `code-review`, `documentation-maintenance`, domain skills, `security-review` when
  sensitive, `go-development`/`go-concurrency` for Go, `test-strategy`.

## Steps
1. **Understand intent:** read linked issue/requirements, workflow used, design/ADR, PR description,
   author's assumptions/open questions.
2. **Check scope:** diff matches intent; no drive-by refactors, duplicate docs, speculative code,
   unapproved dependencies/infra.
3. **Verify correctness/design:** domain invariants, boundaries (execution/events/replay/
   verification), error handling, context/cancellation, concurrency/races, resource cleanup,
   DB transaction/locking/index correctness.
4. **Check tests:** meaningful assertions, failure/recovery paths covered, real PostgreSQL where
   semantics matter, no skipped/flaky/fake tests, validation actually run.
5. **Check security/privacy:** secrets, redaction, authz/tenant scoping, input limits, sensitive
   logs/exports, dependency review if new deps.
6. **Check docs/claims:** canonical docs/ADRs updated; links valid; claims backed by evidence;
   assumptions/open questions explicit.
7. **Report findings:** blocking vs non-blocking, file/line, rationale, suggested fix; verify
   revisions; final decision with residual risks.

## Validation and completion criteria
- Review covers framework, domain, testing, security, docs, scope criteria above.
- Blocking findings resolved or explicitly waived by authorized human.
- Validation results confirmed; required human approvals present.
- Approval/request-changes recorded with rationale.

## Human approvals
Reviewer cannot approve reserved decisions (API transport, schemas/migrations, dependencies,
guarantees, security-sensitive design, releases); escalate to a human maintainer.
