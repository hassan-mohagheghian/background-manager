---
name: ai-agent-integration
description: Design or implement Tigridia integrations with agent frameworks and applications (Python SDK, Go SDK, framework adapters, recording hooks) without replacing existing runtimes. Use when planning an SDK/adapter, wiring recording/replay into agent code, or evaluating framework compatibility; not for framework-agnostic core design.
---

# AI Agent Integration

## Activation conditions
- Designing/implementing Python/Go SDK features or an adapter for a specific agent framework.
- Wiring execution creation, step/tool/LLM recording, replay, or verification into application code.
- Evaluating framework integration feasibility.
- In current pre-implementation phase, restrict to design/docs; no SDK code without approval.

## Required context
- [../../docs/architecture/integration-strategy.md](../../../docs/architecture/integration-strategy.md),
  replay/recording and tracing designs, API/SDK contract status, selected MVP use case, redaction/
  security policy, and official docs for the target framework version.

## Workflow
1. **Confirm use case and approval:** identify the selected MVP workflow/framework; verify SDK/
   API contract and milestone are approved. Do not build speculative adapters.
2. **Study current framework APIs:** read official docs for hooks/middleware/run contexts/tool and
   model invocation interception; record version/URL/date and limitations. Do not invent hooks.
3. **Map to Tigridia capabilities:** execution/step boundaries, IDs/correlation, tool/LLM call
   capture, model/prompt/token/cost metadata available, replay-visible nondeterminism, approvals.
4. **Design recording hooks:** wrap/instrument at SDK boundaries; assign deterministic call
   identity/order; capture request/response through redaction; never log raw secrets/prompts by
   default; fail-safe behavior defined (recording errors vs execution errors).
5. **Design replay compatibility:** route recorded calls through replay resolution; ensure no live
   LLM/tool call occurs by default; make unsupported nondeterminism explicit.
6. **Design ergonomics:** minimal code changes, async support, cancellation propagation, clear
   errors; keep framework objects out of core API; version compatibility matrix.
7. **Test:** integration tests with a stub/fake provider and a live-call tripwire; verify redaction
   and missing-recording errors; example app.
8. **Document:** integration guide, supported versions, known limitations, recording semantics;
   update docs/open questions; run `make validate`.

## Constraints
- Integrate rather than replace frameworks; do not rewrite agent loops unnecessarily.
- Do not claim deterministic LLM behavior or inject fabricated metadata fields the framework
  doesn't supply.
- Python SDK/Go SDK must follow versioned API contracts; no hidden live calls on replay.

## Expected outputs
- Integration design/implementation, compatibility/limitation notes with verified framework
  versions, recording/replay test (incl. tripwire), example/docs, updated open questions.

## Quality checklist
- [ ] Selected use case/framework documented; official APIs verified with sources/dates.
- [ ] Recording boundaries/redaction/failure behavior defined.
- [ ] Replay path cannot silently call live providers/tools.
- [ ] Tests include tripwire/redaction/missing-recording; async/cancellation handled.
- [ ] Docs/examples/limitations updated; no invented capabilities.
