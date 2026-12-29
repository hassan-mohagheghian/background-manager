# Roadmap

> Status: Draft. Milestone details and acceptance criteria live in
> [engineering/development-plan.md](engineering/development-plan.md). Dates are intentionally
> omitted until validation and implementation capacity are known.

## Phases

0. **Pre-implementation preparation (current)** — validate problem/market, complete competitive
   research, finalize MVP use case(s), architecture decisions, engineering standards,
   repository/agent workspace, API/SDK direction, testing strategy, skill/learning plan.
1. **Foundation** — Go module layout, config/logging/errors, PostgreSQL migration tooling,
   domain model/state machine, event store/ledger skeleton, basic API server health/lifecycle,
   Docker Compose dev environment, CI/validation.
2. **Durable execution & recovery** — scheduler/worker, leases/heartbeats, retries/backoff,
   idempotency records, crash recovery, cancellation/timeouts, integration + fault tests.
3. **Observability & replay** — structured execution traces, tool/LLM call recording with
   redaction, replay from recorded events without side effects, replay comparison + tests.
4. **Verification & evidence** — verification rule engine + reports, append-only ledger hash
   chain + integrity verification, manifest/export, audit tests.
5. **SDKs & integrations** — Python SDK, Go SDK, first framework/use-case integration,
   examples, developer documentation.
6. **Self-hosted release** — Docker/Compose packaging, operational docs, security review,
   backup/restore/retention, release checklist, versioning.

## Decision gates

- Gate A (end of phase 0): market/competitive evidence supports building; MVP use case selected;
  API transport and initial scope approved.
- Gate B (end of phase 2): reliability tests prove lease/retry/recovery behavior.
- Gate C (before public release): security review, redaction/tenant isolation decision, evidence
  trust model documented, no unsupported guarantee claims.

## Explicitly deferred

Features in [out-of-scope.md](out-of-scope.md) stay deferred until evidence justifies an ADR.
