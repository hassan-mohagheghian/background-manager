# Workflow: New Feature Development

## Trigger
A requested product capability, scaffolding addition, or behavior change not covered by a bug fix.

## Roles and skills
- Roles: Product Analyst (scope/value), Software Architect (design/boundaries), Go Backend Engineer
  and/or AI Integration Engineer (implementation), Test Engineer (tests), Code Reviewer.
- Skills: `implementation-planning`, relevant domain skills (e.g., `api-design`,
  `durable-execution-design`, `execution-replay`, `ai-agent-integration`), `go-development`,
  `go-testing`, `test-strategy`, `documentation-maintenance`, `code-review`.

## Steps
1. **Confirm scope/value:** link requirement IDs (FR/NFR), selected MVP use case, and acceptance
   criteria. If product direction is unclear, stop and ask.
2. **Check gates:** confirm current milestone in `docs/engineering/development-plan.md` is approved
   for implementation; confirm no open decision blocks the feature.
3. **Design:** define interfaces/boundaries, data flow, failure modes, observability, security/
   privacy implications; update architecture/design docs or ADR if significant.
4. **Plan:** list files/packages, migration needs (if any → database-change workflow), tests
   (normal + failure paths), docs updates, risks, validation commands.
5. **Implement:** smallest vertical slice; follow engineering standards; no unrelated refactors.
6. **Test:** unit + integration/real-DB where relevant + failure/concurrency paths; no skipped tests.
7. **Document:** update canonical docs, FR/NFR traceability, open questions, ADRs.
8. **Validate & review:** run `make validate` and milestone checks; complete `code-review.md`.

## Validation and completion criteria
- Acceptance criteria demonstrably met; requirement IDs referenced.
- Tests cover success and failure paths and pass (including `-race` for Go concurrency code).
- Package/architecture boundaries respected; docs/ADRs updated; validation output reported.
- No new dependency/infrastructure without approval.
- Residual risks/open questions listed.

## Human approvals
Required before first product code, scope/guarantee changes, new dependencies/infrastructure,
API/schema changes, security-sensitive data changes.
