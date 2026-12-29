---
name: execution-verification
description: Design, implement, or review Tigridia verification rules (assertions, schema, invariants, policy/permission checks, approvals) and reports over recorded execution facts, keeping verification separate from execution, integrity, and output quality. Use for verification engine/rule work or reviewing claim separation.
---

# Execution Verification

## Activation conditions
- Defining/implementing verification rule types, evaluator, report schema, or rule versioning.
- Reviewing verification logic for read-only behavior and correct outcome semantics.
- Not for execution state transitions/retries (uses `durable-execution-design`).

## Required context
- [../../docs/architecture/verification-engine.md](../../../docs/architecture/verification-engine.md),
  event/recorded data model, requirements/use cases (payment duplicate, refund approval, tool
  permissions), and security/sandboxing constraints. Rule format is an open decision.

## Workflow
1. **Classify the property being verified:** keep event integrity, execution correctness,
   business-rule compliance, and output quality distinct; do not let one claim imply another.
2. **Define rule contract:** rule identity/version/spec hash, inputs (execution facts/event range),
   parameters, expected outcome, owner/documentation; immutable versioning.
3. **Define outcomes:** `pass | fail | error | not_applicable` with machine-readable explanation
   and referenced facts/events; distinguish evaluator/runtime error from rule violation.
4. **Evaluate read-only:** rules receive an immutable/read-only fact view; they must not mutate
   execution state/history or trigger side effects. Verification failure never auto-changes
   execution status.
5. **Design rule evaluation safely:** deterministic for fixed snapshot+rule version; no live
   external calls/LLM judges in MVP unless explicitly modeled/recorded and labeled; bound resource
   use and sandbox/limit custom code if/when introduced.
6. **Handle rules with examples/tests:** duplicate payment assertion, missing approval,
   unauthorized tool, output schema, required steps completed, external action confirmation.
   Include pass/fail/error/not_applicable cases and version/snapshot reproducibility.
7. **Report storage/API:** immutable reports linked to execution + rule version + event range;
   explain failed facts; authorize access/redaction.
8. **Document/validate:** update verification docs/open questions; run `make validate`.

## Constraints
- No execution mutation from verification; no conflation with output quality or truth.
- Do not invent rule DSL capabilities; exact rule format remains open pending design/approval.
- No product code before approved milestone.

## Expected outputs
- Rule contract/outcome schema, evaluator/report design or implementation, example rule
  definitions/tests, read-only/reproducibility evidence, updated docs/open questions.

## Quality checklist
- [ ] Four properties kept distinct; claims scoped correctly.
- [ ] Rule version/input/outcome/explanation/facts defined; error ≠ fail.
- [ ] Read-only/no side effects/no auto execution mutation verified.
- [ ] Determinism/sandboxing/resource limits considered.
- [ ] Tests cover rule scenarios and reproducibility; docs updated.
