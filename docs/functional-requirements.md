# Functional Requirements

> Status: Draft planning requirements. No implementation commitment until
> [mvp-scope.md](mvp-scope.md) is approved. IDs are stable references for design/tests.

## FR-1 Execution lifecycle

- **FR-1.1** The system MUST create executions with a stable identifier, type/definition
  reference, version, input payload, metadata, and ownership context.
- **FR-1.2** The system MUST persist lifecycle state transitions durably and make transitions
  explicit and validated (state machine).
- **FR-1.3** The system SHOULD support steps/tasks within an execution, including ordering,
  dependencies, and parent-child relationships.
- **FR-1.4** The system MUST support cancellation and timeouts, recording who/when/why.
- **FR-1.5** The system MUST support configurable retry policies and failure classification.
- **FR-1.6** The system SHOULD track worker ownership and execution attempts.

## FR-2 Reliability and recovery

- **FR-2.1** The system MUST persist execution and event state so it survives process restarts.
- **FR-2.2** Workers MUST acquire leases and send heartbeats; expired leases are recoverable.
- **FR-2.3** Retries MUST support bounded exponential backoff and dead-letter handling.
- **FR-2.4** The system MUST support idempotency keys/records to prevent duplicate work where
  declared idempotent, without claiming exactly-once delivery.
- **FR-2.5** State transitions and event appends that represent one logical change SHOULD be
  transactional.
- **FR-2.6** The system MUST expose enough state to distinguish retrying, failed, dead-lettered,
  cancelled, and completed executions.

## FR-3 Observability

- **FR-3.1** Every significant execution action (create, start, step, tool call, external call,
  retry, error, cancel, complete, verify) MUST produce a structured, timestamped event.
- **FR-3.2** Execution traces MUST expose inputs/outputs and errors subject to redaction policy.
- **FR-3.3** LLM-related events SHOULD record model name, prompt/response metadata (redacted as
  needed), token counts, estimated cost when available, and a link to recorded response content.
- **FR-3.4** Tool/external-call events MUST record request/response details sufficient for
  deterministic replay, subject to sensitivity rules.
- **FR-3.5** The system SHOULD expose execution, step, peer, and parent-child relationships in a
  queryable form.

## FR-4 Replay and reproducibility

- **FR-4.1** Replay MUST reconstruct execution state from recorded events/inputs without invoking
  real external side effects or LLMs by default.
- **FR-4.2** Recorded nondeterministic inputs/responses MUST be bound to the execution attempt and
  step/call identity used during original execution.
- **FR-4.3** The system MUST record the version of execution definitions used.
- **FR-4.4** The system SHOULD support comparing original and replayed outcomes and reporting
  divergence.
- **FR-4.5** Controlled re-execution MUST require explicit opt-in and MUST make repeated
  side effects visible/auditable.

## FR-5 Verification

- **FR-5.1** Users MUST be able to define verification rules (assertions, schema checks,
  invariants, policy/permission checks, approval requirements) against recorded execution data.
- **FR-5.2** Verification MUST produce a report with rule identity, inputs/facts used, outcome
  (pass/fail/error/not-applicable), and explanation.
- **FR-5.3** Verification MUST NOT mutate execution history or be treated as proof of output
  quality unless a rule explicitly evaluates output quality.
- **FR-5.4** Verification results SHOULD be reproducible and versioned with the rules used.
- **FR-5.5** Verification failures MUST support clear differentiation from execution failures.

## FR-6 Evidence and auditability

- **FR-6.1** Execution events MUST be stored append-only (no in-place edits after commit).
- **FR-6.2** The system SHOULD support hash chaining and integrity verification of event history.
- **FR-6.3** The system SHOULD support signed execution manifests/records and evidence export.
- **FR-6.4** Tamper detection MUST identify the first/contiguous affected records when evidence
  verification fails.
- **FR-6.5** Exported evidence MUST include the execution manifest, event records, verification
  reports, and integrity metadata.

## FR-7 Integrations and API/SDK

- **FR-7.1** The system MUST expose an API to create executions, query state, retrieve traces,
  request replay, and request verification results (transport TBD—see ADR-0005).
- **FR-7.2** The platform SHOULD provide a Python SDK and a Go SDK in the initial roadmap.
- **FR-7.3** Integrations SHOULD adapt existing agent frameworks/services rather than require
  rewriting them, with framework adapters deferred until MVP needs are validated.
- **FR-7.4** API contracts MUST follow [architecture/api-design.md](architecture/api-design.md).

## FR-8 Security, privacy, and operations

- **FR-8.1** Sensitive payload fields MUST be redactable and access-controlled.
- **FR-8.2** The system MUST record audit-relevant administrative and access actions eventually
  (see security model; auth/tenancy are initial MVP candidates pending validation).
- **FR-8.3** The system MUST support structured logging, metrics, and tracing hooks.

> Traceability: each requirement implemented in code must reference its FR ID in the PR and tests.
