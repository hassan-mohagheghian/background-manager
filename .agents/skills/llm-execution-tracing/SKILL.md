---
name: llm-execution-tracing
description: Design or implement recording and observability of LLM, tool, and external calls in Tigridia, including prompts/responses with redaction, model/prompt metadata, token/cost fields when available, and trace structure. Use for tool-call recording, LLM instrumentation, trace schema, or sensitive-data handling in execution history; not for generic infrastructure metrics only.
---

# LLM Execution Tracing

## Activation conditions
- Capturing tool calls, LLM calls, or external API interactions in execution events/traces.
- Adding model/prompt/token/cost metadata, redaction rules, or trace query representation.
- Reviewing trace schema/implementation for completeness or sensitive data exposure.

## Required context
- [../../docs/architecture/event-model.md](../../../docs/architecture/event-model.md),
  [replay-design.md](../../../docs/architecture/replay-design.md),
  [observability.md](../../../docs/architecture/observability.md),
  [../../docs/engineering/security-standards.md](../../../docs/engineering/security-standards.md),
  and provider/framework docs for fields actually available.

## Workflow
1. **Define what must be recorded:** call identity/order, timing/duration, request/response
   (subject to redaction), tool name/arguments/results, external endpoint identity, error/timeout/
   unknown outcome, model/provider/prompt version metadata, token counts/cost only if available.
2. **Design event schema fields:** stable schema version, references to payload hashes/large
   payload storage, correlation with execution/step/attempt, redaction markers; avoid duplicating
   data unnecessarily while keeping replay sufficient.
3. **Apply redaction/sensitivity rules:** classify fields, default redaction for secrets/PII/raw
   prompts as configured, avoid logging payloads in operational logs; define what hash/placeholder
   replay needs; tests for no secret leakage.
4. **Define capture boundary/failure semantics:** recording failure should not silently drop
   required events; decide whether execution fails/retries or marks degraded—document trade-off.
5. **Align with replay:** every recorded nondeterministic result needed for replay must be
   addressable by deterministic call identity; missing records produce explicit replay errors.
6. **Expose in trace/API:** ordered timeline, parent/child (multi-step/sub-execution), durations,
   errors, retry history; pagination/redaction consistent with API principles.
7. **Instrument telemetry separately:** OpenTelemetry spans/metrics for operational visibility must
   not contain raw sensitive data; execution ledger is the source of truth.
8. **Test and document:** unit/integration tests for schema/redaction/order, golden trace
   examples, replay tripwire; update docs/schema versions; run `make validate`.

## Constraints
- Never record secrets or raw sensitive payloads by default; do not invent token/cost values when
  provider doesn't return them.
- Do not claim deterministic LLM outputs; do not block verification/diagnostics on provider
  features not available.
- No product code before approved milestone.

## Expected outputs
- Recording/trace schema design or implementation, redaction rules/tests, replay-binding notes,
  trace API shape, sample (redacted) trace docs, updated open questions.

## Quality checklist
- [ ] Calls/fields cover lifecycle, tools, LLM/external, errors, retries, timing, metadata.
- [ ] Token/cost/metadata only when available; provenance/version recorded.
- [ ] Redaction/defaults tested; no secrets in events/logs/spans.
- [ ] Call identity supports deterministic replay; failure semantics defined.
- [ ] Trace query/pagination/child relationships considered; docs updated.
