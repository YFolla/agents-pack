#!/usr/bin/env python3
"""Validate the public v1 agents-pack bundle."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def fail(message: str) -> None:
    print(f"[fail] {message}")
    raise SystemExit(1)


def require(condition: bool, message: str) -> None:
    if not condition:
        fail(message)


def read_text(path: Path) -> str:
    require(path.exists(), f"Missing required file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def main() -> int:
    required_files = [
        ROOT / "README.md",
        ROOT / "pack-manifest.json",
        ROOT / "docs" / "v1-bundle.md",
        ROOT / ".codex" / "project-plan.md",
        ROOT / ".codex" / "contracts" / "founder-v1-pack.md",
    ]
    for path in required_files:
        require(path.exists(), f"Missing required file: {path.relative_to(ROOT)}")

    manifest = json.loads(read_text(ROOT / "pack-manifest.json"))
    all_skills = (
        manifest["core_workflow_skills"]
        + manifest["specialist_skills"]
        + manifest["support_skills"]
    )
    all_agents = manifest["agents"]

    for skill in all_skills:
        skill_dir = ROOT / "skills" / skill
        require(skill_dir.is_dir(), f"Missing skill directory: skills/{skill}")
        read_text(skill_dir / "SKILL.md")
        yaml_text = read_text(skill_dir / "agents" / "openai.yaml")
        require(
            "allow_implicit_invocation: false" in yaml_text,
            f"Skill must stay explicit-only: skills/{skill}/agents/openai.yaml",
        )

    for agent in all_agents:
        read_text(ROOT / "agents" / agent / "AGENTS.md")

    readme = read_text(ROOT / "README.md")
    for required_heading in [
        "## Included in v1",
        "## Intentionally excluded in v1",
        "## Validate the pack",
    ]:
        require(required_heading in readme, f"README missing heading: {required_heading}")

    for required_exclusion in [
        "enterprise-rag-architect",
        "retrieval-evaluator",
        "agency-lsp-index-engineer",
        "Paperclip and MimicMe",
    ]:
        require(required_exclusion in readme, f"README missing exclusion note: {required_exclusion}")

    bundle_map = read_text(ROOT / "docs" / "v1-bundle.md")
    for entry in all_skills + all_agents:
        require(entry in bundle_map, f"Bundle map missing manifest entry: {entry}")

    contract_text = read_text(ROOT / ".codex" / "contracts" / "founder-v1-pack.md")
    require(
        "python3 scripts/validate_pack.py" in contract_text,
        "Contract missing validator command",
    )

    for unexpected_dir in ["src", "dist", "fixtures", "tests", "tools"]:
        require(
            not (ROOT / unexpected_dir).exists(),
            f"Unexpected internal directory present: {unexpected_dir}",
        )

    print("[ok] agents-pack v1 bundle is structurally valid")
    print(f"[ok] skills: {len(all_skills)}")
    print(f"[ok] agents: {len(all_agents)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
