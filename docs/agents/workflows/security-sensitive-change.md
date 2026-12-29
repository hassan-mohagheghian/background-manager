# Workflow: Security-Sensitive Change

## Trigger
Authn/authz, tenant isolation, secret handling, redaction/encryption, evidence/crypto/signing,
sensitive payload capture/retention, dependency additions, external network calls, or any change
flagged security-sensitive.

## Roles and skills
- Roles: Security Engineer (review/owner), relevant engineer, Software Architect for trust
  boundaries, Test Engineer, Code Reviewer.
- Skills: `security-review` (threat modeling + dependency review + change review),
  `evidence-integrity`, `data-model-design`, `api-design`, `implementation-planning`,
  `documentation-maintenance`.

## Steps
1. **Map assets and trust boundaries:** what data/keys/privileges are touched; who can read/write;
   what changes in the threat model.
2. **Threat model the change:** abuse cases, leaks, tampering, replay misuse, DoS, SSRF/injection,
   supply-chain risk; record mitigations and residual risk.
3. **Review dependencies:** necessity, maintenance, license, vulnerabilities, transitive footprint.
4. **Design controls:** authn/z checks, tenant scoping, redaction, secret loading, TLS/encryption,
   input/size limits, audit events; follow `docs/engineering/security-standards.md`.
5. **Implement + tests:** include negative tests (unauthorized access, cross-tenant, redaction,
   secret absence in logs/errors, tamper detection where applicable).
6. **Security review sign-off:** block/approve with rationale; update threat model/security docs.
7. **Validate & document:** Run validation; note residual risks and any required human approval.

## Validation and completion criteria
- Threat model updated; required controls implemented and tested (including negative cases).
- No secrets/sensitive payloads in repo/logs/errors/tests; redaction tests pass.
- Dependency review recorded; licenses/vulnerabilities acceptable or mitigated.
- Security Engineer approval recorded; residual risks explicitly listed.
- Claims about integrity/trust state assumptions and limitations.

## Human approvals
Required for accepting residual high risk, changing crypto/key management, changing tenant
isolation/auth model, or storing/capturing new sensitive data categories.
