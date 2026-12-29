---
name: api-design
description: Design or review Tigridia API contracts, resource/operation models, error semantics, pagination, idempotency, and versioning. Use when defining API capabilities, contracts, or SDK-facing interfaces; not for internal function signatures or implementation-only refactors.
---

# API Design

## Activation conditions
- Defining/changing public or worker-facing API capabilities, contracts, error formats, versioning,
  pagination, auth/authorization touchpoints, or SDK interfaces.
- Reviewing an API proposal/diff for contract correctness and consistency.

## Required context
- [../../docs/architecture/api-design.md](../../../docs/architecture/api-design.md),
  [../design/api-sdk-design.md](../../../docs/design/api-sdk-design.md),
  [../../docs/open-questions.md](../../../docs/open-questions.md), and ADR-0005 (transport).
- Requires: target use case, auth/tenant context, failure/retry/idempotency needs, sensitivity/
  redaction rules, and compatibility requirements.

## Workflow
1. **Confirm transport/decision status:** if transport or contract decisions are open, stop and
   confirm scope; design capability-level contracts only if not yet decided.
2. **Model capabilities/resources:** list operations (create/query/trace/cancel/replay/verify/
   evidence), inputs/outputs, identifiers, lifecycle states, and authorization requirements.
3. **Define semantics:** idempotency keys on create/actions, async status behavior, error codes/
   envelopes, pagination/filtering bounds, versioning/compatibility, timeouts/cancellation.
4. **Handle sensitive data:** verify authz/tenant scoping, redaction, replay/export permissions,
   and no secret leakage in errors/logs. Ensure reads have no side effects; controlled
   re-execution is explicit and audited.
5. **Write/update contract:** OpenAPI/protobuf only when transport approved; otherwise update
   design docs. Validate schema and examples; do not invent endpoints beyond documented scope.
6. **Consider SDK ergonomics:** check Python/Go SDK mapping, retries (only for idempotent ops),
   errors, pagination, streaming/polling needs.
7. **Update docs/ADRs/open questions** and run `make validate`.

## Constraints
- Do not expose internal storage models or leak PostgreSQL specifics unless intentional.
- Do not claim capabilities not designed/approved; do not finalize transport without ADR-0005.
- Do not add breaking changes without versioning/deprecation plan.

## Expected outputs
- API design notes/contract diffs with operation semantics, errors, authz, idempotency,
  versioning/compatibility notes, SDK impact, updated docs/contracts, open questions.

## Quality checklist
- [ ] Operations tie to documented use cases/requirements; IDs/status/errors explicit.
- [ ] Idempotency/pagination/cancellation/async semantics defined or marked open.
- [ ] Authz/tenant/redaction/sensitive operation rules covered.
- [ ] No side effects on read/replay default; controlled modes explicit.
- [ ] Contracts validated and docs/links updated.
