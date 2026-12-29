# Security Policy

## Current status

Tigridia is pre-release and has no deployed service or supported release versions. The platform
is intended to process sensitive execution data, prompts, tool calls, and potentially
credentials-bearing external responses, so security review is required from the first
implementation milestone.

## Reporting a vulnerability

- Do **not** open a public issue, discussion, or pull request containing exploit details.
- If the repository is hosted on GitHub, use **GitHub Security Advisories** ("Report a
  vulnerability") for private disclosure once the repository is published.
- If no private channel is available yet, contact the repository maintainer directly.
- Include affected paths/versions, a minimal reproduction, impact, and any suggested mitigation.

## Scope notes for reviewers

- Never commit secrets, API keys, or real customer/agent execution payloads to the repository.
- Treat execution traces, prompts, tool arguments, and evidence exports as potentially sensitive.
- Cryptographic integrity features (hash chains, signatures) provide tamper evidence under stated
  trust assumptions; they are not a substitute for access control or correct verification logic.

See [`docs/architecture/security-model.md`](docs/architecture/security-model.md) and
[`docs/engineering/security-standards.md`](docs/engineering/security-standards.md) for the current
security model and standards.
