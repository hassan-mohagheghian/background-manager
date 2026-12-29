# AGENTS.md — Tigridia

Tigridia (working name, not finalized) is a **Reliable Agent Execution & Verification Platform**:
an execution reliability, observability, replay, verification, and evidence layer for AI agent
runs and asynchronous backend workflows.

**Current phase: pre-implementation engineering preparation.** Do not write product code,
database schemas/migrations, SDK implementations, or deployable services until a milestone in
[docs/engineering/development-plan.md](docs/engineering/development-plan.md) is explicitly
approved by a human maintainer. Documentation, agent workspace files, templates, and validation
scripts are in scope.

## Start here

Read only what the task needs, in this order:

1. [docs/README.md](docs/README.md) — documentation map.
2. [docs/vision.md](docs/vision.md), [docs/product-requirements.md](docs/product-requirements.md),
   [docs/mvp-scope.md](docs/mvp-scope.md), [docs/out-of-scope.md](docs/out-of-scope.md).
3. Relevant architecture docs under [docs/architecture/](docs/architecture/system-overview.md) and
   ADRs under [docs/architecture/decisions/README.md](docs/architecture/decisions/README.md).
4. Relevant engineering standards under [docs/engineering/](docs/engineering/go-standards.md).
5. The matching skill in `.agents/skills/` (index: [docs/agents/skills-index.md](docs/agents/skills-index.md)).
6. For non-trivial work, follow a workflow in
   [docs/agents/workflows/](docs/agents/workflows/new-feature.md) and adopt a role from
   [docs/agents/roles/](docs/agents/roles/software-architect.md).
7. [docs/open-questions.md](docs/open-questions.md) — assumptions and unresolved decisions.
   Do not silently resolve an open decision.

## Non-negotiable domain constraints

- **Replay is not re-execution.** Deterministic replay uses recorded events and external responses
  by default. It must not repeat external side effects or call an LLM again unless the user/caller
  explicitly requests controlled re-execution.
- **Deterministic workflow replay ≠ deterministic LLM behavior.** Never claim replay guarantees
  identical model outputs.
- **Do not claim exactly-once execution.** Distinguish at-least-once delivery, idempotent
  operations, and effectively-once business outcomes, and state the boundaries of any guarantee.
- **Verification is separate from execution.** Execution correctness, event integrity,
  business-rule compliance, and output quality are different properties. Do not conflate them.
- **Hash chains and signatures prove record integrity under stated trust assumptions only.** They
  do not prove that agent decisions, outputs, or external data were truthful.
- **Market gap and differentiation are hypotheses.** Label assumptions, verified facts, and open
  questions explicitly. Cite primary sources for technical claims.

## Repository map

| Path | Purpose |
| --- | --- |
| `docs/` | Canonical product, architecture, design, and engineering documentation |
| `docs/architecture/decisions/` | Architecture Decision Records (ADRs) |
| `docs/agents/` | Agent platform research, roles, workflows, skill index |
| `.agents/skills/` | Canonical Agent Skills library (`agentskills.io` format) |
| `.claude/skills/` | Symlinks to canonical skills so Claude Code loads the same files |
| `api/` | Future API contracts (OpenAPI/gRPC); none finalized yet |
| `sdk/`, `examples/`, `tests/`, `deploy/` | Future implementation locations; placeholders only |
| `scripts/` | Workspace validation tooling (not product code) |
| `proposal.md` | Original proposal; historical input, do not rewrite |

## Working agreement

1. **Orient first.** Identify the affected docs, ADRs, role, workflow, and skill. If a required
   decision is marked open, stop and ask.
2. **Plan before editing** for anything non-trivial: files, approach, validation, risks. Use the
   `implementation-planning` skill.
3. **Keep changes small and scoped.** No drive-by refactors, no premature abstractions or
   microservices, no new infrastructure (Kafka, Redis, Kubernetes, etc.) without an approved ADR.
4. **Documentation is part of the change.** Update the affected canonical doc/ADR when behavior,
   interfaces, guarantees, or decisions change. Never duplicate a rule across docs; link instead.
5. **Verify before claiming done.** Run `make validate`. When implementation begins, also run the
   build, tests, race detector, and linters defined for that milestone; report exactly what ran.
6. **Be honest about gaps.** State unresolved questions, untested paths, and limitations.

## Engineering standards (details in `docs/engineering/`)

- Go core: idiomatic Go, context propagation, bounded goroutines with deterministic shutdown,
  wrapped errors, explicit interfaces at consumer boundaries, no `panic` for expected failures.
- PostgreSQL: migrations are forward-only and reviewed; transactions are explicit; concurrency
  relies on leases, constraints, and locking—not in-process assumptions.
- Security: no secrets in logs or commits; redact sensitive execution payloads; least privilege;
  validate all external input; new dependencies require review.
- Observability: structured logs, OpenTelemetry traces/metrics, stable low-cardinality metric names.
- Tests: prove failure/recovery paths, not only happy paths. Never skip, disable, or fake checks to
  make a task pass.

## Git and commits

- Conventional Commit-style subjects: `<type>(<scope>): <imperative summary>` (e.g.
  `docs(architecture): clarify replay boundary`), 72 characters or fewer.
- One logical change per commit; no mixed refactors and feature work.
- Never commit secrets, credentials, tokens, or real customer/execution data.
- Do not rewrite shared history or push without explicit human instruction.

## When to ask for human approval

Stop and request approval before: changing the project name or license; finalizing the API
transport or public API contract; writing the first product code; introducing or removing
dependencies; changing schemas/migrations; changing delivery guarantees, replay semantics, or
verification claims; handling secrets/credentials or tenant-isolation design; adding
infrastructure; deleting or renaming documentation/skills/ADRs; releasing.

## Prohibited shortcuts

- Do not modify `proposal.md` to fit an implementation.
- Do not present hypotheses or unverified assumptions as facts.
- Do not invent APIs, benchmarks, test results, or compatibility claims.
- Do not create duplicate tool-specific copies of shared instructions; use the shared sources.
- Do not add placeholder code or stub packages that imply working functionality.

## Agent platform notes

- This file is the shared root instruction source for Codex, Cursor, GitHub Copilot, Claude Code,
  and other AGENTS.md-aware tools. See
  [docs/agents/platform-support.md](docs/agents/platform-support.md) for verified formats.
- `CLAUDE.md` imports this file; `.claude/skills/` symlinks canonical skills from `.agents/skills/`.
- `.github/copilot-instructions.md` adds GitHub Copilot-specific guidance without duplicating this file.
