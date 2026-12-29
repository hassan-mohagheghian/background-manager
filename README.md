# Tigridia (working name)

**Reliable Agent Execution & Verification Platform** — an execution reliability, observability,
replay, verification, and evidence layer for AI agent runs and asynchronous backend workflows.

> **Status: pre-implementation engineering preparation.** This repository currently contains the
> product/architecture/engineering documentation and a ready-to-use AI coding-agent workspace. No
> product code, database migrations, SDKs, or deployable services exist yet. Implementation starts
> only after human approval of a milestone in
> [`docs/engineering/development-plan.md`](docs/engineering/development-plan.md).
>
> **Project name:** "Tigridia" is provisional and not finalized. See
> [`proposal.md`](proposal.md) for the original project proposal (historical input).

## What the platform aims to be

An independent layer that integrates with existing agent frameworks and workflow runtimes rather
than replacing them. Planned capability areas:

1. Execution lifecycle management
2. Durable execution and crash recovery
3. Retry policies, idempotency, and duplicate prevention
4. Execution tracing and observability
5. Deterministic replay from recorded events and external responses
6. Execution verification and policy enforcement
7. Evidence collection and auditability
8. Integrations with existing AI agent frameworks and backend systems

### Boundaries that never change without an approved ADR

- **Replay is not re-execution.** Deterministic replay uses recorded events/responses by default
  and must not repeat external side effects or call an LLM unless controlled re-execution is
  explicitly requested.
- **Deterministic workflow replay ≠ deterministic LLM behavior.**
- **No exactly-once claim.** We distinguish at-least-once delivery, idempotent operations, and
  effectively-once business outcomes.
- **Verification is separate from execution** and from output quality.
- **Hash chains/signatures prove record integrity only under stated trust assumptions**, not
  business correctness or truthful agent decisions.
- **Market gap/differentiation are unvalidated hypotheses.**

## Repository map

| Path | Purpose |
| --- | --- |
| [`docs/`](docs/README.md) | Canonical product, architecture, design, engineering, and agent documentation |
| [`AGENTS.md`](AGENTS.md) | Shared instructions for AI coding agents (Codex, Cursor, Copilot, Claude Code, others) |
| [`.agents/skills/`](.agents/README.md) | Canonical Agent Skills library (28 focused skills) |
| [`.claude/skills/`](.claude/skills/) | Symlinks so Claude Code loads the canonical skills |
| [`docs/agents/`](docs/agents/README.md) | Platform support log, roles, workflows, skill index |
| [`scripts/`](scripts/validate_workspace.py) | Workspace validation script (not product code) |
| `cmd/`, `internal/`, `api/`, `migrations/`, `sdk/`, `examples/`, `tests/`, `deploy/` | Placeholders for future implementation (no code yet) |

## Start here

- **Humans:** [docs/README.md](docs/README.md) → [vision](docs/vision.md) →
  [problem statement](docs/problem-statement.md) → [MVP scope](docs/mvp-scope.md) →
  [development plan](docs/engineering/development-plan.md).
- **AI agents:** [AGENTS.md](AGENTS.md) → [skills index](docs/agents/skills-index.md) →
  [workflows](docs/agents/workflows/README.md) → [roles](docs/agents/roles/README.md).
- **Open decisions:** [docs/open-questions.md](docs/open-questions.md) — do not silently resolve.
- **Validation:** `make validate` (runs `python3 scripts/validate_workspace.py`).

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). License has not been
selected yet; do not assume a license until a maintainer decision/ADR is recorded.
