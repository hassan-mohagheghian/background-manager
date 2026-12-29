# GitHub Copilot instructions — Tigridia

The canonical repository instructions are in [`AGENTS.md`](../AGENTS.md). Follow them. This file
only highlights review- and change-specific expectations for GitHub Copilot; do not treat it as a
replacement for `AGENTS.md` or the docs it links to.

## Project snapshot

- Tigridia (working name) is a Reliable Agent Execution & Verification Platform.
- The repository is currently in **pre-implementation** documentation and agent-workspace phase.
- Go is the planned core language; PostgreSQL is the planned store; Python and Go SDKs are planned.
- Do not generate product implementation, migrations, or SDK code until a human approves an
  implementation milestone in `docs/engineering/development-plan.md`.

## Change expectations

- Update the relevant canonical doc or ADR when changing behavior, interfaces, or guarantees.
- Preserve the domain constraints in `AGENTS.md` (replay uses recorded events; no exactly-once
  claims; integrity is not truth; verification is separate from execution).
- Keep changes small; do not add dependencies, infrastructure, or services without approval.
- When code exists, require tests for failure and recovery paths, not only happy paths.

## Review checklist

- Is every claim backed by a reference or labeled as an assumption/hypothesis?
- Are relative Markdown links valid?
- Are secrets, credentials, or real execution payloads absent?
- Does any new skill follow the Agent Skills format and avoid duplicating an existing skill?
- Is the change consistent with the affected workflow in `docs/agents/workflows/`?
