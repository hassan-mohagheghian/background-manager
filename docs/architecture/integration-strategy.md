# Integration Strategy

> Status: Draft. Integration depth and adapter priorities are open; validate against selected MVP
> use case before building adapters.

## Principle

Integrate with existing applications, agent frameworks, and runtimes rather than replacing them.
The platform provides a common execution model and evidence system; developers keep their agent
logic/tools/frameworks where practical.

## Candidate integration surfaces

- **Python SDK (priority):** create/attach executions, instrument steps, record LLM/tool/external
  calls, emit events, request replay/verification. Potential framework adapters (candidates:
  OpenAI Agents SDK, LangGraph, custom Python agents) are evaluated after core SDK/API stabilizes.
- **Go SDK:** backend services and Go-based workers/integrations.
- **Existing background job systems/services:** submit/track executions via API/SDK; wrapping
  existing job handlers is preferred over forcing a runtime migration.
- **Workers:** platform-managed worker executes registered/defined work; deployment model for
  user code (in-process worker handler vs sidecar/remote worker) is an open design decision.

## Adapter design constraints

- Adapters must not fake deterministic replay: they must route recorded operations through the
  platform recording/replay interface or clearly document unsupported nondeterminism.
- Redaction/sensitive data hooks required at capture time; adapters must not log raw prompts by
  default.
- Adapter versions are decoupled from core API version where possible; compatibility matrix
  documented per adapter.
- No broad adapter suite before MVP use case is validated; start with one framework/integration
  path and prove value.

## Compatibility and versioning

- Public API/SDK versioning policy defined before first external integration (open).
- Record framework/model/prompt metadata in events where available (model name, prompt template/
  version, token/cost if returned) without requiring secrets.

## Open questions

- Which integration(s) are required for the selected MVP use case?
- How user workflow code is packaged/loaded by workers (Go/Python runtime boundary is significant;
  evaluate embedded Python vs external sidecar/worker protocol).
- Multi-language execution model: workflows written in Python vs Go, and how replay works across
  them.
