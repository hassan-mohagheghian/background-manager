# PostgreSQL Engineering Standards

> Status: Mandatory standards for schema/migrations/queries once implementation begins. No DDL
> exists yet. Use official PostgreSQL documentation as the reference.

## Schema design

- Use lower-case snake_case identifiers; plural table names; explicit primary keys (UUIDv7/ULID or
  identity—decision per table, documented); `timestamptz` for all timestamps in UTC.
- Use foreign keys for ownership; `NOT NULL` and `CHECK` constraints for invariants; avoid
  nullable columns when a default/empty representation is clearer. Use enums or lookup tables
  deliberately; text + CHECK is often easier to evolve.
- Store JSONB only for genuinely schemaless payloads/metadata; document expected shape/version and
  validate at the application layer. Do not put hot query predicates only inside JSONB without
  indexing/plan review.
- Append-only tables (events, reports) must not be updated/deleted by normal code; enforce with
  privileges/rules/triggers where practical and test the enforcement.

## Indexing and query performance

- Index for known query patterns (claim path, trace-by-execution+sequence, idempotency lookup,
  status/time listing); avoid redundant indexes. Composite index column order matches predicates/
  ordering.
- Use `EXPLAIN (ANALYZE, BUFFERS)` on non-trivial queries with realistic data; no unbounded scans,
  OFFSET pagination on large sets, or N+1 queries in request paths. Cursor/keyset pagination.
- Partial indexes are appropriate for sparse statuses (e.g., claimable work). Test index usage
  where performance matters; revisit indexes from measurement.

## Transactions, isolation, and locking

- Keep transactions short; no external network/LLM calls inside DB transactions. Choose isolation
  level explicitly per operation (default READ COMMITTED; use SERIALIZABLE/constraints where
  invariants require and handle serialization retries).
- Use row locks/jobs claiming carefully (`SELECT ... FOR UPDATE SKIP LOCKED` where appropriate for
  queues) and avoid lock-ordering deadlocks; retries on deadlock/serialization failure must be
  bounded and idempotent.
- Leases/lifecycle transitions must be conditional updates validated by affected-row counts and
  fencing/version checks in the same statement/transaction; never trust in-memory ownership.
- Advisory locks only for short coordinated operations with documented key scheme; not as a
  substitute for durable lease state.
- Idempotency and uniqueness enforced with database constraints, not check-then-insert races.

## Connection management

- Use `pgxpool` with configured max/min connections/health checks/lifetime; total connections
  across processes must stay below PostgreSQL limits with headroom. Set statement/lock timeouts
  and context deadlines; instrument pool wait/usage metrics.
- Use parameterized queries only (no SQL string interpolation of user input). Use `pgx` batch/
  copy where measured appropriate.

## Migrations

- Migrations are versioned SQL files under `migrations/`, applied in order by one chosen tool
  (decision open); forward-only in shared environments—never rewrite an applied migration.
- Prefer expand/contract for breaking changes: add new column/table/index (often `CREATE INDEX
  CONCURRENTLY` outside transaction when appropriate), backfill in bounded batches, switch reads/
  writes, then drop later. Add NOT NULL/constraints safely after backfill and validation.
- Every migration must have reviewed rollback/forward-fix plan and be tested against a fresh DB
  and a representative existing DB. Destructive operations require explicit human approval.
- Application code and migrations must be deployable in a compatible order (old code works with
  new schema during rollout).

## Event persistence and integrity

- Events append-only with unique `(execution_id, sequence)`; sequence assignment transactional and
  serialized per execution. Store canonical payload/hash fields as designed.
- Hash-chain computation/verification must be deterministic and tested; changing canonicalization
  requires a version and migration/compatibility plan.
- Retention/archival must preserve integrity guarantees or explicitly document loss; redaction
  vs append-only trade-offs require a decision.

## Operations

- Backups/restore tested before release; document RPO/RTO expectations honestly. Monitor bloat/
  vacuum/connection saturation/query latency; use `pg_stat_statements` when available.
- Least-privilege DB roles; separate migration role from runtime role where practical.
