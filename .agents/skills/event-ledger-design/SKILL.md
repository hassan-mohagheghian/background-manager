---
name: event-ledger-design
description: Design or review Tigridia's append-only execution event ledger, event envelopes, ordering/sequence assignment, schema versioning/evolution, and idempotent appends. Use when defining event types/schemas, changing history writing, or evolving stored events; for cryptographic integrity/export see evidence-integrity.
---

# Event Ledger Design

## Activation conditions
- Defining/changing event types, envelope/schema fields, sequencing/ordering, append transactions,
  or event schema evolution.
- Reviewing whether history writes are immutable/complete/ordered.
- Not for operational logs/metrics-only changes.

## Required context
- [../../docs/architecture/event-model.md](../../../docs/architecture/event-model.md),
  [data-model.md](../../../docs/architecture/data-model.md),
  [execution-lifecycle.md](../../../docs/architecture/execution-lifecycle.md), replay/verification
  needs, and PostgreSQL transaction constraints.

## Workflow
1. **List required events/facts:** lifecycle/step/attempt, tool/LLM/external calls, retries,
   approvals, cancellation, replay/verification references. Ensure consumers (trace/replay/
   verification/evidence) have the facts they need without scraping logs.
2. **Define envelope/types with versioning:** identifiers, execution/sequence/type/schema_version,
   timestamps (occurred vs recorded), actor/source, linkage to step/attempt/call identity,
   payload/hash fields; define event naming conventions and payload schema per type.
3. **Design ordering/append semantics:** per-execution monotonic sequence assigned in a
   transaction, uniqueness constraint, idempotent append behavior on retries, transactional pairing
   with state changes; cross-execution ordering explicitly not guaranteed.
4. **Schema evolution rules:** additive-first, unknown-field/event tolerance, new schema versions
   for breaking changes, replay compatibility; never rewrite past events.
5. **Immutability/enforcement:** append-only constraints/privileges/triggers where practical;
   correction via new event; retention/redaction vs integrity trade-offs documented.
6. **Sensitive data:** support redaction/encryption references; avoid raw secrets in payloads;
   ensure hashing/manifest design accounts for redaction policy.
7. **Test:** sequence concurrency/uniqueness, transactional rollback/commit consistency, schema
   compatibility, replay fold from events, immutability enforcement.
8. **Document/validate:** update event-model/data-model docs and open questions; run
   `make validate`.

## Constraints
- No history updates/deletes in normal operation; no bypassing the event recorder; no silent drops.
- Do not claim global ordering or hash-integrity here—coordinate with evidence-integrity.
- No DDL/implementation before approved milestone.

## Expected outputs
- Event catalog/envelope/schema design or implementation, ordering/append/transaction rules,
  schema-evolution policy, immutability approach, tests plan/evidence, updated docs.

## Quality checklist
- [ ] Consumers' needed facts covered; event types/naming/version clear.
- [ ] Per-execution sequence transactional/unique; idempotent append defined.
- [ ] Schema evolution/backward compatibility rules explicit.
- [ ] Append-only/redaction/sensitive-data handling addressed.
- [ ] Concurrency/replay/immutability tests specified; docs updated.
