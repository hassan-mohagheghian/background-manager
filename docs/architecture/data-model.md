# Data Model

> Status: Conceptual/logical model only. No SQL DDL or migrations are written at this stage.
> Final schema, column types, indexes, and constraints are an implementation deliverable.

## Entities (proposed)

```mermaid
erDiagram
  EXECUTION_DEFINITION ||--o{ EXECUTION_DEFINITION_VERSION : has
  EXECUTION_DEFINITION_VERSION ||--o{ EXECUTION : instantiated_as
  EXECUTION ||--o{ STEP : contains
  EXECUTION ||--o{ ATTEMPT : has
  STEP ||--o{ ATTEMPT : attempted_by
  EXECUTION ||--o{ EVENT : records
  EXECUTION ||--o{ RECORDED_OPERATION : captures
  EXECUTION ||--o{ IDEMPOTENCY_KEY : uses
  EXECUTION ||--o{ APPROVAL : requires
  VERIFICATION_RULE ||--o{ VERIFICATION_REPORT : evaluated_in
  EXECUTION ||--o{ VERIFICATION_REPORT : verified_by
  EXECUTION ||--o{ EVIDENCE_MANIFEST : exported_as
  WORKER ||--o{ ATTEMPT : leases
```

| Entity | Key fields (conceptual) | Notes |
| --- | --- | --- |
| Execution definition + version | id, name, version, schema/contract, created_at | Version pinning is required for replay |
| Execution | id, definition ref/version, status, input payload/ref, metadata, parent_execution_id, created/updated/finished timestamps | Parent-child enables sub-executions; payload storage/redaction TBD |
| Step | id, execution_id, name/type, ordinal/dependencies, status, input/output refs | Step model details open |
| Attempt | id, execution_id, step_id, worker_id, lease_id, lease_expires_at, heartbeat_at, status, error classification, started/finished | Fencing/lease validation required |
| Worker | id, identity/metadata, last heartbeat, status | Registration semantics open; may be derived |
| Event | event_id, execution_id, sequence, type, schema_version, payload, hashes, timestamps | Append-only ledger; unique (execution_id, sequence) |
| Recorded operation | id, execution_id, attempt_id/step_id, operation type (llm/tool/external), call index/key, request/response refs, redaction state, timestamps | Used by replay; may also be embedded in events—decision open |
| Idempotency key | scope/owner, key, request hash, result ref, created_at | Unique constraint prevents duplicate effects; boundary rules open |
| Approval | id, execution_id, step_id, required role/actor, status, decision actor/time, expiry | Human-in-the-loop records |
| Verification rule + report | rule id/version/spec, execution id, rule ref, outcome, explanation, facts refs, created_at | Reports immutable; rule versioning required |
| Evidence manifest | id, execution_id, event range/hash root, signature ref, format version, exported_at | See [evidence-integrity.md](evidence-integrity.md) |

## Relational constraints and indexing principles

- Unique constraints for idempotency keys, `(execution_id, sequence)` on events, and
  `(execution_id, name)` or equivalent step identity where applicable.
- Foreign keys for ownership integrity; cascading deletes are prohibited for audit-trail entities.
- Indexes designed around dominant queries: list executions by status/time, fetch trace by
  execution+sequence, claim eligible work by status/next_eligible_at/lease_expiry, lookup
  recorded operations by execution/step/call key, reports by execution/time.
- Transaction boundaries align state change + event append; exact transaction scripts are design
  deliverables.

## Storage/retention considerations

- Large payloads may be stored out-of-line (reference + hash), strategy TBD.
- Append-only event retention vs privacy deletion is an open policy question; evidence integrity
  requirements must be reconciled with deletion/redaction obligations.
