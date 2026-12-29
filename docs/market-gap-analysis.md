# Market Gap Analysis

> Status: **Hypothesis only.** This analysis is unvalidated until
> [competitive-analysis.md](competitive-analysis.md) research and user interviews are complete.

## Working hypothesis

Engineering teams using AI agents and long-running asynchronous workflows may lack a single
self-hostable layer that combines:

1. Durable execution with explicit reliability semantics;
2. Structured execution history spanning workflow steps, tool calls, and LLM calls;
3. Deterministic replay from recorded events without repeating side effects/LLM calls;
4. Independent verification of declared rules and approvals;
5. Tamper-evident evidence/audit export.

Existing categories may cover subsets:
- durable engines focus on reliable workflow execution and may not center AI/tool-level replay,
  verification, or evidence;
- job queues focus on delivery/retries, not end-to-end execution semantics or verification;
- AI observability tools focus on tracing/evaluation, not durable execution, leases, or evidence
  integrity.

**This is a hypothesis.** It must be confirmed or rejected with evidence about actual user pain,
current workarounds, switching costs, and willingness to adopt/self-host.

## What would falsify the hypothesis

- Teams already solve this adequately with existing durable engines + observability + audit.
- The integration surface is too complex for a small team/solo developer to maintain.
- Users don't care about deterministic replay/verification/evidence enough to adopt a new layer.
- Existing vendors already deliver these capabilities with acceptable licensing/self-hosting.
- Problem frequency or pain severity is low.

## Defensible differentiation (to validate)

Potential candidates to test:
- Verification engine operating on recorded execution facts with explicit separation of event
  integrity, execution correctness, business-rule compliance, and output quality.
- Replay-by-default safety (recorded external/LLM responses; explicit opt-in controlled
  re-execution).
- Evidence/audit export with clearly stated trust model and tamper detection.
- Framework-agnostic Python/Go integration and low-ops self-hosting.

## Validation plan

1. Complete competitor matrix with primary sources.
2. Interview target personas (see [user-personas.md](user-personas.md)) about current tools,
   pain, workarounds, and willingness to adopt.
3. Prototype smallest risky workflow (record + replay + verify) to test feasibility.
4. Record conclusions as verified facts with sources/dates; update this file and ADRs.
