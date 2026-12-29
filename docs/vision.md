# Vision

> Status: Draft derived from `proposal.md`. Market and product hypotheses are unvalidated.

## Vision statement

Tigridia (working name) aims to be an **independent execution reliability and verification layer**
for AI agents and asynchronous backend workflows. It makes long-running executions reliable,
observable, reproducible from recorded events, verifiable against declared rules, and auditable
with tamper-evident evidence—without forcing teams to replace their existing agent frameworks or
workflow runtimes.

## Why now (hypothesis)

Modern applications increasingly run asynchronous operations that last seconds to hours and span
services, external APIs, LLM calls, and autonomous decisions. Teams can observe logs or use a job
queue, but often cannot answer with confidence: what was supposed to happen, what happened, why,
which inputs/outputs/tools were involved, whether rules were followed, and whether the record can
be trusted. This problem statement is a **hypothesis** that must be validated through user
research and competitive analysis (see [market-gap-analysis.md](market-gap-analysis.md)).

## Product principles

1. Reliability before feature count.
2. Explicit execution semantics and stated guarantee boundaries.
3. Observable behavior by default.
4. Verifiable claims—no overstated guarantees.
5. Minimal infrastructure dependencies.
6. Clear separation between execution and verification.
7. Secure handling of sensitive execution data.
8. Strong automated testing.
9. Developer experience and easy adoption.
10. Avoid unnecessary complexity.

## Explicit boundaries

- We do not claim exactly-once execution across arbitrary external systems; we distinguish
  at-least-once delivery, idempotent operations, and effectively-once business outcomes.
- Deterministic workflow replay does not imply deterministic LLM behavior, and replay does not
  repeat external side effects by default.
- Hash chains and signatures provide record integrity under a trust model; they do not prove
  business correctness or truthful agent behavior.
- We do not position the product as a generic background job queue or aim to rebuild Temporal,
  Restate, LangSmith, or similar systems without a demonstrated reason.

## Initial positioning hypothesis

An execution reliability, observability, replay, and verification layer that integrates with
existing runtimes. Initial technical direction (planning-level, revisitable): Go core engine,
PostgreSQL storage, Python and Go SDKs, OpenTelemetry/Prometheus observability, Docker Compose
self-hosting. See [architecture/decisions/README.md](architecture/decisions/README.md).
