# Core Components

> Status: Draft responsibilities mapped to planned repository packages.
> Dependency direction: transport/storage/features → `internal/execution` domain; avoid cycles.

| Component / package | Responsibility | Must not |
| --- | --- | --- |
| `cmd/tigridia-server` | Process entrypoint: config, wiring, start/stop HTTP/gRPC server and background coordinators | Contain domain logic |
| `cmd/tigridia-worker` | Process entrypoint: config, wiring, run worker loop, graceful shutdown | Contain domain logic |
| `internal/app` | Composition root / dependency injection wiring, lifecycle orchestration | Become a god package with business rules |
| `internal/api` | Transport handlers, request validation, DTO mapping, authn/authz hooks, error mapping | Leak storage models or business invariants |
| `internal/execution` | Core domain: execution/step/attempt entities, state machine, lifecycle transitions, invariants, definition version references | Import transport/storage implementations; perform I/O directly |
| `internal/scheduler` | Eligibility/claiming logic, lease acquisition/renewal/expiry, retry scheduling/backoff decisions, fairness/concurrency limits | Execute user steps/call external APIs |
| `internal/worker` | Worker runtime: claim loop, heartbeat loop, step execution, cancellation handling, recording tool/LLM/external call results | Bypass domain transitions or write events outside recorder |
| `internal/events` | Event model, validation, recorder API, event store interface, event schema versioning, ordering rules | Silently drop events; perform in-place updates |
| `internal/storage/postgres` | pgx repositories, transaction boundaries, migrations execution, constraints/indexes/queries | Contain domain policy decisions |
| `internal/replay` | Reconstruct state from recorded events, serve recorded operation results to replay runs, compare original vs replay, opt-in controlled re-execution flags | Invoke live external/LLM calls by default; mutate historical events |
| `internal/verification` | Rule definitions/versions, evaluator, report generation; read-only over recorded facts | Change execution state/history; treat verification failure as execution failure automatically |
| `internal/evidence` | Hash chaining/canonicalization, integrity verification, manifests, optional signing, evidence export, audit history queries | Claim proof of business correctness; store secret keys unsecurely |
| `internal/observability` | Logging, OpenTelemetry tracing/metrics, Prometheus exposition, redaction helpers | Use unbounded metric labels; log raw sensitive payloads |
| `api/openapi`, `api/proto` | Versioned API contracts (transport TBD) | Diverge from documented API principles |
| `sdk/go`, `sdk/python` | Client SDKs for create/query/trace/replay/verify flows | Import Go `internal/` packages; invent API capabilities |
| `migrations` | Ordered SQL migrations for PostgreSQL | Rewrite history or be edited after being applied in shared environments |
| `tests/*` | Integration, concurrency, fault, replay test suites | Depend solely on mocks for reliability claims |

## Key boundaries

- **Execution vs verification:** verification receives immutable recorded facts and rule versions;
  it never mutates execution state and its results are reported separately.
- **Replay vs re-execution:** replay consumes recorded events/responses; controlled re-execution is
  an explicit separate mode with audit events.
- **Scheduler vs worker:** scheduler decides *what/when can run*; worker *runs it* and reports
  results; DB constraints/leasing—not in-memory locks—coordinate across processes.

## Deferred components

Adapters for specific agent frameworks, dashboards/UIs, object storage for large payloads, and
retention/archival workers are not MVP components until validated (see [../out-of-scope.md](../out-of-scope.md)).
