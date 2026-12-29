---
name: go-development
description: Implement or review idiomatic Go code in Tigridia packages with correct package boundaries, interfaces, context propagation, error handling, resource cleanup, and graceful shutdown. Use when writing or modifying Go code, reviewing Go APIs/errors/lifecycle, or scaffolding Go packages once implementation is approved.
---

# Go Development

## Activation conditions
- Writing/reviewing Go code or package structure in `cmd/`/`internal/`/SDK once an implementation
  milestone is approved.
- Reviewing Go error handling, context usage, resource cleanup, or package design.
- Not for design-only work with no Go changes (use architecture skills).

## Required context
- Relevant design/ADR, FR/NFR IDs, acceptance criteria, and the matching workflow.
- [../../docs/engineering/go-standards.md](../../../docs/engineering/go-standards.md),
  [../../docs/design/repository-structure.md](../../../docs/design/repository-structure.md),
  module/tooling configuration when it exists, and existing patterns in the touched package.

## Workflow
1. **Confirm approval and boundary:** verify milestone/approval; identify the owning package and
   dependency direction (domain core vs transport/storage/features). Do not add code to bridge
   open decisions.
2. **Design the API surface:** small consumer-side interfaces, concrete returns, explicit
   dependencies passed via constructors; avoid package globals/`init()`/util packages.
3. **Implement with lifecycle discipline:** pass `context.Context` first; derive/cancel; bounded
   goroutines owned by a component; close resources via `defer`; wire graceful shutdown.
4. **Handle errors explicitly:** wrap with `%w`, use sentinel/typed errors where callers branch,
   log once at boundaries; no swallowed errors/panics for expected failures.
5. **Keep concurrency safe:** protect shared state with ownership/mutex; avoid I/O under locks;
   run `go test -race` for concurrency-sensitive packages.
6. **Handle boundaries:** validate inputs, enforce payload limits, redact sensitive data in logs/
   errors, map domain errors to API codes in transport layer only.
7. **Test:** table-driven unit tests, real dependencies at boundaries, failure/cancellation paths.
8. **Format/vet/test:** `gofmt`, `go vet ./...`, `go test ./...` and `-race` where relevant, then
   `make validate`; report exact commands/results.

## Constraints
- No product code before explicit milestone approval; no fake stubs implying functionality.
- No new dependencies without approval; standard library first.
- Do not import transport/storage implementations into the domain core; do not bypass
  `internal/events` for history writes.

## Expected outputs
- Focused Go changes following repo layout, tests covering normal/failure paths, updated docs/
  ADRs if behavior/interfaces changed, validation output.

## Quality checklist
- [ ] Package boundary/dependency direction respected; no util/god packages.
- [ ] Context propagated/cancelled; goroutines bounded; resources closed; graceful shutdown.
- [ ] Errors wrapped with context; no ignored errors/unexpected panics.
- [ ] Input validation/redaction/security boundaries considered.
- [ ] Tests meaningful and passing incl. race where relevant; validation reported.
