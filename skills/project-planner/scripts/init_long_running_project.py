#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Initialize .codex/long-running artifacts.")
    parser.add_argument("brief_path", help="Path to a short text brief")
    parser.add_argument("--project-root", default=".", help="Repo root that will contain .codex/long-running")
    parser.add_argument("--title", help="Optional project title override")
    parser.add_argument(
        "--review-mode",
        action="append",
        choices=("design", "qa"),
        default=[],
        help="Review modes for the first iteration. Repeat to set both.",
    )
    args = parser.parse_args(argv)

    project_root = Path(args.project_root).resolve()
    artifact_root = project_root / ".codex" / "long-running"
    artifact_root.mkdir(parents=True, exist_ok=True)

    brief = Path(args.brief_path).read_text().strip()
    title = (args.title or first_non_empty_line(brief) or "Untitled Project").strip().rstrip(".")
    review_modes = args.review_mode or ["qa"]
    current_goal = first_sentence(brief)
    iteration = 1

    write_template(
        template_path("project-spec.md.template"),
        artifact_root / "project-spec.md",
        {"PROJECT_TITLE": title, "BRIEF": brief},
    )
    write_template(
        template_path("iteration-contract.md.template"),
        artifact_root / "iteration-contract.md",
        {
            "ITERATION": str(iteration),
            "CURRENT_GOAL": current_goal,
            "REVIEW_MODES": "\n".join(f"- `{mode}`" for mode in review_modes),
        },
    )
    copy_template("design-review.md.template", artifact_root / "design-review.md")
    copy_template("qa-report.md.template", artifact_root / "qa-report.md")
    copy_template("handoff.md.template", artifact_root / "handoff.md")

    run_state = {
        "version": 1,
        "status": "planning",
        "iteration": iteration,
        "active_skill": "project-planner",
        "next_skill": "implementation-builder",
        "current_goal": current_goal,
        "review_modes": review_modes,
        "last_design_verdict": "none",
        "last_qa_verdict": "none",
        "human_input_required": False,
        "artifacts": {
            "project_spec": ".codex/long-running/project-spec.md",
            "iteration_contract": ".codex/long-running/iteration-contract.md",
            "design_review": ".codex/long-running/design-review.md",
            "qa_report": ".codex/long-running/qa-report.md",
            "handoff": ".codex/long-running/handoff.md",
            "run_state": ".codex/long-running/run-state.json",
        },
        "updated_at": now_iso(),
    }
    (artifact_root / "run-state.json").write_text(json.dumps(run_state, indent=2, sort_keys=True) + "\n")

    summary = {
        "artifact_root": str(artifact_root),
        "title": title,
        "review_modes": review_modes,
        "next_skill": "implementation-builder",
    }
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


def template_path(name: str) -> Path:
    return Path(__file__).resolve().parents[1] / "assets" / "templates" / name


def copy_template(name: str, destination: Path) -> None:
    destination.write_text(template_path(name).read_text())


def write_template(source: Path, destination: Path, values: dict[str, str]) -> None:
    content = source.read_text()
    for key, value in values.items():
        content = content.replace(f"{{{{{key}}}}}", value)
    destination.write_text(content)


def first_non_empty_line(text: str) -> str:
    for line in text.splitlines():
        stripped = line.strip()
        if stripped:
            return stripped
    return ""


def first_sentence(text: str) -> str:
    normalized = " ".join(text.split())
    if "." in normalized:
        return normalized.split(".", 1)[0].strip() + "."
    return normalized


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


if __name__ == "__main__":
    raise SystemExit(main())
