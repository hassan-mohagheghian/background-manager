# Workflow: Release Preparation

## Trigger
Preparing a tagged release/self-hosted artifact/release candidate.

## Roles and skills
- Roles: Code Reviewer/release owner, Security Engineer, Test Engineer, Reliability Engineer,
  Software Architect, Go/Data engineers for release blockers.
- Skills: `release-management`, `test-strategy`, `security-review`, `documentation-maintenance`,
  `performance-engineering` (benchmarks), `go-development` (build/versioning), domain skills for
  changed features.

## Steps
1. **Confirm scope/milestone:** release contents, version/name/license decisions approved, open
   questions/known limitations documented; no unreviewed changes since last validation.
2. **Run full validation:** formatting/vet/unit/integration/fault/replay/race tests, migration
   upgrade test, backup/restore test (when applicable), `make validate`.
3. **Security/supply-chain:** dependency/vuln/license review, container config (non-root, pinned
   images), secrets scan, evidence/trust claims accurate, security sign-off.
4. **Deployment verification:** clean-machine Docker Compose install from docs; upgrade path;
   health/readiness; sample workflow; telemetry endpoints.
5. **Performance/reliability evidence:** reproducible load/soak/benchmark summary with environment
   and limits; no overclaiming.
6. **Docs/release notes:** install/upgrade/rollback docs, compatibility/limitations, changelog,
   known issues, links validated; update validation report.
7. **Tag/artifacts:** produce versioned artifacts per approved process; record checksums/signatures
   if part of policy; human approves publication.

## Validation and completion criteria
- All required checks/tests passed or failures explicitly documented with release decision.
- Clean install + upgrade/backup/restore verified from documentation.
- Security review signed off; SBOM/dependency notes recorded; no secrets in artifacts.
- Release notes/known limitations/open questions accurate; version/tag consistent.
- Human approval to publish recorded.

## Human approvals
Required for version/tag publication, license/name finalization, waiving failed checks, and any
release containing known security/reliability gaps.
