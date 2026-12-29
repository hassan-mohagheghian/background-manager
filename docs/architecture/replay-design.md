# Replay Design

> Status: Proposed design. Must not overstate determinism or safety. See
> [../open-questions.md](../open-questions.md) for unresolved details.

## Core principle

**Deterministic workflow replay ≠ deterministic LLM behavior.** Replay reconstructs workflow
behavior from recorded inputs, events, and recorded nondeterministic operation results. It does
not make LLMs deterministic and must not invoke live LLMs or repeat external side effects by
default.

## Modes

1. **Recorded replay (default):** execute/reconstruct workflow logic using recorded tool/LLM/
   external responses keyed to the original execution's call order/identity. No live side effects,
   no live LLM calls.
2. **Controlled re-execution (explicit opt-in):** re-run with live calls for testing/debugging;
   must be explicitly requested, separately identified, and auditable; warnings must make clear
   that side effects/LLM calls will occur and outputs may differ.

## Inputs and requirements

- Execution definition version and replay-compatible workflow/agent code version.
- Original inputs (or references) and metadata.
- Ordered event history and recorded operation results (tool calls, external API responses, LLM
  request/response metadata/content subject to redaction).
- Replay policy/config indicating redaction substitutions or omissions.

## Data binding for recorded operations

- Each external/LLM/tool call is assigned a deterministic identity within the execution
  (e.g., step id + attempt context + call index/name—exact scheme TBD).
- The replay runtime resolves recorded results by that identity rather than making the live call.
- Missing recordings cause an explicit, typed replay error—never a silent live call.
- Nondeterministic sources (time, randomness) are provided by a recorded/replay clock/RNG source
  when the workflow uses the platform SDK; unrecorded nondeterminism must be documented as a
  limitation.

## Reconstruction and comparison

- State can be reconstructed by folding events up to a point/sequence; replay executes workflow
  logic from the recorded inputs to verify it reproduces the same sequence of recorded steps and
  outputs.
- Comparisons report match/mismatch at step/call/result granularity, including differences in
  outputs, ordering, state transitions, or unexpected calls.
- Mismatch due to changed definition version or redacted data is reported explicitly; not hidden.

## Safety and security

- Replay is read-only with respect to historical events; it appends separate replay audit/
  comparison records, never mutates originals.
- Redacted fields remain redacted during replay; replay must not attempt to fetch original secrets.
- Authorization required: replay may expose sensitive recorded data.
- Controlled re-execution requires explicit flag + audit event + (future) permission/approval.

## Limits and claims

- Replay depends on complete, correct recording; untracked side effects or nondeterminism can
  break reproduction.
- It does not prove external data/decisions were truthful or correct.
- LLM outputs may be replayed from records, but a live re-invocation is not expected to match.

## Open decisions

- How replay integrates with user code/language runtimes (SDK-mediated workflow vs deterministic
  event-sourced interpreter).
- Recording granularity and storage/compression/redaction for prompts and tool payloads.
- Call identity scheme and behavior for parallel/concurrent steps.
- How definition/code version drift is detected and surfaced.
