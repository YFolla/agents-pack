#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
from pathlib import Path

REQUIRED_ARTIFACTS = (
    "project-spec.md",
    "iteration-contract.md",
    "design-review.md",
    "qa-report.md",
    "handoff.md",
    "run-state.json",
)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect .codex/long-running and recommend the next phase.")
    parser.add_argument("--project-root", default=".", help="Repo root that may contain .codex/long-running")
    args = parser.parse_args(argv)

    project_root = Path(args.project_root).resolve()
    artifact_root = project_root / ".codex" / "long-running"
    run_state_path = artifact_root / "run-state.json"

    if not run_state_path.exists():
        payload = {
            "artifact_root": str(artifact_root),
            "artifacts_exist": False,
            "bootstrap_required": True,
            "missing_artifacts": list(REQUIRED_ARTIFACTS),
            "route_reason": "bootstrap_required",
            "suggested_phase": "project-planner",
            "continue_allowed": True,
            "stop_reason": "",
            "human_input_required": False,
        }
        print(json.dumps(payload, indent=2, sort_keys=True))
        return 0

    run_state = json.loads(run_state_path.read_text())
    missing_artifacts = [name for name in REQUIRED_ARTIFACTS if not (artifact_root / name).exists()]
    suggested_phase = determine_phase(run_state)
    human_input_required = bool(run_state.get("human_input_required", False))
    if human_input_required:
        route_reason = "human_input_required"
        continue_allowed = False
        stop_reason = str(run_state.get("human_input_reason") or "Run state requests human input before continuing.")
    elif missing_artifacts:
        route_reason = "artifact_mismatch"
        continue_allowed = False
        stop_reason = "Missing required artifacts: " + ", ".join(missing_artifacts)
    elif str(run_state.get("next_skill", "")).strip():
        route_reason = "explicit_next_skill"
        continue_allowed = True
        stop_reason = ""
    else:
        route_reason = "status_inference"
        continue_allowed = True
        stop_reason = ""
    payload = {
        "artifact_root": str(artifact_root),
        "artifacts_exist": True,
        "bootstrap_required": False,
        "missing_artifacts": missing_artifacts,
        "status": run_state.get("status"),
        "iteration": run_state.get("iteration"),
        "current_goal": run_state.get("current_goal"),
        "review_modes": run_state.get("review_modes", []),
        "next_skill": run_state.get("next_skill"),
        "route_reason": route_reason,
        "suggested_phase": suggested_phase,
        "continue_allowed": continue_allowed,
        "stop_reason": stop_reason,
        "human_input_required": human_input_required,
    }
    print(json.dumps(payload, indent=2, sort_keys=True))
    return 0


def determine_phase(run_state: dict) -> str:
    next_skill = str(run_state.get("next_skill", "")).strip()
    if next_skill:
        return next_skill

    status = str(run_state.get("status", "")).strip()
    review_modes = list(run_state.get("review_modes", []))
    last_design = str(run_state.get("last_design_verdict", "none"))
    last_qa = str(run_state.get("last_qa_verdict", "none"))

    if status == "planning":
        return "project-planner"
    if status in {"building", "blocked"}:
        return "implementation-builder"
    if status == "design_review" and last_design == "none":
        return "design-critic"
    if status == "qa" and last_qa == "none":
        return "qa-evaluator"
    if "design" in review_modes and last_design == "none":
        return "design-critic"
    if "qa" in review_modes and last_qa == "none":
        return "qa-evaluator"
    return "handoff-writer"


if __name__ == "__main__":
    raise SystemExit(main())
