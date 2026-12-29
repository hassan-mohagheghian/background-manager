# Repository Structure

## Layout

```text
.
├── AGENTS.md                  # Shared root instructions for coding agents
├── CLAUDE.md                  # Imports AGENTS.md (+ minimal Claude notes)
├── CONTRIBUTING.md            # Human contribution workflow
├── SECURITY.md                # Vulnerability reporting / security notes
├── README.md                  # Human-facing project overview
├── Makefile                   # Workspace validation targets
├── proposal.md                # Original proposal (historical input)
├── .github/
│   ├── copilot-instructions.md
│   └── PULL_REQUEST_TEMPLATE.md
├── .agents/
│   ├── README.md
│   └── skills/<skill>/SKILL.md   # Canonical Agent Skills library
├── .claude/
│   └── skills/<skill> -> ../../.agents/skills/<skill>  # Symlinks for Claude Code
├── docs/
│   ├── README.md
│   ├── validation-report.md
│   ├── <product docs>.md
│   ├── architecture/          # System design, components, models, ADRs
│   ├── design/                # Technical design, API/SDK design, repo structure
│   ├── engineering/           # Go/PostgreSQL/distributed/security/testing standards, plans
│   └── agents/                # Platform support, skill index, roles, workflows
├── api/                       # openapi/ and proto/ contracts (none finalized yet)
├── cmd/
│   ├── tigridia-server/       # API/orchestration server entrypoint (future)
│   └── tigridia-worker/       # Worker entrypoint (future)
├── internal/                  # Private core packages (see boundaries below)
│   ├── app/ api/ execution/ scheduler/ worker/ events/
│   ├── storage/postgres/ replay/ verification/ evidence/ observability/
├── migrations/                # PostgreSQL migrations (future)
├── sdk/{go,python}/           # SDKs (future)
├── examples/{go,python}/      # Runnable examples (future)
├── tests/{integration,concurrency,fault,replay}/  # System tests (future)
├── deploy/{docker,compose}/   # Self-hosted deployment (future)
└── scripts/                   # Workspace validation (not product code)
```

## Package responsibilities and dependency boundaries

- `cmd/*` are thin entrypoints; wiring in `internal/app`. Both binaries share `internal/`
  packages; no domain logic in `main`.
- `internal/execution` is the domain core (entities, state machine, invariants). It defines
  interfaces for what it needs (persistence, clock, event recorder) and does not import transport,
  storage, or observability implementations.
- `internal/events` owns event model/recording; all history writes go through it. It must not be
  bypassed by feature packages.
- `internal/storage/postgres` implements persistence interfaces using pgx; no domain policy.
- `internal/scheduler` and `internal/worker` orchestrate work; they coordinate via DB-backed
  leases, not shared memory. `worker` executes steps; `scheduler` decides eligibility.
- `internal/replay` and `internal/verification` read recorded facts; they must not mutate execution
  history. `internal/evidence` provides integrity/export/audit.
- `internal/api` is transport only; depends on domain application services, not storage internals.
- `internal/observability` provides logging/metrics/tracing/redaction helpers used across packages.
- `sdk/*` depend on public API contracts only; never import Go `internal/`.
- `tests/*` exercise cross-package behavior against real PostgreSQL where semantics matter.

## Rules

- No premature microservices or extra infrastructure (see [../out-of-scope.md](../out-of-scope.md)).
- Add a directory only when it has a clear owner/responsibility and is referenced by a milestone.
- Future code must follow [../engineering/go-standards.md](../engineering/go-standards.md) and
  [../engineering/postgresql-standards.md](../engineering/postgresql-standards.md).
