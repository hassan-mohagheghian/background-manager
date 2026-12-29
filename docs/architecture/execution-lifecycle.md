# Execution Lifecycle

> Status: Proposed state machine for planning; exact state names and transitions require
> technical design review (see [../open-questions.md](../open-questions.md)).

## States (proposed)

```mermaid
stateDiagram-v2
  [*] --> Pending
  Pending --> Running: worker acquires lease
  Running --> Waiting: approval / external callback required
  Waiting --> Running: approval/timeout/callback recorded
  Running --> Succeeded: all steps complete
  Running --> Pending: retryable failure / lease expired
  Running --> Failed: terminal failure policy
  Running --> Canceled: cancel requested
  Pending --> Canceled: cancel requested
  Waiting --> Canceled: cancel requested
  Waiting --> Failed: wait timeout policy
  Running --> DeadLettered: retries exhausted / non-retryable
  Pending --> DeadLettered: retries exhausted
  Succeeded --> [*]
  Failed --> [*]
  Canceled --> [*]
  DeadLettered --> [*]
```

Execution-level state is distinct from **step/attempt** state. Retries create new attempts; the
execution may return to `Pending` between attempts. Dead-letter requeue (if implemented) is an
explicit transition back to `Pending` with an audit event.

## Transition rules (proposed)

- Every transition is validated by the domain state machine and persisted with an appended event
  in the same transaction where feasible.
- Terminal states (`Succeeded`, `Failed`, `Canceled`, `DeadLettered`) do not transition except via
  an explicit administrative requeue transition with actor/reason recorded.
- Lease expiry while `Running` does not immediately fail the execution; it makes the attempt
  reclaimable/failed by lease and schedules retry per policy.
- Cancellation is best-effort for running external calls; the recorded state reflects the actual
  observed outcome (e.g., tool completed after cancel request).

## Ownership and attempts

- Each attempt records worker identity, lease id/expiry, heartbeat timestamps, started/finished
  timestamps, and outcome/error classification.
- Only the current lease holder may commit attempt results; fencing tokens/conditional updates
  prevent stale workers from writing results after lease loss (design to be detailed).

## Metadata and versioning

- Execution stores definition type/reference and definition version plus input/metadata.
- Lifecycle events carry schema version; history is never rewritten when definitions change.

## Open points

- Exact states (e.g., separate `Queued` vs `Pending`, `TimedOut` vs `Failed`) and timeout semantics.
- Step dependency model (sequential vs DAG vs imperative step recording).
- Whether `Waiting` is execution-level or step-level only.
