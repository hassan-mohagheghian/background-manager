---
name: debugging
description: Systematically reproduce, diagnose, and fix bugs/incidents in Tigridia using evidence, hypotheses, instrumentation, and regression tests rather than guessing. Use for failing tests, unexpected behavior, crashes, data inconsistencies, or reliability incidents.
---

# Debugging

## Activation conditions
- A bug, failing test, crash, unexpected behavior, data inconsistency, or incident follow-up.
- Not for greenfield feature design or style questions.

## Required context
- Expected vs actual behavior, reproduction steps/environment/version, logs/traces/events/error
  output, relevant code/docs/ADRs, and any recent changes. Follow `docs/agents/workflows/bug-fix.md`
  for the full process.

## Workflow
1. **Reproduce and capture evidence:** create the smallest reliable reproduction; record exact
   commands/inputs/outputs and environment; avoid changing multiple variables at once.
2. **Check the spec first:** determine whether behavior violates docs/requirements or the docs are
   wrong. Do not assume code is wrong or spec is right without checking.
3. **Form ranked hypotheses:** list plausible causes; choose cheap discriminating checks; inspect
   relevant paths/state/logs (DB queries, events, goroutine state/pprof if Go concurrency).
4. **Instrument narrowly if needed:** add temporary logs/tests/diagnostics (never commit secrets or
   leave debug noise); use debugger/pprof/race detector where appropriate.
5. **Prove root cause:** explain the causal chain with evidence; verify it explains all observed
   symptoms, not just one.
6. **Assess blast radius:** other call sites/affected data/security or reliability implications.
7. **Add a failing regression test** that isolates the bug; fix minimally in the right layer
   (domain/persistence/transport) without weakening tests, redaction, or guarantees.
8. **Verify and document:** regression test now passes; related tests/race checks pass; run
   `make validate`; update docs/ADRs if spec was ambiguous; list follow-ups/open questions.

## Constraints
- Do not guess-and-check by piling speculative edits; do not mask symptoms (retry blindly, widen
  timeout) without root cause; do not skip tests or edit them to hide failure.
- Do not commit temporary instrumentation/secrets/real payloads.

## Expected outputs
- Root-cause explanation with evidence, minimal fix, failing-then-passing regression test,
  validation results, doc updates (if needed), residual risks/follow-ups.

## Quality checklist
- [ ] Reliable reproduction and recorded evidence.
- [ ] Root cause proven (not guessed); symptoms fully explained.
- [ ] Regression test fails before fix and passes after.
- [ ] Minimal fix in correct layer; no guarantee/test weakening.
- [ ] Validation run/reported; docs/ADRs updated if spec changed.
