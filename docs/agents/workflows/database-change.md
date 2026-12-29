# Workflow: Database Changes

## Trigger
Any schema, index, constraint, transaction/locking, query-plan, migration, or retention change.

## Roles and skills
- Roles: Data Engineer (owner), Go Backend Engineer, Reliability Engineer (locks/leases),
  Security Engineer (sensitive data/encryption/retention), Test Engineer, Code Reviewer.
- Skills: `data-model-design`, `database-migrations`, `concurrency-control`,
  `idempotency-and-retry`, `event-ledger-design` (for event tables), `security-review`,
  `implementation-planning`, `documentation-maintenance`, `code-review`.

## Steps
1. **Clarify requirements and access patterns:** queries, constraints/invariants, concurrency,
   volume/retention, sensitive fields.
2. **Review conceptual model:** entities/relationships/constraints/indexes; update data-model docs.
3. **Design migration safely:** expand/contract; additive changes first; handle existing data
   backfill in bounded batches; consider lock time and deploy compatibility; choose transactional/
   non-transactional steps and `CONCURRENTLY` where needed.
4. **Plan rollback/forward-fix** and test migration on fresh DB + realistic seeded DB.
5. **Write queries with indexes/parameters**; inspect `EXPLAIN (ANALYZE, BUFFERS)` on non-trivial
   queries; define isolation/locking strategy and retries.
6. **Tests:** integration tests against real PostgreSQL proving constraints, transactions, lock/
   lease behavior, idempotency, migration idempotency/safety.
7. **Validate & review:** run checks + migration test; update docs/open questions.

## Validation and completion criteria
- Migration reviewed for safety/compatibility; tested up on fresh and representative DB.
- Constraint/transaction/locking tests pass; no check-then-insert races.
- Query plans acceptable; indexes justified; no unbounded scans in hot paths.
- Retention/redaction/integrity implications documented.
- Rollback/forward-fix plan documented.

## Human approvals
Required for destructive/rewriting migrations, new extensions, changes to append-only/integrity
guarantees, retention/redaction policy, or production-impacting locking/index choices.
