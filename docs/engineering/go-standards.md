# Go Engineering Standards

> Status: Mandatory standards for future Go code. Code review must enforce them. Follow official Go
> guidance (Effective Go, Go Code Review Comments, Go modules reference, `go doc`) and record
> deviations in an ADR or documented exception.

## Packages and layout

- Put executables in `cmd/<name>`, private implementation in `internal/<component>`, reusable
  public packages only if explicitly intended for external import.
- Package names are short, lower-case, singular nouns; avoid `util`, `common`, `helpers`, `base`.
- Organize by domain capability, not by technical layer files spread everywhere; avoid cyclic
  imports. Dependencies point inward to `internal/execution` and interfaces.
- No `init()` side effects; pass dependencies explicitly. Avoid package-level mutable state.
- Avoid exposing `internal/` types through public APIs accidentally.

## Interfaces and dependency injection

- Define interfaces at the **consumer** side, only when a real boundary/mocking need exists; keep
  them small (1–3 methods). Accept interfaces, return concrete types (unless abstraction needed).
- Do not create interface per struct "for testability"; use real implementations with fakes only
  where I/O boundaries exist.
- Wire dependencies in `internal/app` via constructor injection; avoid service locators and DI
  frameworks. Use functional options only when construction has many evolving options.

## Context propagation

- Pass `context.Context` as the first parameter to functions doing I/O or blocking work; never
  store it in structs.
- Derive/cancel contexts with `context.WithCancel/Timeout/Deadline`; always call cancel funcs
  (`defer cancel()`).
- Respect cancellation in loops, waits, queries, and external calls; wrap errors without hiding
  cancellation (`errors.Is(err, context.Canceled/DeadlineExceeded)`).
- Do not use `context.Background()` on request paths; only at process boundaries/tests.

## Goroutines and concurrency

- Every goroutine must have a clear owner and bounded lifetime; avoid fire-and-forget goroutines.
- Use `errgroup` (or equivalent structured concurrency) with contexts for sibling tasks; collect
  and return errors; bound concurrency with semaphores/worker pools where needed.
- Prefer channels for ownership/handoff; mutexes/atomics for shared state protection. Keep critical
  sections small; never call external I/O while holding a mutex.
- Run tests with `-race`; concurrency-sensitive changes require race and stress tests. Document
  synchronization/lock ordering. Never copy mutexes (`go vet` catches some cases).
- Graceful shutdown: `signal.NotifyContext` at process entry; stop accepting work, cancel in-flight
  contexts with deadline, wait for goroutines/WaitGroups, close resources; return non-zero on
  shutdown failure. Heartbeat/lease loops must stop promptly.

## Errors

- Return errors; never ignore them (`_ =` only with justified comment for intentional cases).
- Wrap with context using `fmt.Errorf("...: %w", err)`; define sentinel/typed errors for expected
  conditions and use `errors.Is/As`. Do not log the same error at every layer; log once at boundary.
- Do not `panic` for expected failures; `panic` only for programmer errors/unrecoverable startup
  invariants (and document). Map domain errors to API error codes at transport boundary.
- Error messages: lowercase, concise, no secrets/payloads; include stable error codes where useful.

## Resources and lifecycle

- Close files/rows/servers/tickers/contexts with `defer` immediately after acquisition; check
  close errors where meaningful (writes). Use `time.NewTicker` cleanup.
- Bound memory/queues; stream large payloads; enforce size limits.
- Database handles (`pgxpool`, transactions, rows) follow PostgreSQL standards; rollback on error
  and commit explicitly.

## Testing and benchmarks

- Table-driven tests with `t.Run`; `t.Helper()` in helpers; use `t.Cleanup` for teardown.
- Use real PostgreSQL for persistence/transaction/lock semantics; do not substitute SQLite/mocks
  for those claims. Integration tests may use Docker Compose/testcontainers if approved.
- Fail tests deterministically: no arbitrary sleeps for synchronization; use channels/Eventually
  with bounded timeouts. `go test -race ./...` must pass. Benchmarks use `b.ReportAllocs()` and
  realistic sizes; no benchmark claims without committed reproducible harness.

## Logging and observability

- Use structured logging (`log/slog` JSON handler recommended) with request/execution/attempt IDs;
  avoid global loggers in domain packages—inject logger/observer.
- Never log secrets, tokens, raw prompts, or unredacted PII by default. Use redaction helpers.
- Emit OpenTelemetry spans/metrics at boundaries; metric labels low-cardinality (no IDs/URLs).

## Dependencies and tooling

- Standard library first. New dependency requires justification in PR (maintenance, license,
  security, necessity), pinned via Go modules, `go mod tidy` clean, `govulncheck`/vet in CI once
  defined. No abandoned/unlicensed dependencies. Avoid frameworks where stdlib suffices.

## Formatting and static checks

- `gofmt`/`goimports`; `go vet ./...`; `go test -race ./...`; linter configuration decided when
  code begins (document chosen tool; avoid noisy configs). Small focused functions; early returns.
- No premature optimization; benchmark before optimizing; document non-obvious invariants.
