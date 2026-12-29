---
name: fault-injection-testing
description: Design and run fault-injection tests in Tigridia for worker crashes, DB disconnects, network timeouts, stale leases, duplicate submissions, partial failures, and recovery paths. Use to prove reliability claims with automated failure scenarios rather than mocks-only happy paths.
---

# Fault Injection Testing

## Activation conditions
- A reliability/recovery guarantee needs proof (crash recovery, leases, retries, idempotency,
  DB/network failures, partial failures, cancellation/timeouts).
- Reviewing whether tests cover failure windows.
- Not for normal unit tests without failure/recovery semantics.

## Required context
- [../../docs/engineering/testing-strategy.md](../../../docs/engineering/testing-strategy.md),
  [../../docs/architecture/reliability-model.md](../../../docs/architecture/reliability-model.md),
  failure-mode matrix, test harness capabilities, and the specific claim to prove.

## Workflow
1. **State the claim and failure window:** e.g., "worker killed after side effect before event
   commit → recovery without duplicate effect." Define expected observable outcome and bound.
2. **Choose realistic injection mechanism:** real process kill/restart, pause/stop container,
   terminate DB connections/restart PG, proxy/latency/timeout injection, clock/lease expiry via
   injected time where appropriate, concurrent duplicate requests. Prefer real processes/PG over
   in-memory fakes for core reliability semantics; use tripwires to detect forbidden calls/effects.
3. **Control determinism:** use barriers/hooks to pause at the exact window (not random sleeps),
   unique DB state per test, bounded timeouts, cleanup of processes/containers.
4. **Assert invariants:** no lost acknowledged writes, no duplicate idempotent side effect, stale
   commit rejected, lease reclaimed within documented bounds, events complete/unbroken, no orphan
   locks/goroutines, recovery events recorded.
5. **Test recovery limits:** retries exhausted/dead-letter, unknown external outcome, DB
   unavailable during heartbeat, cancellation in-flight.
6. **Run and record evidence:** exact commands/environment/duration; ensure tests fail when the
   protection is removed/weakened where practical; run repeatedly/under race for flakiness.
7. **Document gaps:** if a failure cannot be injected cheaply, state what is untested rather than
   claiming proof. Update docs/open questions and `make validate`.

## Constraints
- Do not claim reliability from mocks-only tests or from a single happy-path rerun.
- Do not add heavy infrastructure/services without approval; keep harness runnable locally/CI.
- Never leave background processes/containers/data behind; bound test runtime.

## Expected outputs
- Fault-injection test scenarios/harness, pass/fail evidence with commands/environment, mapping
  claim → test, documented untested windows, updated docs.

## Quality checklist
- [ ] Claim and failure window explicit; injection deterministic/realistic.
- [ ] Assertions cover invariants and bounds, not just "no error".
- [ ] Tests fail without protection where practical; cleanup/isolation solid.
- [ ] Run repeatedly; flakiness addressed; evidence recorded.
- [ ] Untested gaps documented honestly.
