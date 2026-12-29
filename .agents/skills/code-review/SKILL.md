---
name: code-review
description: Review Tigridia changes (code, docs, skills, config) for correctness, tests, scope, security, documentation, and adherence to project principles and workflows. Use when reviewing a PR/diff, self-reviewing before submission, or checking a change against requirements; includes Go-specific review checks.
---

# Code Review

## Activation conditions
- Reviewing a pull request/diff or self-reviewing before submission.
- Checking whether a change meets requirements/workflow completion criteria.
- Not for authoring new features (use planning/domain skills first).

## Required context
- Diff/patch, linked requirement/issue, workflow used, design/ADR docs, author's assumptions/open
  questions, validation commands/results, and relevant standards/skills (Go, PostgreSQL, security,
  replay/verification/evidence as applicable).
- Follow `docs/agents/workflows/code-review.md` for the full process.

## Workflow
1. **Understand intent/scope:** compare diff to stated goal and workflow; flag scope creep,
   drive-by refactors, unapproved dependencies/infrastructure, or speculative code.
2. **Check correctness/design:** domain invariants/state transitions, package boundary direction,
   execution vs events/replay/verification separation, error handling/wrapping, context
   propagation/cancellation, goroutine ownership/shutdown, resource cleanup, DB
   transactions/isolation/locking/index correctness, race/deadlock risks.
3. **Check tests:** meaningful assertions/invariants; failure/recovery/negative paths; real
   PostgreSQL/process semantics where required; no skipped/faked/flaky tests; regression test for
   bugs; `-race`/benchmarks where relevant.
4. **Check security/privacy:** no secrets/real payloads; redaction in logs/events/errors; authz/
   tenant scoping; input/size limits; trust-claim accuracy (no exactly-once/deterministic-LLM/
   proof-of-truth overclaims); dependency review for new deps.
5. **Check docs/consistency:** canonical docs/ADRs/open questions updated; links valid; no
   duplicated/conflicting instructions; FR/NFR traceability; keyboard/formatting/standards
   adherence.
6. **Verify validation:** confirm author actually ran relevant commands and reported results; run
   applicable checks yourself when feasible.
7. **Report findings:** file/line, blocking vs non-blocking, rationale, concrete suggestion;
   distinguish facts/assumptions/questions. Re-review revisions; approve only when criteria met.
8. **Escalate reserved approvals:** human approval required for API transport, schema/migrations,
   dependencies, guarantees, security-sensitive design, releases.

## Constraints
- Do not rubber-stamp or rewrite others' work silently; do not approve without checking validation
  and tests; never waive prohibited shortcuts.
- Review comments should be specific and actionable; prioritize correctness/security over style
  nits.

## Expected outputs
- Review findings list (severity, location, rationale, fix), validation confirmation, approval/
  request-changes decision, residual risks/open questions.

## Quality checklist
- [ ] Scope matches intent; no speculative/unapproved changes.
- [ ] Correctness/concurrency/DB/error/lifecycle checked.
- [ ] Tests prove failure paths; real semantics not mocked away; validation verified.
- [ ] Security/privacy/trust claims checked.
- [ ] Docs/links/ADRs updated; reserved approvals escalated.
- [ ] Findings clear with blocking/non-blocking classification.
