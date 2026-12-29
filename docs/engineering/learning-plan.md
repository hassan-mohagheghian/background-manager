# Learning Plan

> Status: Planning guide aligned with [skill-matrix.md](skill-matrix.md) and
> [development-plan.md](development-plan.md). Run learning in parallel with docs tasks; do not
> start product implementation until Gate A in the development plan is approved.

## Phase L0 — Go foundations (before/with milestone 1)

- Official Go tour/Effective Go, Go Code Review Comments, modules/layout.
- Practice: context-aware worker pool with `errgroup`, graceful shutdown, wrapped errors, table
  tests + `-race`. Checkpoint: code review against [go-standards.md](go-standards.md).

## Phase L1 — PostgreSQL & transactions (before milestone 1–2)

- MVCC, transaction isolation, constraints/indexes, `pgx`/`pgxpool`.
- Practice: integration test with real PostgreSQL covering state+event transaction rollback/commit;
  reproduce and explain a lost update; write an `EXPLAIN ANALYZE` note for an indexed vs full scan.
- Checkpoint: explain READ COMMITTED vs REPEATABLE READ/SERIALIZABLE and choose per operation.

## Phase L2 — Leases, concurrency, idempotency (before milestone 2)

- Row locking, `FOR UPDATE SKIP LOCKED`, conditional updates/fencing, unique constraints,
  retries/backoff+jitter, dead-letter.
- Practice: two-worker claim/lease/fencing simulation; duplicate-submission concurrent test;
  stale worker commit rejection test.
- Checkpoint: articulate at-least-once vs idempotent vs effectively-once with boundaries.

## Phase L3 — Events, replay, verification, evidence (before milestone 3–4)

- Event envelopes/ordering/schema evolution; canonical serialization/hash chains/signature basics;
  deterministic replay and recorded-response binding; rule evaluation/schema validation.
- Practice: hash-chain tamper test matrix; toy workflow replay with tripwire proving zero live
  calls; rule evaluator with pass/fail/error/not_applicable fixtures.

## Phase L4 — Observability, security, load (before milestone 3–6)

- OpenTelemetry Go SDK/Prometheus practices; redaction/secret handling/threat modeling; pprof and
  load-testing methodology.
- Practice: instrument server/worker with trace + low-cardinality metrics; threat-model
  replay/evidence export; benchmark claim/append path with reproducible harness.

## Phase L5 — Python SDK & agent integration (before milestone 5)

- Python async/tool-call interception for selected framework; API/SDK contracts; recording/replay
  hooks with redaction.
- Practice: toy agent execution recorded and replayed without live LLM/tool calls.

## Learning rules

- Prefer official docs/primary sources over blog posts; record source URL + date when a learning
  outcome informs a decision.
- Each phase ends with an exercise artifact (test/design note/threat model), not just reading.
- Do not claim a skill as "learned" without a practical exercise or PR evidence.
- Stop and ask for human review when a skill gap affects a core reliability/security guarantee.
