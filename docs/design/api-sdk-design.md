# API and SDK Design (Pre-Implementation)

> Status: Conceptual interfaces only. **No endpoints, wire formats, or SDK packages exist yet.**
> Transport selection is open ([ADR-0005](../architecture/decisions/0005-api-transport-open.md)).
> Treat method names below as capability vocabulary, not final public API signatures.

## Operations the API must eventually support

| Capability | Purpose | Notes |
| --- | --- | --- |
| Submit execution | Create execution with definition ref/version, input, metadata, idempotency key | Returns execution id/status; duplicate key semantics documented |
| Inspect execution | Get state, attempts, timestamps, error summary | Authorized/tenant-scoped; redaction applied |
| Retrieve trace | Fetch ordered events/steps/tool/LLM calls | Cursor/pagination for large traces; redaction policy |
| Cancel execution | Request cancellation, record actor/reason | In-flight external calls may not stop immediately |
| Replay execution | Replay from recorded events/responses; return comparison report | Side-effect-free by default; explicit policy |
| Controlled re-execution | Explicit opt-in live re-run | Requires audit + clear warnings; permission TBD |
| Define/list verification rules | Versioned rule definitions | Rule format open |
| Verify execution | Run rules over recorded facts; return/retrieve report | `pass/fail/error/not_applicable` |
| Export/verify evidence | Create manifest/export bundle; verify integrity | Trust model documented with results |
| Worker operations | Claim/lease/heartbeat/commit results | Protocol/TBD; may be separate from public API |

## Contract conventions (to finalize with transport)

- Stable opaque IDs; UTC timestamps (RFC 3339); explicit schema/API version markers.
- Error envelope with stable machine-readable `code`, human message, request/correlation id; no
  stack traces/secrets. Exact codes defined with API version.
- Idempotency key on create/action requests; pagination via cursor; bounded page sizes.
- Never expose live side effects through "get" operations; replay is explicit.
- Authn/authz applied uniformly; replay/evidence export considered sensitive access.
- SDKs wrap contracts only; no hidden retries on non-idempotent calls unless configured/documented.

## Illustrative usage sketch (NOT final API, not runnable)

Python (conceptual):

```python
# Illustrative only — no SDK exists yet; names/signatures will change.
execution = client.executions.create(
    definition="invoice-agent",
    definition_version="1",
    input={"invoice_id": "inv_123"},
    idempotency_key="create-inv_123",
)
trace = client.executions.trace(execution.id)
report = client.verifications.run(execution.id, ruleset="refund-policy-v1")
replay = client.replays.run(execution.id)  # recorded events only by default
evidence = client.evidence.export(execution.id)
```

Go (conceptual):

```go
// Illustrative only — no SDK exists yet.
exec, err := client.Executions.Create(ctx, CreateExecutionRequest{
    Definition: "invoice-agent", DefinitionVersion: "1",
    Input: json.RawMessage(`{"invoice_id":"inv_123"}`),
    IdempotencyKey: "create-inv_123",
})
trace, err := client.Executions.Trace(ctx, exec.ID)
report, err := client.Verifications.Run(ctx, exec.ID, "refund-policy-v1")
replay, err := client.Replays.Run(ctx, exec.ID)
```

## SDK design constraints

- Python SDK is the priority for AI agent integrations; Go SDK for backend services/workers.
- Both SDKs expose the same capability semantics; differences only idiomatic language mapping.
- SDK/API versioning policy and generated-vs-handwritten clients decided with ADR-0005.
- Recording hooks (LLM/tool/external calls) must support redaction and deterministic call identity
  needed for replay; no implicit raw prompt logging by default.

## Open design questions

Transport/protocol, authentication scheme, streaming/polling for updates, SDK packaging names,
retry/backoff semantics, rule definition format, evidence export format, worker protocol.
