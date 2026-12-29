# ADR-0001: Go for the Core Engine

- **Status:** Accepted (planning) — from proposal; revisit if validated requirements contradict
- **Date:** 2026-12-29
- **Related:** [../../engineering/go-standards.md](../../engineering/go-standards.md)

## Context

The core platform needs durable orchestration, concurrency (workers/schedulers), low operational
overhead for self-hosting, and a single deployable binary/container suitable for a solo developer.

## Options considered

- **Go:** strong concurrency primitives, fast static binaries, simple deployment, good
  PostgreSQL/pgx and OpenTelemetry ecosystems; lower-level than dynamic languages (more explicit
  error handling), Python workers/integrations require a separate boundary/SDK.
- **Rust:** strong safety/performance but steeper learning/development cost for a solo developer
  and smaller talent pool; slower iteration.
- **Python/Node/Java:** faster iteration for some, but heavier runtime/operational profile or
  weaker fit for high-concurrency infrastructure; Python is retained for SDK/integrations.

## Decision

Use Go for the core engine/server/worker. Keep Python for the primary agent integration SDK and
allow non-Go components where more appropriate. Do not force the Python execution runtime into Go.

## Consequences

- Need strong Go standards (context, goroutine lifecycle, error handling) and learning plan.
- Python agent code integration requires an explicit protocol/boundary (open design question).
- Verify performance assumptions with benchmarks before claiming targets.
