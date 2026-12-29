# Non-Functional Requirements

> Status: Draft. Numeric targets below are provisional planning targets unless marked
> "to be validated"; they must be confirmed with benchmarks/load tests in implementation
> milestones. Do not present them as achieved benchmarks.

## NFR-1 Reliability

- **NFR-1.1** Execution state and events MUST survive process crash and database reconnect without
  silent loss of acknowledged writes.
- **NFR-1.2** Recovery from an expired worker lease SHOULD be automatic and bounded by lease TTL
  and scheduler polling intervals.
- **NFR-1.3** Retry behavior MUST be bounded and observable; no unbounded retry loops by default.
- **NFR-1.4** Guarantee language MUST match implementation; use "at-least-once", "idempotent",
  or "effectively-once business outcome" precisely and document boundaries.

## NFR-2 Durability and integrity

- **NFR-2.1** Committed events MUST be append-only; modifications after commit are prohibited by
  the application and, where feasible, by database privileges/triggers.
- **NFR-2.2** Hash chain verification MUST detect single-event modification/deletion/reordering
  under the documented trust model. Trust limitations MUST be documented alongside the feature.
- **NFR-2.3** Backups/restore procedures MUST be documented for self-hosted deployments.

## NFR-3 Observability

- **NFR-3.1** The core engine MUST emit structured logs with correlation identifiers (execution/
  step/attempt/trace) and MUST NOT log secrets or unredacted sensitive payloads by default.
- **NFR-3.2** OpenTelemetry traces/metrics SHOULD cover API, scheduler, worker, event recorder,
  replay, and verification boundaries (see [architecture/observability.md](architecture/observability.md)).
- **NFR-3.3** Metric labels MUST keep cardinality bounded (no execution IDs or raw URLs as labels).

## NFR-4 Performance and scalability (provisional targets to validate)

- **NFR-4.1** MVP single-node server/worker with PostgreSQL is the initial target; horizontal
  scaling via multiple stateless workers/server instances MUST NOT require schema redesign.
- **NFR-4.2** Execution creation/state reads SHOULD be bounded by indexed PostgreSQL queries; no
  unbounded full-table scans on hot paths. Targets (p95 latency, throughput, max trace size) are
  **to be validated** in the performance milestone; see
  [architecture/scalability.md](architecture/scalability.md).
- **NFR-4.3** Large payloads MUST have documented size limits and storage/retention strategy.

## NFR-5 Security and privacy

- **NFR-5.1** The system MUST validate and authorize all API input; tenant/namespace isolation
  design is required before multi-tenant use.
- **NFR-5.2** Secrets MUST NOT be stored in repo or logs; deployment secrets injection is the
  operator's responsibility.
- **NFR-5.3** Sensitive fields MUST support redaction/encryption-at-rest options as defined in
  [architecture/security-model.md](architecture/security-model.md).
- **NFR-5.4** Dependencies MUST be pinned, reviewed, and tracked for vulnerabilities/licensing.

## NFR-6 Maintainability and portability

- **NFR-6.1** Core engine in Go using standard library where practical; minimal dependencies;
  no additional infrastructure (Redis/Kafka/etc.) unless justified by an approved ADR.
- **NFR-6.2** Self-hosted deployment via Docker/Compose; Kubernetes not required initially.
- **NFR-6.3** Documentation, ADRs, and tests are required parts of every behavioral change.
- **NFR-6.4** Solo-developer maintainability is a design constraint: prefer a modular monolith,
  not microservices.

## NFR-7 Testability

- **NFR-7.1** Reliability claims MUST be backed by automated integration/concurrency/fault tests
  where feasible (see [engineering/testing-strategy.md](engineering/testing-strategy.md)).
- **NFR-7.2** Replay MUST be tested for isolation from live side effects/LLM calls.
- **NFR-7.3** Go code MUST pass `go test -race` for concurrency-sensitive packages once code exists.

## NFR-8 Developer experience

- **NFR-8.1** Public APIs and SDKs SHOULD be discoverable, versioned, and documented with
  examples before a stable release.
- **NFR-8.2** Errors SHOULD be actionable and carry stable machine-readable codes.
