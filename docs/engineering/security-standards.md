# Security Standards

> Status: Mandatory standards for all future code/config/docs. Security-sensitive changes require
> the workflow at [../agents/workflows/security-sensitive-change.md](../agents/workflows/security-sensitive-change.md).

## Authentication and authorization

- Authenticate every external API request and worker/control connection; never assume network
  perimeter trust. Choose mechanism via ADR before implementing public API (open).
- Authorize each operation server-side with least privilege; replay, evidence export, admin/
  requeue, and rule management are privileged operations. Check authorization on every route, not
  only UI. Deny by default.
- If multi-tenancy is enabled, scope every read/write by tenant at the query/domain boundary and
  test cross-tenant access explicitly. Until tenancy is designed, document single-tenant trust
  assumptions clearly.

## Secrets and sensitive data

- Never commit secrets/credentials/private keys or real execution payloads. Load from environment
  or secret manager; `.env*` ignored except `.env.example` with placeholders.
- Do not log secrets, auth headers, raw prompts/tool payloads, or PII by default. Use redaction
  helpers at capture/log/export boundaries; redaction policies must be configurable and tested.
- Access to traces/replay/evidence is sensitive; return only authorized/redacted data. Be careful
  with error messages/stack traces in API responses.

## Encryption and key management

- TLS for network transport in production guidance; support encrypted communication with DB and
  telemetry exporters. At-rest encryption strategy documented per deployment (storage/DB-level vs
  application field-level).
- Signing keys for evidence must never live in source/DB plaintext; key custody, rotation, and
  trust model documented before claiming tamper evidence.

## Input validation and abuse prevention

- Validate all external input at boundaries (types/sizes/enums); enforce payload size/body limits,
  query limits, and timeouts. Use parameterized SQL; no dynamic SQL from user input.
- Treat user-defined verification rules, tool calls, and exported URLs as potentially dangerous:
  sandbox/limit evaluation and outbound requests before enabling; address SSRF/resource exhaustion.
- Rate-limit/authorize expensive operations (replay, verification, evidence export) and bound
  concurrency to prevent DoS.

## Audit logging and retention

- Record security-relevant admin actions (rule changes, requeue, export, key operations) with
  actor/time/result; keep separate from or clearly typed relative to execution evidence.
- Define retention/deletion policy for sensitive payloads and evidence; reconcile privacy deletion
  with append-only integrity and document the approach. Do not silently drop audit records.

## Supply chain

- Minimize dependencies; pin versions/lockfiles; review new dependencies for maintenance, license,
  known vulnerabilities, and transitive footprint. Generate/scan SBOM/vulnerabilities in CI when
  available; do not ignore critical advisories without documented mitigation.
- Container images: pinned base images, non-root user, minimal packages, no build secrets baked in.
  CI/CD credentials least privilege; protect release artifacts.

## Documentation and honesty

- Never overstate security/integrity guarantees; state trust assumptions and limitations
  (hash chains ≠ truth, verification ≠ output quality).
