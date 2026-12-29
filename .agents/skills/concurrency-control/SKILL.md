---
name: concurrency-control
description: Design or review cross-process concurrency control, locking, fencing, ordering, concurrency limits, and backpressure for Tigridia using PostgreSQL and application-level coordination. Use when multiple workers/servers may act on shared work or races/deadlocks/overload are possible.
---

# Concurrency Control

## Activation conditions
- Multiple processes/workers may access shared rows/work; designing locking, claiming, fencing,
  advisory locks, ordering, per-tenant/definition concurrency limits, or backpressure.
- Investigating deadlocks, contention, double processing, or overload.
- Not for purely single-goroutine in-process synchronization (use `go-concurrency`).

## Required context
- [../../docs/engineering/distributed-systems-standards.md](../../../docs/engineering/distributed-systems-standards.md),
  [../../docs/engineering/postgresql-standards.md](../../../docs/engineering/postgresql-standards.md),
  data model/transactions, worker/scheduler design, expected concurrency/load, and failure modes.

## Workflow
1. **Identify shared resources/races:** which rows/work items can be touched concurrently; what
   outcomes are forbidden (double claim, stale commit, lost update, interleaved event sequences).
2. **Prefer DB-enforced correctness:** constraints/conditional updates/SERIALIZABLE where needed,
   row locks or `FOR UPDATE SKIP LOCKED` for claiming, lease/fencing token checks for commits.
   Document why each choice is safe under retries/rollbacks.
3. **Define lock scope/order/duration:** short transactions; no external I/O in transactions;
   consistent lock acquisition order; handle deadlock/serialization failures with bounded
   idempotent retries.
4. **Ordering guarantees:** define per-execution sequence/order and what is explicitly unordered
   across executions; serialize sequence allocation in the same transaction.
5. **Limits/backpressure:** per-worker concurrency, per-tenant/definition limits, claim batch size,
   queue depth thresholds, timeouts, bounded retries; propagate cancellation; avoid stampedes.
6. **Handle fairness/starvation:** claiming order/fairness policy, prevent hot-row contention by
   partial indexes/`SKIP LOCKED`; measure where possible.
7. **Test with real PostgreSQL and multiple workers/goroutines:** double-claim, stale commit,
   concurrent state transitions, deadlock retry, limit enforcement; use `-race`.
8. **Document/validate:** update design docs and test evidence; run `make validate`.

## Constraints
- Never rely on in-memory locks/atomics across processes; never assume clocks are synchronized
  for lease correctness (use DB time/consistent comparison).
- Do not hold row locks across network/LLM calls.
- Do not introduce Redis/other coordination infra without approved ADR.

## Expected outputs
- Race/forbidden-outcome list, locking/fencing/transaction design, ordering + limits/backpressure
  policy, test scenarios/evidence, updated docs/open questions.

## Quality checklist
- [ ] Every forbidden race mapped to a DB/application control.
- [ ] Lock scope/order/duration/deadlock retry defined; no I/O in tx.
- [ ] Ordering/limits/backpressure/cancellation explicit.
- [ ] Multi-process/real-PG tests prove safety.
- [ ] No unapproved infrastructure; docs updated.
