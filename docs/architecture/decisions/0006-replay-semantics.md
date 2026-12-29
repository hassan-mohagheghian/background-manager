# ADR-0006: Replay Semantics and Side-Effect Safety

- **Status:** Accepted (planning) — detailed mechanism pending design
- **Date:** 2026-12-29
- **Related:** [../replay-design.md](../replay-design.md), [../../open-questions.md](../../open-questions.md)

## Context

Users need to reproduce/debug executions without causing repeated external side effects or
unexpected LLM costs. The proposal states replay should use recorded external responses/events by
default and distinguish deterministic workflow replay from deterministic model behavior.

## Options considered

- **Naive re-run:** simplest but repeats side effects/LLM calls and non-deterministic outputs;
  unacceptable as default.
- **Recorded-event replay by default + explicit controlled re-execution:** safe default; requires
  comprehensive recording and call-identity binding; controlled mode must be audited.
- **Full deterministic interpreter/event sourcing only:** stronger guarantees but higher design
  burden and framework limitations; may be partially adopted via SDK hooks.

## Decision

Default replay reconstructs/re-executes workflow logic using recorded events and recorded
external/LLM/tool responses; it performs no live side effects/LLM calls. Controlled re-execution
with live calls is an explicit opt-in, separately audited mode. Never claim deterministic LLM
outputs or exactly-once replay side effects.

## Consequences

- Recording must capture all nondeterministic inputs/responses with stable call identity.
- Missing recordings cause explicit replay errors, not silent live calls.
- Definition/code version drift must be surfaced; replay compatibility is bounded by recorded data.
