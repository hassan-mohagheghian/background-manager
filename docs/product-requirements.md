# Product Requirements

> Status: Draft. Requirements are planning-level and will be refined after market validation
> and MVP scoping. See [functional-requirements.md](functional-requirements.md) and
> [non-functional-requirements.md](non-functional-requirements.md) for requirement IDs.

## Product summary

Tigridia is an Execution Reliability, Observability, Replay, and Verification Layer for AI agents
and asynchronous backend workflows. It provides a common execution model and evidence system
across existing agent frameworks and services.

## Core capability areas

1. **Execution lifecycle management** — create executions, track state, manage steps, timeouts,
   cancellation, retries, ownership/worker tracking, metadata/versioning.
2. **Reliability and recovery** — durable state, worker crash recovery, leases/heartbeats,
   backoff, idempotency, duplicate prevention, transactional transitions, concurrency control,
   dead-letter handling.
3. **Execution observability** — structured execution history: inputs/outputs, steps, tool calls,
   external interactions, timestamps/durations, errors, retries, model/prompt metadata, token/cost
   metadata when available, parent-child relationships.
4. **Deterministic replay** — record nondeterministic results and external responses; version
   definitions; reconstruct state; replay from recorded events without repeating side effects;
   optional controlled re-execution; compare original vs replayed results.
5. **Execution verification** — assertions, policy checks, schema validation, invariants, human
   approval records, tool-permission validation, execution-level evaluation, verification reports.
6. **Evidence and auditability** — append-only storage, hash chaining, integrity verification,
   signed records, execution manifests, evidence export, audit history, tamper detection.

## Requirement-level distinctions (must be preserved in all docs/code)

1. **Event integrity** — recorded events are internally consistent and unmodified under assumed
   trust.
2. **Execution correctness** — the workflow followed its defined state machine/algorithm.
3. **Business-rule compliance** — declared policies/invariants/approvals held.
4. **Output quality** — subjective/empirical quality of model outputs (not proven by integrity).

These properties are separate and must not be presented as interchangeable.

## Requirement notation

- **MUST**: required for the capability to be considered implemented.
- **SHOULD**: expected unless an ADR documents why not.
- **MAY**: optional or deferred.
- Requirement IDs are stable; update status in [mvp-scope.md](mvp-scope.md) or the roadmap rather
  than renumbering silently.

## Primary users

Backend engineers, AI infrastructure engineers, AI agent developers, engineering teams building
autonomous workflows, and teams operating long-running background tasks. Detailed personas:
[user-personas.md](user-personas.md).

## Non-goals (initial)

See [out-of-scope.md](out-of-scope.md). This is not a generic workflow engine, job queue replacement,
or LLM evaluation harness, and must not claim exactly-once execution or cryptographic proof of
business correctness.
