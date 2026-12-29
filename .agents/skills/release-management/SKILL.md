---
name: release-management
description: Prepare and verify Tigridia releases/self-hosted artifacts with versioning, full test/security/upgrade/backup checks, release notes, known limitations, and human publication approval. Use when cutting a release candidate/tag or validating a self-hosted deployment package before publication.
---

# Release Management

## Activation conditions
- Preparing a tagged release, release candidate, or self-hosted deployment package.
- Not for ordinary PR merges or pre-release development.

## Required context
- Release scope/version/name/license decisions, `docs/engineering/development-plan.md` milestone,
  [../../docs/agents/workflows/release-preparation.md](../../../docs/agents/workflows/release-preparation.md),
  validation/test/security/benchmark reports, deployment docs, and known open questions/limitations.

## Workflow
1. **Confirm scope/approvals:** verify release contents, version/tag convention, license/final name
   (if still provisional, state it clearly), milestone acceptance criteria, and that no reserved
   decisions are unresolved for the release.
2. **Freeze/verify code state:** ensure all changes reviewed, no unreviewed commits since
   validation; check working tree clean.
3. **Run full validation matrix:** formatting/lint/vet, unit/integration/concurrency/fault/replay/
   evidence/verification tests, race detector, migration upgrade test from previous release,
   backup/restore test, clean-machine Docker Compose install following docs only.
4. **Security/supply-chain gate:** `security-review` skill sign-off; dependency/vulnerability/
   license review; secrets scan; container hardening (non-root/pinned/minimal); evidence/trust
   claims accurate; SBOM/checksums/signatures as policy requires.
5. **Performance/reliability evidence:** reproducible benchmark/load/soak report with environment
   and limitations; no unmeasured claims; known reliability gaps documented honestly.
6. **Documentation/release notes:** install/upgrade/rollback/backup docs, configuration reference,
   compatibility/limitations, changelog, known issues/open questions, migration notes; validate all
   links.
7. **Prepare artifacts:** build versioned binaries/images with consistent version metadata and
   checksums per approved process; do not commit secrets.
8. **Human approval & publication:** present validation evidence and known limitations; obtain
   explicit human approval before tagging/publishing/pushing; record release decision.

## Constraints
- Do not publish/tag/push without explicit human instruction; do not waive failed checks secretly;
  do not worsen claims to hide limitations.
- Do not introduce new infrastructure/dependencies at release time without prior approval/ADR.

## Expected outputs
- Release checklist with evidence, full validation/security/performance/migration/install results,
  release notes/known limitations, versioned artifacts/checksums (when approved), recorded human
  approval and published release metadata.

## Quality checklist
- [ ] Milestone/acceptance criteria and required approvals confirmed.
- [ ] Full validation matrix + clean install/upgrade/backup-restore run and recorded.
- [ ] Security/supply-chain review signed off; no secrets in artifacts.
- [ ] Benchmarks/limitations documented without overclaiming.
- [ ] Release notes/docs links valid; human approval recorded before publication.
