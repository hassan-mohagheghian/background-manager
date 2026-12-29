# User Personas

> Status: Hypotheses for validation. Not derived from completed interviews. Use these to design
> interviews and validate the problem statement.

## P1 — Backend Engineer operating async workflows

- **Context:** Owns services with long-running jobs (document processing, payments, external API
  orchestration) on existing queues/services.
- **Goals:** Prevent duplicate/stuck work, recover from crashes, understand failure root causes.
- **Pains (hypothesis):** State is split across DB + queue + logs; retries cause duplicate side
  effects; debugging requires stitching logs manually.
- **Needs:** Durable state, leases/retries/idempotency, structured traces, simple self-hosted ops.
- **Success signal:** Can diagnose and recover a failed long-running execution without guesswork.

## P2 — AI / Agent Infrastructure Engineer

- **Context:** Builds or operates agents using Python/Go frameworks (e.g., OpenAI Agents SDK,
  LangGraph, custom agents) that call LLMs and tools.
- **Goals:** Reliable multi-step agent runs, visibility into tool/LLM calls and cost, replay of
  failures without repeating external actions.
- **Pains (hypothesis):** Agent runs are nondeterministic and expensive to reproduce; side-effecting
  tools make replay dangerous; traces lack execution lifecycle semantics.
- **Needs:** Recording of model/tool I/O, deterministic replay from records, verification of tool
  permissions and approvals, framework integration without rewrite.
- **Success signal:** Can replay a failed agent run safely and prove which tools/models were used.

## P3 — Engineering Team Lead / Platform Owner

- **Context:** Accountable for reliability, auditability, and compliance of autonomous workflows.
- **Goals:** Enforce business rules (e.g., refunds need approval), produce trustworthy audit
  evidence, keep infrastructure cost low.
- **Pains (hypothesis):** "Did the system do the right thing?" is hard to answer; existing logs
  are mutable and incomplete; observability tools don't prove compliance.
- **Needs:** Verification reports, separation of integrity vs correctness vs compliance vs output
  quality, evidence export, access control/redaction.
- **Success signal:** Can produce evidence and verification reports for a regulated workflow.

## P4 — AI Agent Developer / Solopreneur

- **Context:** Building agent products alone or in a small team.
- **Goals:** Ship reliable agents quickly without operating complex infrastructure.
- **Pains (hypothesis):** Durable execution/observability products are heavy to adopt; simple
  retries are insufficient for multi-step agent workflows.
- **Needs:** Low-friction SDK, local Docker Compose, clear docs/examples, progressive adoption
  (start with tracing/recording, add verification later).
- **Success signal:** First execution traced within minutes; replay possible without extra infra.

## Anti-personas / poor fits (initial)

- Teams needing a full general-purpose workflow engine with complex BPMN-style orchestration.
- Teams wanting an LLM evaluation/prompt-optimization suite only.
- Users seeking "guaranteed exactly-once" across arbitrary external APIs.
- High-scale multi-region streaming platforms requiring Kafka-scale throughput at day one.

## Validation plan (open)

Conduct 5–10 problem interviews per primary persona; test willingness to adopt/self-host; record
findings in [competitive-analysis.md](competitive-analysis.md) / [market-gap-analysis.md](market-gap-analysis.md) when done.
