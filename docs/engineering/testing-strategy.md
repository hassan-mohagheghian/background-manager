# Testing Strategy

> Status: Draft strategy; concrete test commands/harness are created with implementation. Reliability
> claims require automated evidence—not manual assertions. Never disable/skip/fake tests to pass.

## Goals

Prove that the system behaves correctly under normal and failure conditions, especially:
worker crashes, duplicate submissions, concurrent execution, DB disconnection, network timeouts,
retries, partial failures, replay consistency/isolation, event integrity, verification failures,
and long-running executions.

## Test layers

| Layer | Scope | Tools/approach (to finalize) |
| --- | --- | --- |
| Unit | Domain state machine, validation, policy/backoff math, canonical hashing, redaction, rule evaluation | Go `testing`, table-driven, deterministic fakes |
| Integration | PostgreSQL repositories/transactions/locks, API handlers, worker lifecycle | Real PostgreSQL (Docker Compose or testcontainers), migrations applied |
| Concurrency | Duplicate submissions, lease contention, stale worker fencing, concurrent event appends | Multiple goroutines/processes against real PG + `go test -race` |
| Fault injection | Crash/restart between side effect and commit, DB disconnect/pause, network timeout, worker kill, clock/lease expiry | Test harness hooks/fault-injecting proxies or DB controls; real process orchestration where feasible |
| Replay | Reconstruct state, recorded-response resolution, zero live LLM/external calls default, mismatch detection, opt-in re-execution | Failing live-call traps/stubs; golden traces; property tests for event fold determinism |
| Evidence/integrity | Hash chain determinism, tamper detection (modify/delete/reorder/truncate), manifest/export verify | Golden vectors + mutation tests; cross-implementation checks if canonicalization spec exists |
| Verification | Rule outcomes pass/fail/error/not_applicable, versioned rules, read-only guarantee, approval/permission checks | Fixture executions/events; rule evaluator tests |
| Performance/load | Claim throughput, event append latency, trace retrieval, connection pool behavior, soak/long-running | Reproducible benchmark/load harness; only then publish numbers |

## Required scenarios (from proposal / acceptance)

- **Worker crash:** kill worker with lease; lease expires; work reclaimed; retry bounded; no lost
  acknowledged state; idempotent step not duplicated.
- **Duplicate submission:** concurrent identical idempotency requests produce one execution/effect;
  mismatched payload rejected.
- **Concurrent execution:** multiple workers claim distinct work without double-claim; same
  execution step serialized; event sequences contiguous/unique.
- **Stale worker:** worker with expired/lost lease cannot commit results/events.
- **DB disconnection:** operations fail cleanly/retry safely; no acknowledged write silently lost;
  worker stops heartbeating/claiming appropriately.
- **Network timeout / partial failure:** external call timeout recorded distinctly; unknown outcome
  handled per idempotency/confirmation policy; partial workflow failure recoverable/visible.
- **Retry behavior:** backoff/jitter, attempt limits, non-retryable classification, dead-letter.
- **Replay consistency:** fixed event history produces same reconstructed state/comparison; default
  replay performs zero live external/LLM calls (prove via tripwire); missing recording errors.
- **Event integrity:** tampering (field change/delete/reorder/truncate) detected with exact location.
- **Verification failures:** violated rule yields `fail` with explanation; evaluator error yields
  `error`; does not mutate execution status.
- **Long-running execution:** timeouts/lease renewal over long waits, cancellation, heartbeats.

## Test design rules

- Test behavior and invariants, not implementation details. Prefer real PostgreSQL for persistence/
  concurrency/locking semantics; mocks only at external boundaries and for pure units.
- Deterministic tests: no unbounded polling; use bounded timeouts/eventually helpers; injected
  clocks for scheduling logic. Each test cleans up DB state/containers.
- Pull-request gate: formatting, vet, unit + relevant integration tests, race detector; full
  integration/fault suite in CI or documented local command before release.
- Flaky tests are bugs: fix or quarantine with tracked issue—never silently skip. Tests must fail
  for the right reason (regression test proves failure before fix where practical).
- Property-based tests useful for event fold/replay determinism, hash chain verification, state
  machine transition legality; load tests need defined baseline/thresholds.
- Every reliability/verification claim in docs must map to an automated test (traceability table
  added during implementation milestones).

## Measurable acceptance criteria (initial, refine per milestone)

| Criterion | Measure |
| --- | --- |
| Worker crash recovery | Test kills worker mid-step; new worker completes within documented lease/retry bounds; no duplicate effect for declared-idempotent step |
| Duplicate prevention | N concurrent identical submissions → exactly one execution/idempotent effect; conflicting payload rejected |
| Stale lease safety | 100% of stale commits rejected in concurrency tests |
| Replay isolation | Zero mock/live external calls during recorded replay (tripwire assertion) |
| Missing recording | Explicit typed replay error; no live fallback |
| Integrity tamper detection | Each mutation class detected with first affected event/sequence reported |
| Verification separation | Rule failure never changes execution lifecycle state (asserted) |
| Race cleanliness | `go test -race` passes for concurrency-sensitive suites |
| Coverage | Meaningful path coverage tracked; no numeric target used to justify weak tests |

## Open testing decisions

Harness for fault injection/process orchestration, CI provider, test database provisioning,
benchmark thresholds/SLOs, and long-running/soak test duration.
