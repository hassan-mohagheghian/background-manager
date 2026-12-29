# Reliability and Recovery Model

> Status: Draft design. Guarantees are design intent only until implemented and verified by tests.

## Guarantee vocabulary (strict)

| Term | Meaning here |
| --- | --- |
| **At-least-once delivery** | A claimable step/attempt may be retried after lease expiry/failure; work is not silently dropped once durably recorded |
| **Idempotent operation** | Repeating an operation with the same idempotency key has the same effect as executing it once, within its documented boundary |
| **Effectively-once business outcome** | Business-level deduplication achieved via idempotency + DB constraints/policies; not a delivery guarantee |
| **Exactly-once** | **Not claimed** across arbitrary external systems, networks, or workers |

## Mechanisms

### Durable state and transactions

- Execution state, step/attempt state, lease metadata, idempotency records, and appended events are
  persisted in PostgreSQL.
- Each lifecycle transition that changes state appends its corresponding event in one transaction
  where feasible; if a transaction commits state, the event is present (no silent divergence).
- On failure, transactions roll back; writes are retried safely where idempotent.

### Leases and heartbeats

- Workers claim eligible work by acquiring a time-bounded lease (conditional update/row lock).
- Workers renew the lease via heartbeat; renewal must check current ownership/fencing token.
- If heartbeat stops, lease expires and the scheduler makes the work eligible again.
- Stale workers must not commit results after losing their lease (fencing token/version check
  enforced in the same conditional write).

### Retries

- Failure classification: retryable vs terminal; policy defines max attempts, base/max delay,
  jitter, and eligibility.
- Retry creates a new attempt (same logical step/execution) with an audit event; backoff is
  persisted (next eligible time) rather than sleeping blindly in memory.
- Retries are bounded; exhaustion leads to `Failed` or `DeadLettered` per policy.

### Idempotency and duplicate prevention

- Creation and side-effecting steps accept idempotency keys; a unique record maps key + scope +
  request hash to the stored result; mismatched payload with same key is rejected.
- External side effects require confirmation events for verification; the platform does not assume
  external APIs are idempotent unless declared.

### Concurrency and ordering

- Multiple workers/servers coordinate through PostgreSQL constraints/locks, not process-local state.
- Per-execution ordering is guaranteed by event sequence; only lease holder may append attempt-
  scoped results.
- Concurrency limits/backpressure and dead-letter inspection/requeue are planned; exact policies
  are open.

## Failure scenarios and expected behavior

| Scenario | Expected behavior |
| --- | --- |
| Worker crashes mid-step | Lease expires; work reclaimed; retry policy applies; idempotent side effects prevent duplicates |
| DB temporarily unavailable | Operations fail/retry with bounded backoff; no acknowledged write lost; worker heartbeats fail safely (lease may expire) |
| Network timeout calling external API | Outcome recorded as unknown/timeout; retry policy/idempotency decides next action; verification can require confirmation |
| Duplicate client submission | Same idempotency key returns existing execution/result; conflicting payload rejected |
| Stale worker finishes late | Conditional commit fails due to fencing token; result ignored/logged; no duplicate state transition |
| Server restarts | Stateless server resumes; work state/leases live in PostgreSQL |
| Retry storm/backlog | Bounded retries, backoff+jitter, concurrency/backpressure controls; dead-letter preserves failures for inspection |

## Open reliability decisions

- Exact lease/heartbeat timing defaults, fencing token design, and polling vs notification mechanism.
- Transaction isolation level and lock strategy per operation.
- Idempotency boundary for external APIs and retention duration of keys.
- Backpressure/concurrency-limit policy per tenant/definition.
