# Use Cases

> Status: Candidate use cases from the proposal. MVP must prioritize one or two (see
> [mvp-scope.md](mvp-scope.md)); selection is an open product decision.

## Candidate use cases

| ID | Use case | Primary persona | Key capabilities exercised |
| --- | --- | --- | --- |
| UC-1 | Long-running AI agent execution | P2, P4 | Lifecycle, leases/recovery, LLM/tool tracing, replay |
| UC-2 | Multi-step agent workflow with approvals | P2, P3 | Steps, human-in-the-loop, verification of approvals, evidence |
| UC-3 | Background document processing | P1 | Durable execution, retries, idempotency, large payload handling |
| UC-4 | Payment / financial operations | P1, P3 | Idempotency/duplicate prevention, verification invariants, audit evidence |
| UC-5 | External API orchestration | P1 | Retries/backoff, timeouts, recorded responses, deterministic replay |
| UC-6 | Human-in-the-loop approval workflow | P2, P3 | Wait states, approval records, timeouts/escalation, verification |
| UC-7 | Reliable asynchronous business process | P1, P3 | Lifecycle, failure recovery, verification reports, evidence export |

## Detailed candidate flows (MVPs to validate)

### UC-1 Long-running AI agent execution

1. Developer defines/integrates an agent execution (Python SDK, framework adapter later).
2. Platform tracks lifecycle, steps, LLM/tool calls, retries, and state changes as events.
3. Worker crash occurs mid-run; lease expires; another worker resumes from durable state.
4. Developer inspects trace, replays from recorded LLM/tool responses without new external calls,
   and checks verification rules (e.g., allowed tools only).

### UC-4 Payment operation (safe duplicate handling)

1. Execution created with an idempotency key for the payment step.
2. Step result committed with event record; retry after crash must not double-charge.
3. Verification rule asserts "payment must not be processed twice" using recorded facts.
4. Evidence export provides execution manifest and integrity chain.

### UC-6 Human-in-the-loop approval

1. Workflow pauses at an approval step with deadline.
2. Approval/rejection recorded as a structured event with actor identity and timestamp.
3. Timeout/escalation path is recorded.
4. Verification rule asserts refund/action requires recorded approval before execution.

## MVP prioritization criteria

- Demonstrates reliability + observability + replay + verification in one coherent story.
- Achievable by a solo developer with Go + PostgreSQL + Python SDK.
- Has a realistic test/validation harness (including fault injection).
- Does not require integrating every framework or building a general workflow engine.

> Open decision: select primary MVP use case(s) after competitive research and user interviews;
> record the decision in an ADR or MVP scope doc.
