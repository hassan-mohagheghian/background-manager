# ADR-0003: Modular Monolith with Server and Worker Binaries

- **Status:** Accepted (planning)
- **Date:** 2026-12-29
- **Related:** [../core-components.md](../core-components.md), [../../design/repository-structure.md](../../design/repository-structure.md)

## Context

The MVP should be achievable by a solo developer and easy to self-host, while keeping clear
boundaries for future extraction if needed. The proposal explicitly warns against unnecessary
microservices and additional infrastructure.

## Options considered

- **Modular monolith, two binaries sharing `internal/`:** simple deployment, consistent domain
  model, one DB; server and worker can scale independently as processes. Risk: boundary discipline
  must be maintained via package rules.
- **Single binary for everything:** simplest, but conflates API/control plane with worker runtime
  and complicates scaling/security separation.
- **Microservices:** independent scaling/ownership but too much operational/transactional complexity
  for MVP and solo maintainer.

## Decision

Build a modular monolith with `cmd/tigridia-server` and `cmd/tigridia-worker` sharing `internal/`
packages and PostgreSQL. Enforce package boundaries/dependency direction in docs and review. Split
services only if evidence justifies an ADR.

## Consequences

- Need clear package ownership and import-boundary review.
- Cross-process consistency relies on PostgreSQL, not in-process calls.
- Some refactoring may be needed if a component must be extracted later; keep interfaces at
  boundaries that matter.
