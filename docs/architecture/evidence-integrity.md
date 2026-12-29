# Evidence Integrity and Auditability

> Status: Proposed design. Cryptographic algorithms, key management, and trust-model details are
> unresolved; see [../open-questions.md](../open-questions.md).

## Goal

Provide a trustworthy, tamper-evident record of execution events under an explicitly stated trust
model, exportable as evidence for audits.

## What is claimed—and what is not

- **Claimed:** append-only event storage, hash chaining, optional signatures, manifests, integrity
  verification, tamper detection, and evidence export can demonstrate that recorded evidence has
  not been modified since it was recorded, assuming the trust assumptions hold.
- **Not claimed:** cryptographic integrity does **not** prove an agent's decisions or outputs were
  factually correct, that external data was truthful, or that business rules were followed
  (that requires verification rules). It also cannot protect against an attacker who controls the
  signing keys and rewrites all records consistently.

## Mechanisms (proposed)

### Append-only ledger

- Events are only inserted, never updated/deleted in normal operation (database privileges/
  triggers or application constraints should enforce where feasible).
- Each execution has a monotonically increasing sequence.

### Hash chain

- Each event's hash covers canonical serialized immutable fields + previous event hash (and a
  documented per-execution genesis value).
- Canonicalization must be deterministic and versioned so hashing is reproducible across
  implementations/upgrades.
- Verification recomputes the chain from stored events and reports the first broken event/sequence.

### Manifests and export

- An execution manifest describes execution id, event range/count, hash root/last hash, definition/
  rule versions, schema versions, export format version, creation time, and optional signature.
- Export bundle contains manifest, events (redacted per policy as appropriate), verification
  reports, and integrity metadata in a documented machine-readable format (e.g., JSON/NDJSON—TBD).
- Export verification can be performed offline with documented instructions/tooling.

### Signatures (optional/deferred)

- If used, manifest/root signing uses operator-provided keys; key management, rotation, and
  algorithm choices must be documented. Unsigned hash chain may be the MVP baseline, pending
  user validation.

## Trust assumptions to document

- Who can write to the database? If an attacker can rewrite the entire chain consistently without
  signing/anchoring, hash chaining alone will not detect it.
- Where keys live and who controls them; timestamp/anchoring options.
- Whether deletion/retention/redaction interacts with chain history and how that is represented.

## Tamper detection cases

Detect modification of event payload/fields, deletion of an event, truncation (when expected count/
root is known from a trusted manifest), insertion/reordering (sequence + chain break), and mismatch
between exported bundle and manifest. State limitations for rollback to an older valid prefix
unless anchored externally.

## Open decisions

- Hash function(s), canonical serialization format, per-execution vs global chain, checkpoint/anchor
  strategy.
- Signature requirements/key management and whether to support external anchoring later.
- Evidence export schema/versioning and redaction-preserving verification.
