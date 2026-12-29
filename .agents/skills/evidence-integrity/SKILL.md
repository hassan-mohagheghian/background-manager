---
name: evidence-integrity
description: Design, implement, or review Tigridia evidence integrity and audit features: canonical hashing, per-execution hash chains, tamper detection, evidence manifests, optional signatures, export verification, and audit logs. Use for integrity/audit/evidence work and for reviewing trust-model claims; not for general event schema design.
---

# Evidence Integrity and Auditability

## Activation conditions
- Designing/implementing hash chaining, canonicalization, integrity verification, manifests,
  signing, evidence export, tamper detection, or audit history.
- Reviewing claims about tamper evidence/audit trust.
- Not for ordinary event modeling without integrity concerns.

## Required context
- [../../docs/architecture/evidence-integrity.md](../../../docs/architecture/evidence-integrity.md),
  [event-model.md](../../../docs/architecture/event-model.md),
  [security-model.md](../../../docs/architecture/security-model.md), retention/redaction policy,
  and open decisions on hash/canonicalization/keys.

## Workflow
1. **State trust model and claims:** who can write DB/keys; what tampering is detectable; what is
   explicitly not claimed (truth/correctness/business compliance, full-chain rewrite by key
   holder). Write this alongside design.
2. **Define canonicalization:** deterministic, versioned serialization of immutable event fields
   (field ordering/number/encoding rules) so hashes are reproducible across implementations.
   Golden test vectors required.
3. **Define chain construction:** per-execution genesis + `prev_hash`/`hash` coverage; sequence
   binding; handling redaction/retention and schema versions without breaking verification (or
   documented). State rollback/truncation detection requirements (external manifest/anchor).
4. **Define manifest/export:** fields (ids, range/count, hash root/last, definition/rule/schema
   versions, format version, signature), redaction handling, machine-readable bundle format,
   offline verification procedure/tool design.
5. **Signatures/keys (if in scope):** algorithm/key custody/rotation/verification documented;
   never store private keys in repo/DB plaintext; unsigned baseline initially if approved.
6. **Audit logs:** record admin/sensitive operations (exports, replays, rule changes, requeues)
   with actor/time/outcome; define storage/retention separately as appropriate.
7. **Test thoroughly:** deterministic hash vectors, chain verify, mutation classes (modify field,
   delete, insert, reorder, truncate/rollback with/without manifest), export/offline verify, redaction
   compatibility. Keep tests in `tests/replay`/integration or package tests per design.
8. **Document/validate:** update evidence/security docs; note unresolved algorithms/keys; run
   `make validate`.

## Constraints
- Never claim cryptographic proof of business correctness/truthful decisions.
- Do not choose/implement crypto algorithms/key management as if decided when open; mark proposals
  and seek human approval for security-sensitive design.
- No product code before approved milestone.

## Expected outputs
- Trust-model statement, canonicalization/chain/manifest/export design or implementation, key/
  signing plan if approved, tamper test matrix/results, audit-log integration, updated docs/open
  questions.

## Quality checklist
- [ ] Claims scoped to record integrity under stated trust assumptions.
- [ ] Canonicalization versioned/deterministic with golden vectors.
- [ ] Chain/manifest/export/tamper classes (incl. truncation) covered.
- [ ] Redaction/retention/keys handled or explicitly open.
- [ ] Tests prove detection + offline verification; docs updated.
