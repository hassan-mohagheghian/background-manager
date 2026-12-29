---
name: go-concurrency
description: Design, implement, or review Go concurrency using goroutines, channels, synchronization, worker pools, errgroup, and race-free shutdown in Tigridia. Use for worker/scheduler loops, parallel step execution, channel pipelines, mutex/atomic usage, or race/deadlock investigations.
---

# Go Concurrency

## Activation conditions
- Adding/reviewing goroutines, channels, worker pools, locks/atomics, timeouts/cancellation,
  heartbeats, background loops, or diagnosing races/deadlocks/leaks.
- Can be used pre-implementation for concurrency design reviews.

## Required context
- [../../docs/engineering/go-standards.md](../../../docs/engineering/go-standards.md),
  [../../docs/engineering/distributed-systems-standards.md](../../../docs/engineering/distributed-systems-standards.md),
  concurrency requirements (ownership, limits, cancellation, shutdown), and touched code design.

## Workflow
1. **Define ownership and lifetime:** who starts each goroutine, what bounds it, how it stops, and
   how errors are collected/propagated. Prefer no concurrency when sequential suffices.
2. **Choose the primitive deliberately:** channels for handoff/ownership, mutexes/RWMutex/atomics
   for shared state, `errgroup` for structured sibling tasks, semaphore/worker pool for bounds.
3. **Propagate context:** derive cancellable contexts; honor cancellation/deadlines in loops,
   selects, channel sends, and I/O; never block forever on unguarded send/receive.
4. **Guard shared state:** keep critical sections small; never hold locks during network/DB calls
   or channel blocking; define lock ordering; avoid copying locks.
5. **Design shutdown:** stop accepting work, cancel, wait via WaitGroup/errgroup, close channels
   from the sender/owner only, handle in-flight cleanup, return errors.
6. **Consider distributed boundary:** in-process locks do not coordinate processes; DB leases/
   fencing belong in `concurrency-control`/`durable-execution-design`.
7. **Test:** deterministic tests with channels/WaitGroups (no sleeps for sync), race detector,
   stress tests, leak checks; verify shutdown paths.
8. **Validate:** `go vet ./...`, `go test -race ./...` for affected packages, `make validate`.

## Constraints
- No fire-and-forget goroutines, unbounded queues, or background loops without cancellation.
- Do not use `time.Sleep` as synchronization in production/tests; use timers/tickers/timers with
  context-aware select.
- Do not rely on in-memory mutexes for cross-worker correctness.

## Expected outputs
- Concurrency design/code diff, ownership/lifetime notes, deterministic tests including race/
  shutdown paths, validation results.

## Quality checklist
- [ ] Every goroutine owned/bounded/stoppable; errors propagated.
- [ ] Context cancellation/deadlines honored on all blocking ops.
- [ ] Shared state protected; no lock held across I/O; no deadlock ordering risk.
- [ ] Channels owned/closed correctly; worker limits/backpressure defined.
- [ ] Race/stress/shutdown tests pass; no sleep-based sync.
