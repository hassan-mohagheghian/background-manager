# Workflow: Architecture Change

## Trigger
Changing component boundaries, protocols, data ownership, delivery/replay/verification/evidence
semantics, adding infrastructure, or reconsidering an ADR.

## Roles and skills
- Roles: Software Architect (owner), Reliability Engineer, Data Engineer, Security Engineer,
  Go Backend Engineer/AI Integration Engineer for feasibility, Test Engineer, Code Reviewer.
- Skills: `architecture-design`, `technical-decision-record`, domain skills (`durable-execution-design`,
  `event-ledger-design`, `execution-replay`, `execution-verification`, `evidence-integrity`,
  `security-review`), `implementation-planning`, `documentation-maintenance`.

## Steps
1. **State problem and forces:** requirements, current constraints, failure modes, evidence,
   assumptions and what is unverified.
2. **Evaluate options:** at least the status quo plus realistic alternatives (e.g., transport,
   storage, monolith vs service, polling vs notifications); document pros/cons/risks/cost.
3. **Check against principles/scope:** minimal infrastructure, solo maintainability, strict
   guarantees, keep vs integrate existing tools; avoid premature abstraction/microservices.
4. **Write ADR** using `0000-template.md` with context/options/decision/consequences/validation;
   update Mermaid diagrams and architecture docs. Keep status Open until decided.
5. **Validate:** prototype/spike/benchmark/research if the decision depends on feasibility; record
   results. Do not present assumptions as validated.
6. **Obtain human approval** for decisions reserved in `AGENTS.md` (transport, guarantees, infra,
   schemas, security/trust model).
7. **Create implementation plan/milestone tasks**; update affected docs/open-questions; execute
   under new-feature/database-change/security workflows once approved.

## Validation and completion criteria
- ADR accepted/superseded with rationale, alternatives, trade-offs, consequences.
- Affected canonical docs/diagrams/open questions updated; no duplicate/conflicting docs.
- Validation evidence (prototype/benchmark/research) attached or linked.
- Migration/rollout/rollback considerations documented where applicable.

## Human approvals
Always required to accept an architecture decision that changes guarantees, adds infrastructure,
finalizes API transport, or alters security/trust model.
