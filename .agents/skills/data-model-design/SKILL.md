---
name: data-model-design
description: Design or review Tigridia's PostgreSQL data model, constraints, indexes, transaction boundaries, isolation/locking, and query patterns. Use when modeling entities, adding/changing tables or queries, or reviewing database performance and correctness; for migrations specifically see database-migrations.
---

# Data Model Design

## Activation conditions
- Designing/changing entities, relationships, constraints, indexes, transaction boundaries,
  isolation/locking, or query patterns in PostgreSQL.
- Reviewing a data-access or schema proposal.

## Required context
- Domain entities/requirements, [../../docs/architecture/data-model.md](../../../docs/architecture/data-model.md),
  [event-model.md](../../../docs/architecture/event-model.md) when relevant,
  [../../docs/engineering/postgresql-standards.md](../../../docs/engineering/postgresql-standards.md),
  [concurrency-control skill](../concurrency-control/SKILL.md), and access patterns/volume.

## Workflow
1. **Clarify invariants and access patterns:** what must never happen (uniqueness/duplicates),
   transactional atomicity needs, consistency/isolation requirements, query/load shapes, retention/
   sensitive data.
2. **Draft conceptual/logical model:** entities, keys, relationships, ownership, state fields,
   timestamps/versioning; update the data-model docs or propose ERD updates.
3. **Add database-enforced constraints:** PK/FK/not-null/check/unique constraints for invariants;
   avoid check-then-insert races. Map append-only/immutability requirements.
4. **Design transactions and concurrency:** choose explicit transaction boundary (state + events),
   isolation level per operation, row/advisory locks/conditional updates/fencing; avoid external
   I/O in transactions; plan bounded retry for deadlocks/serialization failures.
5. **Design indexes/query patterns:** justify indexes from query predicates/order; prefer keyset
   pagination; avoid unbounded scans/N+1/redundant indexes; consider partial indexes for claim work.
6. **Check query plans:** `EXPLAIN (ANALYZE, BUFFERS)` with realistic data for non-trivial queries;
   document expected plan and pool sizing considerations.
7. **Plan safe evolution:** hand off schema changes to `database-migrations`.
8. **Test plan:** constraints/locks/transactions/idempotency against real PostgreSQL; update docs
   and run `make validate`.

## Constraints
- No SQL DDL/migrations outside approved milestones; do not mutate append-only history.
- No domain policy hidden in SQL unless justified/documented; parameterized SQL only.
- Do not substitute mocks/SQLite for PostgreSQL semantics; do not claim exactly-once.

## Expected outputs
- Logical/relational model docs, constraint/index/transaction/locking rationale, query/schema
  change proposal, test plan (real DB), migration handoff notes, updated docs/open questions.

## Quality checklist
- [ ] Invariants enforced by constraints/transactions, not application races.
- [ ] Isolation/locking/claim strategy explicit and deadlock-aware.
- [ ] Indexes/query plans justified; no hot-path unbounded scans.
- [ ] Sensitive data/retention/append-only considerations addressed.
- [ ] Tests specified for real PostgreSQL; docs updated.
