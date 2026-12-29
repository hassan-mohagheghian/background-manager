# Verification Engine

> Status: Proposed design. Exact rule language/format is an open decision.

## Purpose

Allow developers to define verifiable conditions over an execution and produce reproducible
reports. Verification is **independent of execution**: it reads recorded facts and rules and
never mutates execution state or history.

## Four distinct properties (must remain labeled separately)

1. **Event integrity** — evidence records are unmodified/consistent (see
   [evidence-integrity.md](evidence-integrity.md)).
2. **Execution correctness** — workflow/state machine behaved as defined.
3. **Business-rule compliance** — declared policies/invariants/approvals held.
4. **Output quality** — empirical/subjective quality of outputs (requires separate evaluation
   approach; not proven by verification or integrity).

The verification engine primarily evaluates declared rules over recorded facts; it must not
present results as proof of output quality or truthfulness.

## Rule categories (examples)

- **Assertions/invariants:** "payment must not be processed twice", "refund requires human approval".
- **Policy/permission checks:** "agent must not call unauthorized tools".
- **Schema validation:** final output/step payload matches a declared schema.
- **Completeness checks:** required workflow steps reached terminal/completed states.
- **Correspondence checks:** external side effect has a recorded confirmation event.
- **Approval checks:** required human approval exists with actor/role/time before the action event.

## Inputs

- Execution ID and event range/sequence snapshot (facts).
- Verification rule set + rule versions/spec hashes.
- Redacted recorded data allowed by policy; verification must not read secrets unnecessarily.

## Evaluation model

- Each rule evaluation returns `pass | fail | error | not_applicable` with rule id/version,
  evaluated facts/event references, explanation, and evaluator version.
- `error` (evaluator/runtime problem, missing required data) is distinct from `fail` (rule
  violated).
- Evaluations are deterministic/reproducible for a fixed event snapshot + rule version; if rules
  call external systems/LLM judges, that must be modeled as a separate class of rule with
  recorded inputs/outputs and clear limitations (likely out of MVP).
- Reports are stored immutably with links to the execution/event range and rule version.

## Integration boundaries

- May be triggered via API after execution completion or events; asynchronous by nature.
- Results do not change execution status. Policy-level enforcement (e.g., gate an action before it
  happens) is a separate workflow/runtime feature requiring explicit design and approval records.

## Open decisions

- Rule definition format and expressive power (Go/Python code vs JSON/DSL vs CEL-like).
- How rules access recorded facts safely (read-only query API/schema).
- Custom rule plugins vs built-in rules; sandboxing model.
- Whether verification can run incrementally/streaming during execution (e.g., pre-action checks).
