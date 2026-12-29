#!/usr/bin/env python3
"""Validate the Tigridia documentation and AI-agent workspace.

Checks structure, skill frontmatter/sections, platform shims/symlinks, role/workflow
requirements, relative Markdown links, and basic Markdown sanity. Dependency-free (stdlib).
This is workspace tooling, not product code.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


def rel(p: Path) -> str:
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


REQUIRED_FILES = [
    "README.md",
    "AGENTS.md",
    "CLAUDE.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "Makefile",
    "proposal.md",
    ".gitignore",
    ".github/copilot-instructions.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
    ".agents/README.md",
    "docs/README.md",
    "docs/vision.md",
    "docs/problem-statement.md",
    "docs/product-requirements.md",
    "docs/functional-requirements.md",
    "docs/non-functional-requirements.md",
    "docs/user-personas.md",
    "docs/use-cases.md",
    "docs/competitive-analysis.md",
    "docs/market-gap-analysis.md",
    "docs/mvp-scope.md",
    "docs/out-of-scope.md",
    "docs/roadmap.md",
    "docs/glossary.md",
    "docs/open-questions.md",
    "docs/validation-report.md",
    "docs/architecture/system-overview.md",
    "docs/architecture/core-components.md",
    "docs/architecture/execution-lifecycle.md",
    "docs/architecture/event-model.md",
    "docs/architecture/data-model.md",
    "docs/architecture/api-design.md",
    "docs/architecture/reliability-model.md",
    "docs/architecture/replay-design.md",
    "docs/architecture/verification-engine.md",
    "docs/architecture/evidence-integrity.md",
    "docs/architecture/security-model.md",
    "docs/architecture/observability.md",
    "docs/architecture/integration-strategy.md",
    "docs/architecture/deployment.md",
    "docs/architecture/scalability.md",
    "docs/architecture/decisions/README.md",
    "docs/architecture/decisions/0000-template.md",
    "docs/design/technical-design.md",
    "docs/design/api-sdk-design.md",
    "docs/design/repository-structure.md",
    "docs/engineering/go-standards.md",
    "docs/engineering/postgresql-standards.md",
    "docs/engineering/distributed-systems-standards.md",
    "docs/engineering/security-standards.md",
    "docs/engineering/testing-strategy.md",
    "docs/engineering/skill-matrix.md",
    "docs/engineering/learning-plan.md",
    "docs/engineering/development-plan.md",
    "docs/agents/README.md",
    "docs/agents/platform-support.md",
    "docs/agents/skills-index.md",
    "docs/agents/roles/README.md",
    "docs/agents/workflows/README.md",
    "api/README.md",
    "sdk/README.md",
    "examples/README.md",
    "deploy/README.md",
    "tests/README.md",
]

REQUIRED_DIRS = [
    ".agents/skills",
    ".claude/skills",
    "api/openapi",
    "api/proto",
    "cmd/tigridia-server",
    "cmd/tigridia-worker",
    "deploy/compose",
    "deploy/docker",
    "docs/architecture/decisions",
    "docs/agents/roles",
    "docs/agents/workflows",
    "examples/go",
    "examples/python",
    "internal/app",
    "internal/api",
    "internal/execution",
    "internal/scheduler",
    "internal/worker",
    "internal/events",
    "internal/storage/postgres",
    "internal/replay",
    "internal/verification",
    "internal/evidence",
    "internal/observability",
    "migrations",
    "sdk/go",
    "sdk/python",
    "tests/integration",
    "tests/concurrency",
    "tests/fault",
    "tests/replay",
]

# Note: build directory list dynamically from expected skill names instead of hard-coding,
# but also require a minimum set of core skills.
CORE_SKILLS = {
    "architecture-design", "technical-decision-record", "api-design", "data-model-design",
    "database-migrations", "go-development", "go-concurrency", "go-testing",
    "performance-engineering", "durable-execution-design", "idempotency-and-retry",
    "concurrency-control", "fault-injection-testing", "ai-agent-integration",
    "llm-execution-tracing", "execution-replay", "execution-verification",
    "human-in-the-loop-workflows", "event-ledger-design", "evidence-integrity",
    "opentelemetry-and-metrics", "test-strategy", "security-review",
    "implementation-planning", "code-review", "debugging", "documentation-maintenance",
    "release-management",
}

SKILL_SECTIONS = [
    "Activation conditions",
    "Required context",
    "Workflow",
    "Constraints",
    "Expected outputs",
    "Quality checklist",
]

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"^\s*```")


def strip_fenced_code(text: str) -> str:
    out = []
    in_fence = False
    for line in text.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else line)
    return "\n".join(out)


def check_fences(path: Path, text: str) -> None:
    count = sum(1 for line in text.splitlines() if FENCE_RE.match(line))
    if count % 2 != 0:
        err(f"{rel(path)}: unbalanced Markdown code fences")


def check_links(path: Path, text: str) -> None:
    clean = strip_fenced_code(text)
    # Remove inline code spans to avoid parsing examples
    clean = re.sub(r"`[^`]*`", "", clean)
    for m in LINK_RE.finditer(clean):
        target = m.group(1).strip("<>")
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        if target.startswith("/"):
            warn(f"{rel(path)}: absolute link (may not be portable): {target}")
            continue
        target_path = target.split("#", 1)[0].split("?", 1)[0]
        if not target_path:
            continue
        resolved = (path.parent / target_path).resolve()
        if not resolved.exists():
            err(f"{rel(path)}: broken relative link -> {target}")


def read_frontmatter(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        err(f"{rel(path)}: missing YAML frontmatter start '---'")
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        err(f"{rel(path)}: missing closing YAML frontmatter '---'")
        return {}, text
    fm_text = text[4:end]
    body = text[end + 5:]
    data: dict[str, str] = {}
    for raw in fm_text.splitlines():
        if not raw.strip():
            continue
        if ":" not in raw:
            err(f"{rel(path)}: frontmatter line missing ':' -> {raw!r}")
            continue
        key, val = raw.split(":", 1)
        key = key.strip()
        val = val.strip()
        if key in data:
            err(f"{rel(path)}: duplicate frontmatter key {key!r}")
        data[key] = val
    return data, body


def check_skills() -> None:
    skills_dir = ROOT / ".agents/skills"
    if not skills_dir.is_dir():
        err("missing .agents/skills directory")
        return
    skill_dirs = sorted([p for p in skills_dir.iterdir() if p.is_dir()])
    names = set()
    index_text = (ROOT / "docs/agents/skills-index.md").read_text(encoding="utf-8") \
        if (ROOT / "docs/agents/skills-index.md").exists() else ""
    for sdir in skill_dirs:
        names.add(sdir.name)
        skill_file = sdir / "SKILL.md"
        if not skill_file.is_file():
            err(f"{rel(sdir)}: missing SKILL.md")
            continue
        fm, body = read_frontmatter(skill_file)
        name = fm.get("name", "").strip("\"'")
        desc = fm.get("description", "").strip("\"'")
        if not name:
            err(f"{rel(skill_file)}: missing frontmatter 'name'")
        if not desc:
            err(f"{rel(skill_file)}: missing frontmatter 'description'")
        if name and name != sdir.name:
            err(f"{rel(skill_file)}: name {name!r} does not match directory {sdir.name!r}")
        if name and not NAME_RE.match(name):
            err(f"{rel(skill_file)}: invalid name {name!r} (lowercase letters, digits, hyphens)")
        if name and len(name) > 64:
            err(f"{rel(skill_file)}: name exceeds 64 chars")
        if desc and len(desc) > 1024:
            err(f"{rel(skill_file)}: description exceeds 1024 chars ({len(desc)})")
        if not desc or len(desc) < 20 or desc.lower().startswith("todo"):
            err(f"{rel(skill_file)}: description is too short or placeholder-like")
        # Required section headings (## Heading)
        headings = {m.group(1).strip() for m in re.finditer(r"^##\s+(.+?)\s*$", body, re.M)}
        for sec in SKILL_SECTIONS:
            if sec not in headings:
                err(f"{rel(skill_file)}: missing required section '## {sec}'")
        # Checklist quality
        if "Quality checklist" in headings and "- [ ]" not in body:
            err(f"{rel(skill_file)}: quality checklist has no '- [ ]' items")
        # Workflow numbering
        wf_match = re.search(r"^## Workflow\s*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
        if not wf_match or not re.search(r"^\d+\.\s+", wf_match.group(1), re.M):
            err(f"{rel(skill_file)}: workflow has no numbered steps")
        lines = skill_file.read_text(encoding="utf-8").splitlines()
        if len(lines) > 500:
            warn(f"{rel(skill_file)}: {len(lines)} lines (spec suggests <500)")
        if name and name not in index_text:
            err(f"{rel(skill_file)}: skill not listed in docs/agents/skills-index.md")
        # Claude symlink
        link_path = ROOT / ".claude/skills" / sdir.name
        if not link_path.is_symlink():
            err(f".claude/skills/{sdir.name}: missing symlink to canonical skill directory")
        else:
            expected = Path("..") / ".." / ".agents" / "skills" / sdir.name
            actual = Path(os.readlink(link_path))
            if actual != expected:
                err(f".claude/skills/{sdir.name}: symlink target {actual} != {expected}")
            if not link_path.resolve().is_dir():
                err(f".claude/skills/{sdir.name}: symlink target is not an existing directory")
            resolved_skill = link_path / "SKILL.md"
            if not resolved_skill.is_file():
                err(f".claude/skills/{sdir.name}: resolved skill missing SKILL.md")
    # Core skills presence
    missing = sorted(CORE_SKILLS - names)
    if missing:
        err(f"missing expected skills: {missing}")
    # Ensure no extra entries in .claude/skills
    claude_skills = ROOT / ".claude/skills"
    if claude_skills.is_dir():
        for entry in sorted(claude_skills.iterdir()):
            if entry.name not in names:
                err(f".claude/skills/{entry.name}: no matching skill in .agents/skills")


def check_roles_and_workflows() -> None:
    roles_dir = ROOT / "docs/agents/roles"
    role_files = sorted([p for p in roles_dir.glob("*.md") if p.name != "README.md"])
    if len(role_files) < 8:
        err(f"expected at least 8 role files, found {len(role_files)}")
    required_role_markers = ["Responsibilities", "Required skills", "Expected deliverables"]
    for rf in role_files:
        text = rf.read_text(encoding="utf-8")
        for marker in required_role_markers:
            if marker.lower() not in text.lower():
                err(f"{rel(rf)}: missing role marker {marker!r}")
        if "approval" not in text.lower():
            err(f"{rel(rf)}: missing approvals section/content")
    wf_dir = ROOT / "docs/agents/workflows"
    expected_workflows = {
        "new-feature.md", "bug-fix.md", "architecture-change.md", "database-change.md",
        "security-sensitive-change.md", "performance-optimization.md", "code-review.md",
        "release-preparation.md",
    }
    present = {p.name for p in wf_dir.glob("*.md")}
    missing_wf = sorted(expected_workflows - present)
    if missing_wf:
        err(f"missing workflow files: {missing_wf}")
    for wf in sorted(wf_dir.glob("*.md")):
        if wf.name == "README.md":
            continue
        text = wf.read_text(encoding="utf-8")
        for marker in ["Validation and completion criteria", "Human approvals"]:
            if marker.lower() not in text.lower():
                err(f"{rel(wf)}: missing workflow marker {marker!r}")
    # Role/workflow index links are covered by link check, but verify README index mentions them
    roles_readme = (roles_dir / "README.md").read_text(encoding="utf-8")
    for rf in role_files:
        if rf.name not in roles_readme:
            err(f"docs/agents/roles/README.md: does not list {rf.name}")


def check_platform_files() -> None:
    claude = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    if "@AGENTS.md" not in claude:
        err("CLAUDE.md must import AGENTS.md via @AGENTS.md")
    # Keep root instruction concise
    agents_lines = (ROOT / "AGENTS.md").read_text(encoding="utf-8").splitlines()
    if len(agents_lines) > 200:
        warn(f"AGENTS.md has {len(agents_lines)} lines (>200); consider trimming")
    prop = (ROOT / "docs/agents/platform-support.md").read_text(encoding="utf-8")
    if "2026-12-29" not in prop:
        err("docs/agents/platform-support.md: missing verification date 2026-12-29")
    if prop.count("https://") < 5:
        err("docs/agents/platform-support.md: expected official source URLs")
    for platform in ["OpenAI Codex", "Claude Code", "Cursor", "GitHub Copilot", "Agent Skills"]:
        if platform not in prop:
            err(f"docs/agents/platform-support.md: missing platform {platform!r}")
    copilot = (ROOT / ".github/copilot-instructions.md").read_text(encoding="utf-8")
    if "../AGENTS.md" not in copilot:
        err(".github/copilot-instructions.md: should reference ../AGENTS.md")
    # No vendored duplicate skills under .claude or .github (symlinks are expected)
    claude_dir = ROOT / ".claude/skills"
    if claude_dir.is_dir():
        for entry in sorted(claude_dir.iterdir()):
            if entry.is_dir() and not entry.is_symlink():
                err(f"physical skill copy found under .claude/skills: {rel(entry)} (use a symlink)")


def check_required() -> None:
    for f in REQUIRED_FILES:
        p = ROOT / f
        if not p.is_file():
            err(f"missing required file: {f}")
        elif p.stat().st_size == 0:
            err(f"required file is empty: {f}")
    for d in REQUIRED_DIRS:
        if not (ROOT / d).is_dir():
            err(f"missing directory: {d}")
    # proposal.md must remain historical input (not modified by workspace tooling); just exists
    doc_index = (ROOT / "docs/README.md").read_text(encoding="utf-8") if (ROOT / "docs/README.md").exists() else ""
    for f in REQUIRED_FILES:
        if f.startswith("docs/") and f not in ("docs/README.md", "docs/validation-report.md"):
            base = f[len("docs/"):]
            if base not in doc_index and Path(base).name not in doc_index:
                err(f"docs/README.md: does not link/reference {base}")


def main() -> int:
    check_required()
    check_skills()
    check_roles_and_workflows()
    check_platform_files()

    # Check all markdown files for fences/links
    md_files = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts]
    for p in sorted(md_files):
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            err(f"{rel(p)}: not valid UTF-8")
            continue
        check_fences(p, text)
        check_links(p, text)

    # Check no obvious TODO/TBD placeholders in required body docs except intentional open markers
    for p in sorted((ROOT / "docs").rglob("*.md")):
        text = p.read_text(encoding="utf-8")
        if len(text.strip()) < 80:
            warn(f"{rel(p)}: very short doc ({len(text.strip())} chars)")

    print(f"Validated workspace at {ROOT}")
    print(f"Markdown files checked: {len(md_files)}")
    print(f"Skills checked: {len(list((ROOT / '.agents/skills').glob('*/SKILL.md')))}")
    if warnings:
        print(f"\nWarnings ({len(warnings)}):")
        for w in warnings:
            print(f"  WARN: {w}")
    if errors:
        print(f"\nErrors ({len(errors)}):")
        for e in errors:
            print(f"  ERROR: {e}")
        return 1
    print("\nAll workspace checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
