# Technical Design (Pre-Implementation)

> Status: Pre-implementation design notes. No implementation code, DDL, or final API/schema is
> approved. This document consolidates key technical decisions and points to detailed docs.

## Core domain entities (conceptual)

- **ExecutionDefinition / Version** — versioned identity/contract for work being executed.
- **Execution** — a tracked run; status, definition version, inputs, metadata, parent/child link.
- **Step / Attempt** — logical work unit and each leased try; ownership/lease/heartbeat/error data.
- **Event** — immutable record in the execution ledger (see [../architecture/event-model.md](../architecture/event-model.md)).
- **RecordedOperation** — captured tool/LLM/external call request/response used for replay.
- **IdempotencyRecord** — key + scope + request hash + stored result.
- **Approval** — human decision record for human-in-the-loop steps.
- **VerificationRule / VerificationReport** — versioned rules and immutable evaluation results.
- **EvidenceManifest** — hash root/version/signature metadata for export/integrity verification.

## Execution state machine (proposed summary)

`Pending → Running ↔ Waiting (approval/callback) → Succeeded | Failed | Canceled | DeadLettered`,
with retry transitions back to `Pending` and explicit requeue from `DeadLettered`. Every transition
validated by domain code and recorded with an event in the same transaction where feasible.
Details and open state-name questions: [../architecture/execution-lifecycle.md](../architecture/execution-lifecycle.md).

## Persistence and transactions

- PostgreSQL via pgx/pgxpool; repositories implement domain-defined interfaces.
- State transition + event append + lease/fencing checks happen in explicit transactions.
- Append-only events protected by application logic and (where feasible) DB privileges; schema
  details are deferred until an implementation milestone (no DDL now).
- Conceptual entities/constraints/index principles: [../architecture/data-model.md](../architecture/data-model.md).

## Worker communication protocol (open)

Options to evaluate (not decided): polling PostgreSQL for claimable work; leasing via
`UPDATE ... WHERE ...`/`FOR UPDATE SKIP LOCKED`; optional `LISTEN/NOTIFY`; or API/stream-based
dispatch. MVP working hypothesis is PostgreSQL-based claiming/leases because it avoids extra
infrastructure. Requirements: lease token/fencing, heartbeat, idempotent result commit, graceful
shutdown, bounded concurrency. Decision required before implementation of worker/scheduler.

## Retry and recovery algorithm (outline)

1. Attempt fails or lease expires → record attempt failure/lease expiration event.
2. Compute retry policy (max attempts, retryable classification, backoff+jitter, next eligible
   time) → if retryable and budget remains, transition execution to `Pending`/schedule retry.
3. Else mark `Failed` or `DeadLettered` per policy and record terminal event.
4. Claiming loop selects eligible `Pending` work in deterministic/bounded batches and acquires a
   time-bounded lease; heartbeat renews only while lease is still owned.
5. Stale workers cannot commit due to lease/fencing token check.

## Concurrency model (outline)

- Cross-process coordination through PostgreSQL constraints/locks; no reliance on in-memory locks.
- Per-execution serialization of attempt results via lease/fencing; per-execution event sequence
  assigned transactionally.
- Worker concurrency limits and backpressure to be defined (open).

## Idempotency strategy (outline)

- Client/step-provided idempotency key scoped to tenant/execution/operation as designed.
- Unique constraint on key+scope; store request hash and result reference; same key + same hash
  returns existing result; same key + different hash is rejected.
- External side effects are only considered idempotent when declared/verified; confirmation events
  support verification. No exactly-once claim.

## Replay / verification / evidence

- Replay: recorded-event/responses by default, opt-in audited controlled re-execution; see
  [../architecture/replay-design.md](../architecture/replay-design.md) and ADR-0006.
- Verification: read-only rule evaluation over recorded facts; outcomes `pass/fail/error/
  not_applicable`; see [../architecture/verification-engine.md](../architecture/verification-engine.md).
- Evidence: append-only ledger, canonical hash chain, manifests/exports, optional signatures; see
  [../architecture/evidence-integrity.md](../architecture/evidence-integrity.md).

## Edge cases to design/test

Duplicate submissions; payload mismatch on reused idempotency key; stale worker commit after lease
loss; external call timeout with unknown outcome; cancellation during in-flight call; crash between
side effect and event append; concurrent writers to one execution; replay with missing/redacted
recordings; definition version drift; event schema evolution; large payload limits; clock skew;
tampering with events/manifest; verification rule evaluator errors.

## Open technical decisions

See [../open-questions.md](../open-questions.md). Do not finalize schemas/protocols in code without
resolving or explicitly deciding them.
