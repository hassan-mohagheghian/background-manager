---
name: go-testing
description: Write or review Go unit, integration, benchmark, fuzz, and race-enabled tests for Tigridia, including deterministic helpers and failure-path coverage. Use when adding tests for Go changes, designing testable Go APIs, or investigating flaky/weak tests.
---

# Go Testing

## Activation conditions
- Adding/reviewing Go tests, test helpers, benchmarks, fuzz targets, or races.
- Designing a Go API that needs testability at I/O boundaries.
- Not for overall test planning across the platform (use `test-strategy`).

## Required context
- Acceptance criteria/FR/NFR, touched code/design, [../../docs/engineering/go-standards.md](../../../docs/engineering/go-standards.md),
  [../../docs/engineering/testing-strategy.md](../../../docs/engineering/testing-strategy.md), and
  existing test conventions/helpers in the repo.

## Workflow
1. **Identify behaviors and failure modes:** normal, boundary, error, cancellation, concurrent,
   and regression cases; map to criteria. Avoid tests coupled to implementation details.
2. **Choose the right level:** pure unit tests for logic; real PostgreSQL integration tests for
   persistence/transaction/locking; process-level tests for crash/recovery (use
   `fault-injection-testing`).
3. **Write deterministic tests:** table-driven with `t.Run`, `t.Helper()`, `t.Cleanup()`,
   bounded timeouts/`context`, injected clocks/fakes at I/O seams; no sleeps for synchronization.
4. **Assert meaningfully:** check outcomes/invariants and error types/codes; avoid asserting log
   strings or internals unless contract. Include negative/unauthorized/redaction cases when relevant.
5. **Add regression tests for bugs** that fail before the fix and pass after (where practical).
6. **Benchmarks/fuzz:** benchmark realistic sizes with `b.ReportAllocs`/`b.ResetTimer`; fuzz
   parsers/canonicalization; keep runtime bounded and seeds reproducible.
7. **Run tests:** `go test ./...` affected packages, `go test -race` for concurrency-sensitive
   packages, `go vet`, coverage only where meaningful; report exact commands/results.
8. **Avoid flakiness:** isolate DB state, use unique IDs/transactions/cleanup, retry only real
   async waits with bounded eventually helpers.

## Constraints
- Never skip/disable/delete failing tests to pass; do not mock away semantics under test.
- No network access in unit tests unless explicitly an integration test with local setup.
- Do not claim reliability/race safety without `-race`/stress evidence where relevant.

## Expected outputs
- Tests/helpers/benchmarks/fuzz targets committed, deterministic and readable; documented test
  commands; validation results; notes on any untested paths/limits.

## Quality checklist
- [ ] Success, failure, cancellation, and boundary paths covered where applicable.
- [ ] Real PostgreSQL used for DB semantics; fakes only at real boundaries.
- [ ] Tests deterministic/isolated with cleanup; no sleep-based sync.
- [ ] Race/benchmark/fuzz tests run as appropriate; results reported.
- [ ] Regression/negative/redaction tests included where relevant.
