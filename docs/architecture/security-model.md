# Security and Trust Model

> Status: Draft. Authentication, authorization, tenancy, and key management are unresolved
> (see [../open-questions.md](../open-questions.md)); this file defines assets, threats, and
> required properties without pretending they are implemented.

## Assets

- Execution inputs/outputs, prompts, tool arguments/results, external API responses.
- Recorded evidence/audit history and integrity metadata/signing keys.
- API credentials/tokens, database credentials, worker identity/leases.
- Verification rules/reports (compliance decisions).

## Actors and trust boundaries

- **Clients/applications** (trusted to submit executions/read authorized data).
- **Workers** (execute trusted workflow code; may be compromised/buggy/crash).
- **Operators/admins** (manage deployment, keys, retention; trusted within defined boundary).
- **External services/LLM providers** (untrusted/non-deterministic inputs/outputs).
- **Auditors/readers** (read-only access to authorized traces/evidence).
- **Database** (persistent trust anchor; compromise limits integrity claims unless external
  signing/anchoring is used).

## Required security properties (target)

- **Authentication:** every API/worker connection identity is authenticated (mechanism TBD:
  tokens/OIDC/mTLS).
- **Authorization:** least-privilege access to executions, traces, replay, verification, evidence,
  admin actions; replay/evidence export are sensitive operations.
- **Tenant isolation:** if multi-tenant use is supported, every query/write is scoped to a tenant
  and tested for cross-tenant access; tenancy is not assumed until designed.
- **Secrets:** never hardcode credentials; use environment/secret injection; never log secrets or
  unredacted sensitive payloads.
- **Encryption:** transport encryption (TLS) and at-rest encryption/redaction strategy required for
  production self-hosting; provider responsibilities documented.
- **Sensitive data handling:** payload classification, redaction hooks, configurable retention,
  access auditing.
- **Supply chain:** pinned/reviewed dependencies, vulnerability scanning, license review, minimal
  dependency footprint.
- **Audit logs:** administrative and sensitive data access events recorded separately from
  execution event integrity chain as appropriate.

## Trust-model statement (must accompany evidence features)

Hash chains/signatures establish record integrity only under stated assumptions about key
custody, database/write access, and canonicalization. They do not establish truthfulness of agent
decisions or external data, nor business correctness. Verification rules establish compliance
with declared rules over recorded facts, not absolute correctness.

## Threat considerations (initial, expand in threat model)

- Unauthorized read/exfiltration of traces/prompts/tool payloads.
- Tampering with or deleting events/evidence; forged verification reports.
- Duplicate side effects via replay/controlled re-execution or retry abuse.
- Stale/compromised worker committing results after lease loss.
- SSRF/injection via user-defined verification rules or tool calls (sandboxing TBD).
- DoS via large payloads, unbounded rules, retry storms, expensive queries.
- Secret leakage in logs, events, exports, or error messages.

## Open decisions

- AuthN/AuthZ mechanism and RBAC model; worker identity.
- Multi-tenancy in MVP vs deferred; isolation strategy.
- Encryption approach (application-level field encryption vs storage-level), redaction defaults.
- Signing key management and trust anchoring.
- Rule sandboxing and resource limits.
