# Distributed Systems Standards

> Status: Mandatory design standards for reliability-related work. All guarantees must be stated
> precisely and backed by tests; no exactly-once claims across arbitrary external systems.

## Delivery semantics

- Assume **at-least-once** delivery/execution for work that can be retried; design operations to be
  idempotent where duplicate attempts are possible. Document where duplicates are merely minimized,
  not prevented.
- Distinguish at-least-once delivery, idempotent operations, and effectively-once business
  outcomes via idempotency keys + constraints + confirmation events. Never advertise exactly-once
  without a formally defined boundary and evidence.

## Idempotency

- Every externally-triggered state change/side-effecting step needs an idempotency key contract
  (scope, request hash, stored result) unless explicitly non-idempotent and protected otherwise.
- Enforce dedup with DB unique constraints/atomic inserts; handle concurrent duplicate requests
  (same key in flight) explicitly. Reject same key with different payload.

## Retries and timeouts

- All network/DB/external calls have timeouts/deadlines via context; no unbounded waits.
- Retry only retryable/transient failures with bounded attempts, exponential backoff + jitter,
  and persisted next-eligible time; classify permanent failures separately. Avoid retry storms;
  ensure operations are idempotent before automatic retry of side effects.
- Record each retry/attempt and failure reason in execution history. Dead-letter after exhaustion
  per policy with safe inspection/requeue path.

## Leases, heartbeats, fencing

- Leases are time-bounded ownership records in durable storage; heartbeat renewal is conditional
  on still owning the lease. Lease expiry makes work reclaimable.
- Every result commit must be fenced (lease id/fencing token/version conditional update) so a
  stale worker cannot overwrite newer state/events. Heartbeat failure means stop/avoid committing
  unless ownership confirmed.

## Failure recovery and ordering

- Design for crash at any point: durable state + idempotent retries + transactional state/event
  writes. Test crash windows explicitly (before/after side effect, during DB commit).
- Do not depend on wall-clock monotonicity across processes; use DB/server time for lease/
  scheduling comparisons where consistency matters, tolerate clock skew, and make ordering
  explicit (per-execution event sequence; no global ordering guarantee).
- External side effects with unknown outcomes (timeout) must not be blindly retried if not
  idempotent; record unknown/confirmation events and let verification/policy handle.

## Concurrency, limits, backpressure

- Coordinate across processes via PostgreSQL constraints/locks, not in-memory locks.
- Bound worker concurrency, batch sizes, queues, and trailing tasks; propagate cancellation and
  deadlines; handle slow consumers via backpressure rather than unbounded memory growth.
- Avoid lock contention hot spots; use `SKIP LOCKED`/partial indexes where appropriate and
  benchmark; handle serialization/deadlock retries idempotently.

## Observability of reliability

- Emit metrics/events for claims, lease expiries, retries, dead-letters, stale commits rejected,
  timeouts, and recovery actions. Make failure/recovery behavior testable via fault injection.
- Any reliability claim in docs/PRs must cite the test that proves it.
