#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write design-review.md from normalized input.")
    parser.add_argument("input_path", help="JSON input describing the design review")
    parser.add_argument("--project-root", default=".", help="Repo root that contains .codex/long-running")
    args = parser.parse_args(argv)

    artifact_root = Path(args.project_root).resolve() / ".codex" / "long-running"
    review = json.loads(Path(args.input_path).read_text())
    run_state_path = artifact_root / "run-state.json"
    run_state = json.loads(run_state_path.read_text())

    verdict = str(review["verdict"])
    next_skill = "implementation-builder"
    status = "blocked" if verdict in {"blocked", "fail"} else "design_review"
    if verdict == "pass":
        if "qa" in run_state.get("review_modes", []):
            next_skill = "qa-evaluator"
        else:
            next_skill = "handoff-writer"

    markdown = render_review(review)
    (artifact_root / "design-review.md").write_text(markdown)

    run_state["status"] = status
    run_state["active_skill"] = "design-critic"
    run_state["next_skill"] = next_skill
    run_state["last_design_verdict"] = verdict
    run_state["updated_at"] = now_iso()
    run_state_path.write_text(json.dumps(run_state, indent=2, sort_keys=True) + "\n")

    print(
        json.dumps(
            {"verdict": verdict, "next_skill": next_skill, "status": status},
            indent=2,
            sort_keys=True,
        )
    )
    return 0


def render_review(review: dict) -> str:
    lines = [
        "# Design Review",
        "",
        f"## Verdict",
        "",
        f"`{review['verdict']}`",
        "",
        "## Summary",
        "",
        str(review.get("summary", "")).strip(),
        "",
        "## Changed Surfaces",
    ]
    for item in review.get("changed_surfaces", []):
        lines.append(f"- {item}")
    lines.extend(["", "## Rubric Scores"])
    scores = review.get("scores", {})
    for key in ("design_quality", "originality", "craft", "functionality"):
        if key in scores:
            lines.append(f"- `{key}`: {scores[key]}")
    lines.extend(["", "## Findings"])
    for item in review.get("findings", []):
        lines.append(f"- {item}")
    lines.extend(["", "## Retest Conditions"])
    for item in review.get("retest_conditions", []):
        lines.append(f"- {item}")
    return "\n".join(lines).strip() + "\n"


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


if __name__ == "__main__":
    raise SystemExit(main())
