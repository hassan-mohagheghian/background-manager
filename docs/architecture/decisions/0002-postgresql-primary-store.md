# ADR-0002: PostgreSQL as Primary Durable Store

- **Status:** Accepted (planning) from proposal; validate throughput/async options
- **Date:** 2026-12-29
- **Related:** [../../engineering/postgresql-standards.md](../../engineering/postgresql-standards.md)

## Context

We need durable transactional state, append-only events, leasing/claiming, idempotency constraints,
and queryable traces with minimal infrastructure.

## Options considered

- **PostgreSQL (pgx):** transactional guarantees, row/document/JSON support, constraints, locking,
  mature tooling; a single dependency handles state + events + queueing for small/medium scale.
  Risks: DB contention/hot-row locking at high scale; JSON payloads need schema discipline.
- **PostgreSQL + Redis:** faster queueing/notifications but adds infra/operational burden and dual-
  write consistency concerns; not justified before benchmarks.
- **Kafka/streaming/event-sourcing store:** high throughput but excessive operational complexity
  for MVP and solo maintainer.
- **Embedded DB (SQLite):** simpler local use but weak multi-worker/concurrency fit.

## Decision

Use PostgreSQL as the single durable store for MVP. Access via pgx. Use transactional constraints,
leases, and locking in PostgreSQL for coordination. Avoid extra infrastructure unless measured
requirements justify an ADR.

## Consequences

- Claim path performance and lock contention must be benchmarked and designed carefully.
- Migrations/retention/append-only enforcement require discipline and tests.
- Revisit if scaling/throughput targets cannot be met without additional infrastructure.
