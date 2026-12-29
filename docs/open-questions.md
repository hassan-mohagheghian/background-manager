# Open Questions, Assumptions, and Unresolved Decisions

> Do not silently resolve these in code or docs. Update this file (and ADRs where applicable)
> when a decision is made, recording evidence and date. Labels: **Assumption** (unverified belief),
> **Question** (needs research/decision), **Blocked** (cannot proceed without human decision).

## Product and market

- **Assumption:** Teams lack an integrated reliability + observability + replay + verification +
  evidence layer for AI agents/async workflows. Validate via user interviews and competitive
  research ([competitive-analysis.md](competitive-analysis.md)).
- **Question:** Which 1–2 MVP use cases should be prioritized (UC-1 vs UC-4 vs UC-6)?
- **Question:** Is self-hosted open-source adoption realistic, and what license? (License not
  chosen; proposal says open-source developer tool.)
- **Question:** What is the primary buyer/user: AI platform team, backend team, or compliance/
  platform owner? What is the adoption path?

## Architecture and API

- **Question (Blocked for API implementation):** HTTP/REST vs gRPC for the primary API? Evaluate
  developer experience, streaming, SDK generation, ecosystem fit; see ADR-0005.
- **Question:** Execution definition model — code-first SDK definitions, YAML/JSON definitions, or
  both? How are definitions versioned and distributed to workers?
- **Question:** Worker communication protocol: polling from PostgreSQL vs API-streamed work vs
  other; what are latency/throughput trade-offs for MVP?
- **Question:** Initial authentication/authorization model (single-user/dev token vs OIDC/JWT) and
  whether multi-tenancy is in MVP or deferred.
- **Question:** Payload size limits and storage strategy for large inputs/outputs (inline vs
  object storage); retention defaults.
- **Question:** Canonical hash-chain design (canonical serialization, per-execution vs global
  chain, anchoring/signing key management).
- **Question:** Verification rule expression format (Go/Python DSL, JSON logic, CEL, embedded
  scripts?) and safety/sandboxing model.
- **Question:** Framework integration order and depth (OpenAI Agents SDK, LangGraph, custom Python,
  Go services) — validate against MVP use case.
- **Question:** Naming: "Tigridia" is provisional; final project name/binary names unresolved.
- **Question:** License and contribution governance (CLA/DCO, maintainer model).

## Reliability and semantics

- **Assumption:** PostgreSQL-based leases/heartbeats suffice for MVP scale and single-node/
  small-cluster self-hosting. Validate throughput/latency.
- **Question:** Concurrency model for workers (polling, LISTEN/NOTIFY, advisory locks); backpressure
  and fairness policy.
- **Question:** Retry policy defaults and dead-letter recovery UX (API to inspect/requeue).
- **Question:** Cancellation semantics for in-flight steps/tools with non-cooperative external APIs.
- **Question:** At-least-once boundaries: which operations are idempotent by contract, and how are
  external side effects modeled (confirmation events)?
- **Question:** Retention/compaction policy for events/traces vs append-only integrity requirements.

## Verification/evidence trust

- **Assumption:** Hash chains/signatures satisfy initial audit-evidence needs under an explicitly
  documented trust model; they do not prove truth/correctness. Validate with potential users.
- **Question:** Signature algorithm/key management (operator-provided keys? KMS? unsigned hash
  chain default?).
- **Question:** Threat model scope for MVP (tampering by DB user/app admin/operator; what is out of
  scope).

## Agent workspace and process

- **Assumption:** AGENTS.md + Agent Skills (`.agents/skills/`) works across target agents as
  documented in [agents/platform-support.md](agents/platform-support.md) as of 2026-12-29.
  Runtime behavior in each tool/version has not been tested in this environment.
- **Question:** Whether/when to add path-scoped GitHub Copilot `.github/instructions/*.instructions.md`
  or Cursor `.cursor/rules/*.mdc` when duplication risk outweighs scoping benefits.
- **Question:** Whether to configure Claude Code hooks/CI enforcement beyond `make validate`.

## Assumptions requiring validation before implementation

- Solo developer can deliver the MVP with Go + PostgreSQL + Python SDK within reasonable time.
- Minimal infrastructure (PostgreSQL only) is sufficient for MVP throughput and durability.
- Users will adopt an additional layer alongside existing frameworks/queues.
- Verification and evidence features are important enough to drive adoption (differentiation
  hypothesis), not merely "nice to have".
