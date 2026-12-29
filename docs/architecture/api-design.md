# API Design Principles

> Status: Principles only. Transport (HTTP/REST vs gRPC) is open (see
> [decisions/0005-api-transport-open.md](decisions/0005-api-transport-open.md)). No endpoint
> contract is finalized; do not invent endpoints in implementation without an approved design.

## Principles

1. **Contract-first:** Versioned schemas (OpenAPI or protobuf) are checked in under `api/` before
   handlers; SDKs and docs derive from or are validated against them.
2. **Capability-oriented resources:** Expose executions, steps/attempts, traces/events,
   replays, verification rules/reports, and evidence exports as stable resources/operations.
3. **Stable IDs and explicit versions:** Execution/event/rule IDs are opaque strings (e.g., UUID/
   ULID—TBD); definition and rule versions are pinned on each request/record.
4. **Idempotent creation:** Client-supplied idempotency keys supported for create/action requests;
   semantics and scope documented.
5. **Explicit state and errors:** Responses use documented machine-readable error codes, stable
   status enums, and actionable messages; never leak internal stack traces.
6. **Async by nature:** Long-running operations return references/status rather than blocking;
   streaming/wait options evaluated with transport choice.
7. **Pagination and filtering:** List endpoints use cursor pagination and bounded page sizes;
   trace retrieval supports ordering/filtering without unbounded scans.
8. **Safety by default:** Replay/verify operations are side-effect-free unless an explicit,
   audited controlled re-execution mode is requested. Authn/authz and tenant scoping apply to
   every operation.
9. **Backwards compatibility:** Additive changes preferred; breaking changes require a new API
   version and migration/deprecation notes.
10. **No internal leakage:** API contracts do not expose PostgreSQL-specific structures unless
    intentionally part of a documented portability boundary.

## Operations expected at MVP (capability level, not final routes)

- create execution; get execution state; list executions; cancel execution
- retrieve structured trace/events; retrieve recorded operation details (redacted per policy)
- request replay; compare replay vs original; request controlled re-execution (explicit opt-in)
- define/version verification rules; run verification; retrieve verification reports
- request/export evidence manifest and verify integrity
- health/readiness endpoints for operating the server

Final transport, authentication, routing, pagination, error envelope, and schema naming remain
open (see [../open-questions.md](../open-questions.md) and
[../design/api-sdk-design.md](../design/api-sdk-design.md)).
