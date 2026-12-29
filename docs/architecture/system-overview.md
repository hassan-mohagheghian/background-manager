# System Overview

> Status: Draft architecture for planning. Several decisions remain open; see
> [decisions/README.md](decisions/README.md) and [../open-questions.md](../open-questions.md).

## Purpose

Tigridia is a self-hostable execution reliability and verification layer that sits alongside
existing applications, agent frameworks, and workflow runtimes. It records structured execution
history, manages durable execution state and worker recovery, supports deterministic replay from
recorded events, evaluates verification rules, and maintains tamper-evident evidence.

## System context

```mermaid
flowchart LR
  App[Application / Agent Framework] -->|SDK / API| Server[Tigridia API Server]
  Worker[Tigridia Worker] -->|lease + events| Server
  Server --> PG[(PostgreSQL)]
  Worker --> PG
  Ext[External APIs / LLM Providers] <--> Worker
  Operator[Operator / Auditor] -->|API / evidence export| Server
  Obs[OpenTelemetry / Prometheus] <-- telemetry -- Server
  Obs <-- telemetry -- Worker
  Replay[Replay Engine] --> PG
  Verify[Verification Engine] --> PG
```

```mermaid
flowchart TB
  subgraph Processes
    S[server process: API + orchestration + replay/verification entrypoints]
    W[worker process: executes leased work, records calls/events]
  end
  subgraph Core packages
    EX[execution domain]
    SC[scheduler]
    EV[events / event ledger]
    RP[replay]
    VF[verification]
    EVD[evidence / audit]
    ST[storage/postgres]
  end
  S --> EX & SC & RP & VF & EV & EVD
  W --> EX & SC & EV
  EX & SC & RP & VF & EV & EVD --> ST
  ST --> PG[(PostgreSQL)]
```

## Runtime model (proposed)

- **Modular monolith**, not microservices (ADR-0003). Two binaries (`cmd/tigridia-server`,
  `cmd/tigridia-worker`) share `internal/` packages and one PostgreSQL database.
- Server exposes the API, coordinates scheduling/lifecycle requests, and hosts replay/verification/
  evidence operations. Workers claim work via leases, execute steps, call tools/LLM/external
  services, and append events.
- Workers may run in-process with the server for local development if the boundary stays explicit;
  initial deployment may use separate containers. Exact process topology is open.

## Data flow (happy path and failure)

1. Client creates an execution (definition reference/version, input, metadata).
2. Server persists execution state + creation event transactionally.
3. Scheduler makes eligible work claimable; a worker acquires a time-bounded lease.
4. Worker executes steps; each external/LLM/tool call result and lifecycle change is recorded as an
   event (redacted as configured).
5. Heartbeats renew the lease. On worker crash, lease expiry makes work reclaimable; retries are
   governed by policy and idempotency.
6. On completion/failure, events form the execution trace; verification rules may be evaluated
   read-only; evidence manifest/export can be produced and integrity-checked.

## Architectural boundaries

- `internal/execution` owns state machine/domain invariants; other packages depend on it.
- `internal/events` is the single write path for execution history; all observability, replay,
  verification, and evidence derive from recorded events.
- `internal/replay` and `internal/verification` are read-only relative to execution history.
- `internal/storage/postgres` implements persistence; domain packages define interfaces they need.
- SDKs depend only on versioned API contracts, not on internal Go packages.

## Non-goals

See [../out-of-scope.md](../out-of-scope.md). The system does not guarantee exactly-once execution,
deterministic LLM behavior, or cryptographic proof of business truth.
