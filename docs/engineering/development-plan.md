# Development Plan (Milestone-Based)

> Status: Pre-implementation plan. **No milestone may begin implementation until its gate/approval
> is explicitly given by a human maintainer.** Each milestone prioritizes a small working vertical
> slice over broad architecture. Acceptance criteria are measured by automated tests where feasible.

## Milestone 0 — Validation & Preparation (current)

- **Objective:** Validate the product hypothesis and produce an implementation-ready spec/agent
  workspace.
- **Features/tasks:** complete competitor research with primary sources; persona interviews; select
  1–2 MVP use cases; resolve/record ADR-0005 (API transport) and other open questions needed for
  milestone 1; maintain docs/standards/skills/roles/workflows; validate workspace.
- **Required knowledge:** product research, architecture basics, distributed-systems concepts.
- **Dependencies:** none.
- **Deliverables:** completed [competitive-analysis.md](../competitive-analysis.md) /
  [market-gap-analysis.md](../market-gap-analysis.md), updated [mvp-scope.md](../mvp-scope.md),
  ADRs, validation report.
- **Acceptance:** market evidence supports proceeding (or plan revised); MVP use case(s) chosen;
  Gate A approved; `make validate` passes.

## Milestone 1 — Foundation & Durable Skeleton

- **Objective:** Establish production-shaped Go/PostgreSQL foundation with one vertical lifecycle
  slice.
- **Features/tasks:** Go module/repo layout wiring (`cmd/`, `internal/app`), config/logging/error
  conventions, pgxpool + migration tooling and first schema (executions/events minimal), domain
  execution state machine, transactional create/get/cancel with event append, API contract for
  create/get/cancel (transport decided in ADR-0005), health/readiness, Docker Compose local dev,
  CI checks (fmt/vet/test/race/validate).
- **Required knowledge:** Go, PostgreSQL transactions/migrations, API design, testing strategy.
- **Dependencies:** Gate A, API transport ADR, schema design review, migration tool decision.
- **Deliverables:** runnable server + PostgreSQL, first migration(s), API/SDK contract draft,
  unit/integration tests, updated docs/ADRs.
- **Acceptance:** create execution persists atomically with creation event; get returns state;
  cancel obeys state machine; invalid transitions rejected; migrations tested on fresh DB;
  integration tests with real PostgreSQL pass; `go test -race`/`vet` clean.

## Milestone 2 — Durable Execution, Scheduler, Worker, Recovery

- **Objective:** Execute leased work reliably with crash recovery, retries, idempotency, and
  concurrency control.
- **Features/tasks:** scheduler claim loop + leases/heartbeats/fencing; worker runtime + graceful
  shutdown; step/attempt model; retry policies/backoff/jitter/dead-letter; idempotency key records
  and duplicate prevention; cancellation/timeouts; concurrency limits/backpressure basics; fault/
  concurrency test harness.
- **Required knowledge:** distributed systems, DB concurrency/locking, Go concurrency/context,
  fault-injection testing.
- **Dependencies:** Milestone 1.
- **Deliverables:** worker/scheduler packages, reliability tests (crash, stale worker, duplicate
  submission, DB disconnect, timeout), runbook for local demo.
- **Acceptance:** kill worker mid-step → recovery within bounded lease/retry interval; concurrent
  duplicate submissions produce one execution/effect; stale lease commits rejected; idempotent
  side effect not duplicated; retries bounded and observable; tests pass repeatedly under race.

## Milestone 3 — Observability & Deterministic Replay

- **Objective:** Make executions traceable and replayable from recorded events without live
  side effects by default.
- **Features/tasks:** structured trace query API; recorded tool/LLM/external call model +
  redaction hooks; replay engine reconstructing state/executing workflow logic against recorded
  responses with call identity binding; missing-recording errors; replay comparison report;
  explicit audited controlled re-execution flag; OpenTelemetry traces + Prometheus metrics.
- **Required knowledge:** event ledger, replay/event-sourcing, OpenTelemetry/Prometheus, Go
  testing.
- **Dependencies:** Milestone 2, recording schema design, redaction policy.
- **Deliverables:** trace/replay API + tests (including live-call tripwire), observability
  instrumentation, replay design docs updated with actual binding scheme.
- **Acceptance:** replay reproduces recorded step outcomes with zero live LLM/external calls;
  missing recording fails explicitly; state reconstruction matches persisted trace; traces/metrics
  observable locally; no secrets in telemetry/logs (redaction tests).

## Milestone 4 — Verification & Evidence Integrity

- **Objective:** Evaluate declared rules over recorded facts and provide tamper-evident audit
  export.
- **Features/tasks:** verification rule definitions/versioning + evaluator (assertions/schema/
  invariants/approvals/tool permissions as scoped), immutable reports with pass/fail/error/
  not_applicable, read-only guarantee; append-only event enforcement, canonical hash chain,
  integrity verification, manifest + export/verify CLI/API, optional signing design; tamper tests.
- **Required knowledge:** verification/rule engines, cryptographic hashing/canonicalization,
  PostgreSQL constraints, security review.
- **Dependencies:** Milestone 3, trust model decision, signature/key decision.
- **Deliverables:** verification + evidence packages, rule/report API, export/verify flow, tests
  for tamper/verification failures.
- **Acceptance:** verification failure does not mutate execution status; reports reproducible for
  fixed snapshot/rule version; hash chain detects modify/delete/reorder/truncate with first broken
  event; export verifies offline; trust assumptions documented; security review completed.

## Milestone 5 — SDKs & First Integration

- **Objective:** Make the platform usable from Python agent workflows and Go services.
- **Features/tasks:** Python SDK (execution create/query/trace/replay/verify), Go SDK, recording
  hooks/instrumentation, first framework/internal integration per selected MVP use case, examples,
  SDK docs/versioning.
- **Required knowledge:** API/SDK design, Python async/agent frameworks, Go libraries, replay
  recording hooks.
- **Dependencies:** Milestone 3–4 (and Milestone 2); stable enough API contract.
- **Deliverables:** SDK packages, one end-to-end example (record → crash/recover → trace → replay →
  verify → evidence export), SDK docs.
- **Acceptance:** example runs via Docker Compose; SDK operations covered by integration tests
  against real server; recorded replay makes no live calls; developer can follow docs without
  reading internals.

## Milestone 6 — Self-Hosted Release Hardening

- **Objective:** Produce a trustworthy self-hosted release candidate.
- **Features/tasks:** Docker images/Compose reference deployment, migration/upgrade/backup/restore
  docs, config/secret guidance, TLS/reverse-proxy notes, retention policy, security/supply-chain
  review, load/soak test report, release/versioning checklist, install docs, license/final name.
- **Required knowledge:** deployment/operations, security/supply chain, performance testing.
- **Dependencies:** Milestones 1–5.
- **Deliverables:** release candidate artifacts, ops docs, security review, benchmark report,
  release notes/known limitations.
- **Acceptance:** clean-machine Compose install works from docs; upgrade/migration path tested;
  backup/restore tested; security checklist passed; reproducible load metrics documented without
  overclaiming; known limitations/open questions listed.

## Cross-milestone rules

- Every milestone updates docs/ADRs and traces implemented behavior to FR/NFR IDs.
- No milestone adds Kafka/Redis/Kubernetes/microservices without an approved ADR.
- If an acceptance criterion cannot be met, do not weaken the test/claim silently—document and ask.
