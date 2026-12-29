---
name: human-in-the-loop-workflows
description: Design or review human approval/wait/callback steps in Tigridia executions, including approval records, actor/role identity, timeouts/escalation, cancellation, and verification of approvals before side effects. Use for approval workflows or reviewing human-decision evidence and wait-state handling.
---

# Human-in-the-Loop Workflows

## Activation conditions
- Adding/changing approval/wait steps, human input, external callbacks, escalation/timeouts, or
  verification rules requiring human approval.
- Reviewing audit/evidence for human decisions.
- Not for generic synchronous API request validation.

## Required context
- [../../docs/architecture/execution-lifecycle.md](../../../docs/architecture/execution-lifecycle.md),
  [verification-engine.md](../../../docs/architecture/verification-engine.md),
  [security-model.md](../../../docs/architecture/security-model.md), use cases (refund approval),
  identity/authz model status, and notification/API constraints.

## Workflow
1. **Define the decision point:** what action requires approval, who is authorized (role/actor),
   what context they must see, allowed decisions (approve/reject/request-changes), and expiry.
2. **Model state and events:** execution/step waits in durable state (not blocking a worker
   thread); record request event + decision event with actor identity, timestamp, decision,
   reason/comment (redacted as needed), and correlation to required action.
3. **Design authorization/authentication:** verify approver identity/role at decision time; prevent
   self-approval/duplicate/overwritten decisions; decisions immutable once recorded (correction via
   new audited event).
4. **Timeouts/escalation/cancellation:** persisted deadline/next-eligible check, timeout event,
   escalation/reassignment if in scope, cancellation path, behavior if approval arrives late/after
   cancellation.
5. **Enforce before side effects:** action step must verify required approval is present/valid for
   the right execution/parameters before proceeding; verification rule can independently assert
   approval exists before action event.
6. **Concurrency/duplicates:** concurrent approval submissions handled idempotently; first valid
   decision wins with audit; duplicate callbacks recorded/ignored safely.
7. **Test scenarios:** approve/reject, wrong role/unauthorized, timeout, late decision, duplicate
   decision, cancellation while waiting, approval for different parameters, evidence/verification
   reports.
8. **Document/validate:** update lifecycle/verification docs; run `make validate`.

## Constraints
- No unbounded blocking workers/goroutines for human waits; state is durable.
- Do not treat approval as proof of output quality; approvals prove only recorded decisions by
  identified actors under authorization rules.
- No product code before approved milestone; auth mechanism remains open pending decision.

## Expected outputs
- Approval state/event/authorization design, timeout/escalation policy, verification linkage,
  test scenarios, updated docs/open questions.

## Quality checklist
- [ ] Authorized actor/role + decision context defined; immutable decision records.
- [ ] Durable wait state + timeout/escalation/cancellation/late-decision handling.
- [ ] Action gating/verification links approval to exact execution/parameters.
- [ ] Concurrent/duplicate decisions safe and audited.
- [ ] Tests cover negative paths; docs updated.
