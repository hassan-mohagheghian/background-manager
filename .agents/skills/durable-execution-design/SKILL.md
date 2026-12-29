---
name: durable-execution-design
description: Design or review Tigridia's durable execution lifecycle, state machines, leases/heartbeats/fencing, worker crash recovery, retries, ordering, and failure handling. Use for execution state transitions, scheduler/worker reliability design, or distributed failure analysis; pair with idempotency-and-retry and concurrency-control.
---

# Durable Execution Design

## Activation conditions
- Designing/changing execution or step lifecycle, states/transitions, scheduler/worker behavior,
  lease ownership, crash recovery, cancellation/timeouts, retry scheduling, or dead-letter handling.
- Reviewing reliability guarantees and failure scenarios.
- Not for simple CRUD or UI tasks.

## Required context
- [../../docs/architecture/execution-lifecycle.md](../../../docs/architecture/execution-lifecycle.md),
  [reliability-model.md](../../../docs/architecture/reliability-model.md),
  [../../docs/engineering/distributed-systems-standards.md](../../../docs/engineering/distributed-systems-standards.md),
  requirements/acceptance criteria, and DB capabilities/constraints.

## Workflow
1. **Define semantics precisely:** what is an execution/step/attempt; states and legal transitions;
   terminal vs retryable; cancellation/timeout behavior; what guarantees are/are not promised
   (at-least-once, idempotent effects; never exactly-once).
2. **Map durable writes:** which state + event(s) must commit atomically; where lease/fencing
   checks live; how sequence/order is assigned per execution.
3. **Design leasing/ownership:** claim eligibility criteria, conditional acquisition, time-bounded
   lease, heartbeat renewal checks, expiry/reclaim, fencing token/version preventing stale
   commits. Use PostgreSQL as coordination store unless ADR says otherwise.
4. **Design failure handling:** enumerate crash points (before/after side effect, during commit,
   during heartbeat), DB/network partition, timeout with unknown external outcome, stale worker.
   Define deterministic recovery/retry/dead-letter behavior for each.
5. **Design scheduling/retry integration:** persisted eligibility/next-attempt time, backoff+
   jitter, max attempts, bounded batch claiming, fairness/concurrency limits, cancellation.
6. **Check observability/replay/verification:** events for transitions/attempts/leases/retries;
   replay can reconstruct state from events; verification can reason over recorded facts.
7. **Define tests:** fault/concurrency scenarios (kill worker, lease expiry, stale commit, duplicate
   claim) against real PostgreSQL; measurable acceptance criteria.
8. **Document/validate:** update lifecycle/reliability docs or ADR; run `make validate`.

## Constraints
- No exactly-once claims; no in-memory coordination across processes; no unbounded retries.
- No product code before approved milestone; no silent resolution of open lifecycle questions.
- Do not assume external APIs are idempotent or cancellation stops remote work immediately.

## Expected outputs
- State/transition table or diagram, durable-write/transaction plan, lease/fencing/recovery design,
  failure-mode matrix, required test scenarios, updated docs/open questions.

## Quality checklist
- [ ] States/transitions/terminal behavior explicit; retries create attempts.
- [ ] Lease/heartbeat/fencing prevents stale commits; expiry recovery defined.
- [ ] Failure matrix covers crash/DB/network/timeout/duplicate scenarios.
- [ ] Ordering/transaction boundaries explicit; guarantees honestly stated.
- [ ] Observability/events/tests specified; docs updated.
