---
name: security-review
description: Perform threat modeling, security-focused change review, secrets/redaction checks, and dependency/supply-chain review for Tigridia; also covering authn/authz, tenancy, encryption, audit logging, and trust-model claims. Use for security-sensitive changes, new dependencies, sensitive data handling, or pre-release security review.
---

# Security Review (Threat Modeling + Change + Dependency Review)

## Activation conditions
- Changes touching authn/authz, tenancy, secrets, redaction/encryption, evidence/crypto/signing,
  sensitive payloads, external network calls, or new/updated dependencies.
- Design threat modeling or pre-release security review.
- Not for trivial docs/link edits with no security impact.

## Required context
- Change/diff or design, data-flow/trust boundaries, [../../docs/architecture/security-model.md](../../../docs/architecture/security-model.md),
  [../../docs/engineering/security-standards.md](../../../docs/engineering/security-standards.md),
  dependency manifests/licenses/vulnerability data, deployment model, and same workflow
  `docs/agents/workflows/security-sensitive-change.md`.

## Workflow
1. **Map assets/boundaries:** what sensitive data/keys/privileges/external interactions are
   introduced or changed; who can access; what trust assumptions change.
2. **Threat model (design mode):** enumerate spoofing/tampering/repudiation/info disclosure/DoS/
   elevation risks relevant to the change (e.g., trace export exfiltration, tampered evidence,
   replay side effects, stale worker commits, SSRF/rule injection); propose mitigations and
   residual risks.
3. **Review controls (change mode):** authentication/authorization checks on every operation,
   tenant scoping, least privilege, input/size validation, safe SQL/command use, redaction before
   logs/events/telemetry/exports, secrets loading, TLS/encryption, rate/abuse limits, secure error
   messages, audit events for sensitive actions.
4. **Review dependencies:** is it necessary? maintained? license compatible? known
   vulnerabilities? transitive footprint? pinned? Document rationale/decision.
5. **Review tests:** negative security tests (unauthorized/cross-tenant/redacted/secret absence/
   tamper) exist and pass; no real secrets/payloads in fixtures.
6. **Verify trust claims:** ensure docs/PR don't claim cryptographic proof of truth/correctness or
   exactly-once; state assumptions/limitations.
7. **Report findings:** severity, evidence, required mitigation, status; request changes when
   blocking; record residual risk and required human approval.
8. **Update docs/validate:** threat model/security docs/dependency notes; run `make validate`.

## Constraints
- Never commit or echo secrets; do not approve accepting high residual risk without human sign-off.
- Do not rely on AI guidance alone for enforcement; identify real enforcement boundaries.
- No new dependency without approval; no security-sensitive implementation before milestone
  approval.

## Expected outputs
- Threat model update, security findings (severity/evidence/mitigation/status), dependency review
  record, required negative tests, trust-claim check, residual risks/approvals, updated docs.

## Quality checklist
- [ ] Assets/trust boundaries/abuse cases mapped; mitigations concrete.
- [ ] Authz/tenancy/redaction/secrets/input limits/audit reviewed.
- [ ] Dependency necessity/license/vuln/footprint reviewed.
- [ ] Negative tests specified/verified; no secrets in artifacts.
- [ ] Claims honest; residual risk + human approvals recorded.
