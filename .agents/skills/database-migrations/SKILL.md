---
name: database-migrations
description: Plan, write, review, and test safe PostgreSQL migrations for Tigridia using expand/contract, bounded backfills, and compatibility checks. Use whenever schema, index, constraint, or data-backfill changes are proposed or applied; not for query-only changes.
---

# Database Migrations

## Activation conditions
- Any schema/index/constraint/extension/data-backfill change or migration review.
- Not for read-only query tuning with no DDL.

## Required context
- [../../docs/engineering/postgresql-standards.md](../../../docs/engineering/postgresql-standards.md),
  data-model and workflow `database-change.md`, current schema/migrations, deployment model, and
  known data volume/locking risks. Note: no migrations exist yet in this repo; product code is
  blocked until approved milestone.

## Workflow
1. **Confirm approval and necessity:** verify implementation milestone is approved and the schema
   change is designed (`data-model-design`). Establish target behavior and compatibility needs
   (old code + new schema during rollout).
2. **Choose migration strategy:** prefer additive expand/contract. Plan steps: add nullable/new
   structures/index (use `CREATE INDEX CONCURRENTLY` outside transaction where appropriate),
   backfill in bounded batches, validate, switch reads/writes, drop old later in a separate
   migration.
3. **Analyze locking/performance:** identify table rewrites/long locks, transaction requirements,
   batching sizes; avoid blocking hot paths. Plan downtime/maintenance-window needs honestly.
4. **Plan data backfill/validation:** idempotent/resumable batches, constraints added after data
   valid; handle failures without partial corruption.
5. **Write migration files** (only when implementation allowed): ordered, named consistently with
   chosen tool, forward-only; include comments for risky steps; never edit applied migrations.
6. **Prepare rollback/forward-fix:** state whether rollback is safe; usually forward-fix. Document
   explicit human approval for destructive steps.
7. **Test:** apply to fresh DB and representative seeded DB; test upgrade from previous schema;
   verify constraints/indexes/query plans; run integration tests for compatibility window.
8. **Document and validate:** update data-model/migration notes; run `make validate`.

## Constraints
- Do not run destructive/irreversible DDL without explicit human approval and backup guidance.
- Do not rewrite history; do not mix unrelated schema changes; avoid table locks on large hot
  tables without evidence/plan.
- Do not claim zero-downtime unless tested and guaranteed by the design.

## Expected outputs
- Migration plan (steps/locks/backfill/rollback/forward-fix), migration SQL files when approved,
  tested migration results on fresh and seeded DBs, updated docs/open questions.

## Quality checklist
- [ ] Expand/contract/compatibility addressed; locking/rewrite risks documented.
- [ ] Backfill bounded/idempotent; validation before constraints.
- [ ] Fresh + upgrade migration paths tested; rollback/forward-fix stated.
- [ ] Destructive changes/human approval recorded; no applied migration edits.
