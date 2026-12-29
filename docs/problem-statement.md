# Problem Statement

> Status: Draft. Problem severity, frequency, and willingness to adopt are hypotheses pending
> validation (interviews, competitive research, prototypes). Do not present as verified market
> facts.

## Context

AI agents and backend workflows increasingly execute asynchronously over minutes or hours. They
call LLMs, tools, external APIs, databases, and other services, and may make decisions that lead
to real-world side effects such as payments, refunds, or data changes.

Existing tooling covers parts of the problem:
- background job systems provide delivery and retries;
- durable execution engines provide reliable workflow state;
- AI observability tools capture traces and evaluations.

The **hypothesis** is that teams still lack a coherent, framework-independent layer that combines
reliable execution, structured execution history, deterministic replay from recorded events,
explicit verification, and tamper-evident evidence—without replacing their current stack.

## Questions the platform aims to answer

1. What was supposed to happen?
2. What actually happened?
3. Which inputs, outputs, tools, and external calls were involved?
4. Why did a particular action occur?
5. Where and why did execution fail?
6. Can the execution be reconstructed or replayed without repeating side effects?
7. Did execution follow predefined rules and business constraints?
8. Can we produce trustworthy evidence of what was recorded?

## Problem areas

| Area | Current pain (hypothesis) | Desired outcome |
| --- | --- | --- |
| Background execution | Failures mid-flight, stuck work, duplicate actions, opaque worker state | Durable state, leases/heartbeats, bounded retries, explicit guarantees |
| Observability | Logs scattered across services; missing tool/LLM call context | Structured execution traces with steps, tool calls, LLM metadata, retries |
| Replay | Re-running repeats side effects and model calls; hard to reproduce bugs | Recorded-event replay by default; optional controlled re-execution |
| Verification | Hard to prove policy/business rules held; conflated with output quality | Separate verification over recorded facts with reports |
| Audit/evidence | Records are mutable or hard to export/verify | Append-only ledger, hash chaining, optional signatures, manifests |

## Constraints

- Must be suitable for a solo developer to build an MVP.
- Low initial infrastructure cost; self-hosted priority; no Kubernetes requirement initially.
- Integrate with existing frameworks where practical.
- Clearly state what each guarantee does and does not cover.
