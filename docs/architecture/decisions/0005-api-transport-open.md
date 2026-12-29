# ADR-0005: API Transport Selection

- **Status:** Open — no transport chosen
- **Date:** 2026-12-29
- **Related:** [../api-design.md](../api-design.md), [../../design/api-sdk-design.md](../../design/api-sdk-design.md), [../../open-questions.md](../../open-questions.md)

## Context

The proposal requires evaluating HTTP/REST vs gRPC before choosing. We need an API that supports
execution creation/query, trace retrieval, replay/verification/evidence operations, Python and Go
SDKs, self-hosted operation, and future streaming/async updates.

## Options considered (evaluation pending)

- **HTTP/JSON (OpenAPI):** broad tooling/familiarity, easy debugging, good Python support; streaming
  may need SSE/WebSocket/polling; schema/codegen discipline required.
- **gRPC (protobuf):** strong contracts/streaming/codegen, efficient; less browser-friendly, extra
  tooling/proxy considerations, potentially heavier for simple self-hosted adoption.
- **Hybrid:** gRPC internal/worker protocol + HTTP public API (or both via gateway)—evaluate
  complexity.

## Decision

**No decision yet.** Do not implement transport-specific handlers/contracts until an evaluation
(prototype/benchmark/SDK ergonomics) is completed and this ADR is updated to Accepted.

## Consequences

- Blocks public API/SDK implementation; documentation and domain design can proceed.
- Worker communication protocol may be decided separately from public API transport.
