# Event Model

> Status: Proposed conceptual model. Exact JSON schema, field names, and canonical hashing format
> are unresolved and must be specified before implementation.

## Role

Events are the canonical, append-only record of execution history. Observability traces, replay,
verification, and evidence are derived from them. Logs are operational telemetry, not the source
of truth.

## Event envelope (proposed fields)

| Field | Purpose |
| --- | --- |
| `event_id` | Globally unique event identifier |
| `execution_id` | Execution this event belongs to |
| `sequence` | Per-execution monotonically increasing order (assigned by store) |
| `type` | Namespaced event type, e.g. `execution.created`, `step.started`, `tool.call.completed`, `llm.call.recorded`, `retry.scheduled`, `approval.recorded`, `verification...`? (verification results are separate records) |
| `schema_version` | Version of this event type's payload schema |
| `occurred_at` | When the event happened (source/worker clock) |
| `recorded_at` | When the store accepted the event |
| `attempt_id` / `step_id` | Optional linkage to step/attempt |
| `actor` / `source` | `api`, `worker:<id>`, `system`, `human:<id>` |
| `correlation` | Trace/request identifiers for diagnostics |
| `payload` | Type-specific structured data |
| `payload_hash` | Hash of canonical payload for integrity |
| `prev_hash` / `hash` | Chain linkage (see [evidence-integrity.md](evidence-integrity.md)) |

## Event categories (proposed)

- **Execution lifecycle:** created, lease acquired/renewed/expired, state transitioned, canceled,
  retry scheduled, dead-lettered, requeued.
- **Step/attempt:** step started/completed/failed, attempt started/failed.
- **External interactions:** `tool.call.recorded`, `llm.call.recorded`, `external.call.recorded`
  containing redacted/complete request-response data needed for replay.
- **Human interaction:** approval requested/recorded, input provided, wait timed out.
- **Replay/verification/evidence:** replay started/completed/mismatch, controlled re-execution
  requested, verification requested (results stored separately from execution events or as
  clearly typed records—unresolved).

## Ordering and concurrency

- Events for one execution are ordered by store-assigned `sequence`; concurrent writers must not
  create gaps/conflicts silently.
- Cross-execution global ordering is not guaranteed.
- Writes are append-only; correction is represented by a new event referencing the earlier one,
  never by update/delete (except retention/archival policy TBD).

## Schema evolution

- Event payloads are versioned; consumers tolerate unknown fields and ignore unknown event types
  where safe.
- Additive changes are preferred; breaking payload changes require a new schema version and
  documented migration/replay compatibility rules.
- Definition version is recorded separately so replay knows which logic produced the events.

## Sensitive data

Payloads may contain prompts, tool arguments, or PII. The event model must support configurable
redaction/encryption references rather than assuming raw storage. Exact policy is unresolved.

## Replay binding

Recorded nondeterministic operation results (LLM/tool/external responses) must be addressable by
execution + step/attempt + deterministic call index/identity so replay returns the original result
in order. See [replay-design.md](replay-design.md).
