# Workflow: Bug Investigation and Fix

## Trigger
Unexpected behavior, failing test, crash, data inconsistency, incident follow-up.

## Roles and skills
- Roles: Go Backend Engineer / AI Integration Engineer / Data Engineer (as relevant), Test
  Engineer, Reliability Engineer for concurrency/recovery bugs, Code Reviewer.
- Skills: `debugging`, `implementation-planning`, domain skill, `go-testing`, `test-strategy`,
  `documentation-maintenance`, `code-review`.

## Steps
1. **Reproduce and scope:** capture expected vs actual behavior, environment/version, logs/traces,
   minimal reproduction; do not guess at root cause.
2. **Form hypotheses:** list plausible causes and cheap checks; inspect relevant code/docs/DB state.
3. **Prove root cause:** instrument/test locally as needed; identify the exact failing condition.
4. **Check implications:** similar paths, data affected, reliability/security implications, whether
   docs/spec were wrong or code deviated.
5. **Write regression test first** that fails for the identified cause.
6. **Fix minimally** in the correct layer; avoid masking symptoms or weakening tests/guarantees.
7. **Verify:** regression test passes, related tests/race checks pass, `make validate` passes.
8. **Document:** update docs/ADRs if behavior/spec was ambiguous; note incident follow-ups.

## Validation and completion criteria
- Root cause explained with evidence, not just "fixed".
- Failing regression test added and passes with fix.
- No unexplained behavior changes; docs consistent with actual behavior.
- Validation commands/results reported; open questions listed.

## Human approvals
Required if the fix changes public behavior/guarantees, requires data repair/migration, touches
secrets/security-sensitive paths, or needs a workaround rather than a root-cause fix.
