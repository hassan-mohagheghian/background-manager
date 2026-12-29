---
name: test-strategy
description: Plan and review Tigridia's testing approach, including unit/integration/concurrency/fault/replay/evidence coverage, real-PostgreSQL integration harnesses, acceptance criteria, and traceability to requirements. Use when planning tests for a milestone or feature, setting up integration test harnesses, or reviewing test coverage quality; use fault-injection-testing for failure-scenario execution details.
---

# Test Strategy

## Activation conditions
- Planning/validating tests for a feature/milestone or reviewing whether tests prove requirements.
- Designing integration test harness/fixtures (real PostgreSQL/server/worker processes).
- Not for writing a single unit test only (but can guide it).

## Required context
- [../../docs/engineering/testing-strategy.md](../../../docs/engineering/testing-strategy.md),
  requirements/acceptance criteria, architecture/reliability/replay/verification designs, and
  current test infrastructure. Product code/tests do not exist yet; this skill plans and later
  reviews/guides them.

## Workflow
1. **Map requirements to tests:** list each acceptance criterion/FR/NFR and the test level(s) that
   prove it; explicitly note what cannot be automated and why.
2. **Choose levels thoughtfully:** pure unit tests for logic/math; real PostgreSQL integration
   tests for transactions/locks/constraints; multi-process/concurrency tests for leases/claims;
   fault injection for crash/network windows; replay tripwire tests for side-effect isolation;
   evidence mutation tests for integrity. Avoid mocks replacing semantics under test.
3. **Design integration harness:** provisioning Postgres/Compose or testcontainers (decide with
   approval), migration application, isolated per-test state/unique IDs, process start/stop for
   server/worker, bounded timeouts, cleanup even on failure, CI/local reproducibility.
4. **Define determinism rules:** no sleep-based sync, injected clocks for scheduling/lease logic,
   deterministic IDs/fixtures, bounded eventually helpers; handle inherently asynchronous waits.
5. **Define negative/failure-path coverage:** duplicate submissions, stale worker, DB disconnect,
   timeout, missing recordings, unauthorized/redacted access, tamper, verification fail/error.
6. **Define acceptance/exit criteria:** what must pass (commands, race detector, test matrix) and
   evidence to record in PR/validation report; traceability table requirement IDs → tests.
7. **Review tests for quality:** meaningful assertions/invariants, regression relevance, flakiness
   handling (fix/quarantine with tracked issue, never silent skip), runtime bounds.
8. **Document/validate:** update testing docs/matrix; run available checks (currently `make
   validate` for workspace).

## Constraints
- Never weaken/delete tests or claims to get green; do not claim reliability from happy-path only.
- No product test harness/code before approved milestone; no heavy unapproved infrastructure.
- Property/load tests must have bounded runtime and clear purpose.

## Expected outputs
- Test plan/matrix (criterion → level → test), integration harness design, determinism/cleanup
  rules, negative-case coverage, exit criteria, traceability and open questions.

## Quality checklist
- [ ] Every acceptance criterion mapped to meaningful tests/levels.
- [ ] Real PostgreSQL/process semantics preserved; fakes only at true boundaries.
- [ ] Deterministic/isolated/bounded tests with cleanup; no sleep sync.
- [ ] Failure/negative/security/replay/integrity cases included where relevant.
- [ ] Exit criteria/commands/evidence defined; docs updated.
