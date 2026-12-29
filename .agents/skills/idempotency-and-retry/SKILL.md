---
name: idempotency-and-retry
description: Design or review idempotency keys, duplicate prevention, retry policies, bounded exponential backoff with jitter, failure classification, and dead-letter handling for Tigridia. Use when adding retries/side effects/dedup or investigating duplicate execution and retry storms.
---

# Idempotency and Retry

## Activation conditions
- Adding/changing retries, timeouts, backoff, dead-letter, retry classification, idempotency keys,
  duplicate submission handling, or side-effecting steps.
- Investigating duplicate effects, retry storms, or lost work after failures.
- Not for purely read-only operations with no retry semantics.

## Required context
- [../../docs/architecture/reliability-model.md](../../../docs/architecture/reliability-model.md),
  [../../docs/engineering/distributed-systems-standards.md](../../../docs/engineering/distributed-systems-standards.md),
  operation semantics (is the external API idempotent? what confirms success?), data model/
  constraints, and task requirements.

## Workflow
1. **Classify the operation:** read vs side-effecting; can it be retried safely? Is the external
   system idempotent, or must Tigridia prevent duplicate calls/effects with keys + confirmation?
   State the boundary of the guarantee (never exactly-once).
2. **Define idempotency contract:** key scope (tenant/execution/step/operation), request hash
   comparison, stored result/reference, retention; enforce dedup with a DB unique constraint and
   atomic insert/upsert—not check-then-insert.
3. **Handle concurrent duplicates/in-flight requests:** returning existing result vs conflict/
   in-progress response; mismatched payload with reused key must be rejected.
4. **Define failure taxonomy:** retryable transient (network timeout/5xx/lock conflict) vs terminal
   (validation/business error) vs unknown external outcome; map to policy.
5. **Design retry policy:** max attempts, base/max delay, exponential backoff + jitter, persisted
   next-eligible time; bounded; emit attempt/scheduled events; avoid retry storms via caps/
   backpressure. Request timeouts/cancellation on every attempt.
6. **Design dead-letter/exhaustion:** terminal state, stored failure context, inspection/requeue
   path with audit (if in scope); unknown-outcome side effects require confirmation/verification,
   not blind retries.
7. **Test:** concurrent duplicate submissions → one effect; payload mismatch rejected; backoff/
   attempt-limit behavior; timeout/unknown outcome handling; crash between side effect and event.
8. **Validate/document:** update reliability docs/tests; run `make validate`.

## Constraints
- Never retry non-idempotent side effects blindly; never claim exactly-once delivery.
- No in-memory dedup; DB constraints must enforce uniqueness across processes.
- No unbounded retries or sleeping in request handlers to implement backoff.

## Expected outputs
- Idempotency contract/table constraints proposal, failure taxonomy + retry policy (numbers/defaults
  or explicit placeholders to validate), dead-letter/unknown-outcome handling, test plan/cases,
  updated docs.

## Quality checklist
- [ ] Operation classified; guarantee boundary stated without overclaiming.
- [ ] Key scope/hash/result/retention and DB-unique enforcement defined.
- [ ] Retry classification, bounds, backoff+jitter, persisted timing defined.
- [ ] Unknown-outcome/crash windows handled; dead-letter path defined.
- [ ] Concurrent/duplicate tests specified; docs updated.
