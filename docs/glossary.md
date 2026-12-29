# Glossary

| Term | Meaning in Tigridia |
| --- | --- |
| **Execution** | A single tracked run of a workflow/agent operation with durable state and events |
| **Step** | A logical unit of work inside an execution (may retry via attempts) |
| **Attempt** | One worker's try at running a step/execution under a lease |
| **Lease** | Time-bounded ownership granted to a worker, renewed by heartbeats; expiry allows recovery |
| **Heartbeat** | Periodic worker signal that its lease is still active |
| **Event** | Immutable structured record of something that happened in an execution |
| **Event ledger** | Append-only ordered store of execution events, optionally hash-chained |
| **Trace** | Structured view of execution history (steps, calls, timings, errors), not plain logs |
| **Tool call** | An external action/function invoked by an agent/workflow, recorded for observability/replay |
| **Recorded response** | Stored result of an external/LLM/tool call used for deterministic replay |
| **Deterministic replay** | Reconstructing execution behavior from recorded events/responses without repeating side effects or live LLM calls by default |
| **Controlled re-execution** | Explicit opt-in rerun that may perform real side effects/model calls; must be auditable |
| **Idempotency key** | Caller/step-scoped key used to prevent duplicate effects for an idempotent operation |
| **At-least-once delivery** | A task may be attempted more than once; effects require idempotency to avoid duplication |
| **Effectively-once business outcome** | Business-level deduplication achieved via idempotency + constraints, not a claim of exactly-once delivery |
| **Verification rule** | Declarative assertion/policy/schema/invariant/approval check evaluated over recorded facts |
| **Verification report** | Result of evaluating verification rules: rule id/version, facts, outcome, explanation |
| **Event integrity** | Recorded events are unmodified/consistent under the trust model |
| **Execution correctness** | The workflow followed its defined state machine/semantics |
| **Business-rule compliance** | Declared policies/invariants/approvals held |
| **Output quality** | Empirical/subjective quality of model or workflow outputs (separate from integrity) |
| **Evidence manifest** | Exportable description of execution records, hashes/signatures, versions, and integrity metadata |
| **Hash chain** | Sequence where each record includes the prior record's hash to detect tampering |
| **ADR** | Architecture Decision Record documenting context, decision, alternatives, consequences |
| **FR / NFR** | Functional / non-functional requirement identifier |
| **Agent Skill** | Directory with `SKILL.md` following the Agent Skills open standard (`agentskills.io`) |
