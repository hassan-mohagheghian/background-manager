# MVP Scope

> Status: Draft. MVP use-case selection and exact scope require validation against
> [competitive-analysis.md](competitive-analysis.md) and user interviews. Provisional plan below
> follows `proposal.md`: prioritize one or two use cases, a modular monolith, and minimal infra.

## MVP goal

Demonstrate one end-to-end, trustworthy workflow: define/record an execution with steps and
external/tool calls, survive a worker failure with durable recovery, inspect a structured trace,
replay from recorded events without repeating side effects, and evaluate verification rules with
an evidence export.

## Provisional MVP capabilities

- **Core execution model:** executions, steps/attempts, explicit state machine, metadata,
  timestamps, definition versioning.
- **Durable storage:** PostgreSQL persistence, append-only events, transactional state changes,
  migrations.
- **Scheduler/worker:** lease acquisition, heartbeats, crash recovery, bounded retry/backoff,
  cancellation/timeout handling, idempotency record check.
- **Event recorder/ledger:** structured events for lifecycle, tool/external calls, LLM calls,
  retries, errors, approvals; hash chaining + integrity verification.
- **Replay engine:** reconstruct state from recorded events; replay recorded tool/external/LLM
  responses without live side effects by default; compare outcomes.
- **Verification engine:** assertions/schema/invariant/policy checks over recorded data, producing
  reports separated from execution status.
- **API server + minimal SDK:** one transport (HTTP or gRPC—unresolved, see ADR-0005); Python SDK
  first for agent workflows, Go SDK for backend integrations (scope per milestone).
- **Deployment:** Docker + Docker Compose; self-hosted single PostgreSQL.
- **Observability:** structured logs, OpenTelemetry traces, Prometheus metrics.
- **Testing:** unit + integration + concurrency/fault/replay tests per
  [engineering/testing-strategy.md](engineering/testing-strategy.md).

## Candidate MVP use cases (select 1–2)

1. Long-running AI agent execution (UC-1) with tool/LLM recording, crash recovery, safe replay,
   tool-permission verification.
2. Payment/financial operation (UC-4) demonstrating duplicate prevention, approval/invariant
   verification, and evidence export.

Selection is an **open decision**—record rationale in an ADR once research is complete.

## Explicit MVP exclusions (summary)

See [out-of-scope.md](out-of-scope.md): no generic workflow authoring DSL/BPMN, no Kubernetes
requirement, no Kafka/Redis, no exactly-once claims, no cryptographic proof of business
correctness, no broad framework adapter suite before the core is stable, no multi-region HA.

## MVP acceptance criteria (to refine per milestone)

- Crash during a step is recovered via lease expiry and retry without duplicate side effects for
  an idempotent step.
- Execution trace is reconstructable from persisted events; replay makes zero live external/LLM
  calls and reproduces recorded step outcomes.
- Verification report clearly identifies pass/fail/error for declared rules and is distinct from
  execution status.
- Hash chain verification detects tampering of stored events in a test.
- All above covered by automated tests and a reproducible Docker Compose demo.
