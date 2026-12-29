---
name: execution-replay
description: Design, implement, or review deterministic replay from recorded events and external/LLM responses in Tigridia, including state reconstruction, call-identity binding, comparison reports, and opt-in controlled re-execution. Use for replay engine work or reviewing that replay performs no live side effects/LLM calls by default.
---

# Execution Replay

## Activation conditions
- Designing/implementing replay logic, recorded-operation resolution, state reconstruction,
  replay comparison, or controlled re-execution.
- Reviewing tests/claims about replay safety and determinism.
- Not for live re-running without replay semantics (controlled re-execution still follows this
  skill's audit/opt-in rules).

## Required context
- [../../docs/architecture/replay-design.md](../../../docs/architecture/replay-design.md),
  ADR-0006, event/recording schema, definition versioning, redaction policy, and test/tripwire
  infrastructure. Note open replay integration decisions in `docs/open-questions.md`.

## Workflow
1. **State mode and scope:** recorded replay (default, no live side effects/LLM calls) vs explicit
   controlled re-execution (opt-in, audited, warnings); define inputs/definition version and
   compatibility expectations.
2. **Define replay binding:** deterministic call identity (step/attempt/order/name—exact scheme
   per design), how responses are looked up, behavior for missing/redacted recordings (explicit
   typed error, never silent live call), parallel call handling.
3. **Reconstruct state:** fold recorded events up to target sequence; verify state matches
   persisted snapshot/trace; define what is verified vs informational.
4. **Execute/replay workflow logic:** ensure SDK/engine routes all nondeterministic operations
   through recorded inputs (time/RNG/LLM/tools/external). Reject/uncovered nondeterminism is
   documented, not hidden.
5. **Compare outcomes:** report per-step/call matches/mismatches/divergences (order, outputs,
   state transitions, unexpected/missing calls) with clear explanations; never hide version drift.
6. **Isolation and security:** replay read-only for original events; redaction preserved;
   authorization required; append separate replay audit/comparison records; tripwire tests prove
   zero live external/LLM invocations in default mode.
7. **Controlled re-execution (if in scope):** require explicit flag/authorization, emit audit
   events, label outputs as new/controlled, never overwrite originals.
8. **Test/document:** missing recording, mismatch, redaction, parallel calls, version drift;
   update replay docs/open questions; run `make validate`.

## Constraints
- Never claim deterministic LLM behavior, exactly-once replay effects, or proof of correctness.
- Default replay must not invoke live tools/LLMs or mutate historical events.
- Do not implement speculative integration architecture before open decisions are resolved.

## Expected outputs
- Replay design/implementation, call-binding scheme, state reconstruction/comparison report,
  tripwire/isolation tests, audit behavior for controlled re-execution, docs updates.

## Quality checklist
- [ ] Mode (recorded vs controlled) explicit; controlled is opt-in/audited.
- [ ] Call identity/missing-recording/parallel behavior specified.
- [ ] State reconstruction/comparison reports divergences including version drift.
- [ ] Read-only/redaction/authz enforced; tripwire proves no live calls by default.
- [ ] No deterministic-LLM/exactly-once overclaims; tests/docs updated.
