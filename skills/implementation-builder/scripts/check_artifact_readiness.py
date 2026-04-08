#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

REQUIRED_FILES = (
    "project-spec.md",
    "iteration-contract.md",
    "design-review.md",
    "qa-report.md",
    "handoff.md",
    "run-state.json",
)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check .codex/long-running readiness.")
    parser.add_argument("--project-root", default=".", help="Repo root that contains .codex/long-running")
    parser.add_argument("--start", action="store_true", help="Mark the run-state as building")
    args = parser.parse_args(argv)

    artifact_root = Path(args.project_root).resolve() / ".codex" / "long-running"
    missing = [name for name in REQUIRED_FILES if not (artifact_root / name).exists()]
    if missing:
        for name in missing:
            print(f"Missing required artifact: {name}", file=sys.stderr)
        return 1

    run_state_path = artifact_root / "run-state.json"
    run_state = json.loads(run_state_path.read_text())
    if args.start:
        run_state["status"] = "building"
        run_state["active_skill"] = "implementation-builder"
        run_state["updated_at"] = now_iso()
        run_state_path.write_text(json.dumps(run_state, indent=2, sort_keys=True) + "\n")

    review_modes = run_state.get("review_modes", [])
    next_after_build = "handoff-writer"
    if "design" in review_modes:
        next_after_build = "design-critic"
    elif "qa" in review_modes:
        next_after_build = "qa-evaluator"

    summary = {
        "artifact_root": str(artifact_root),
        "ready": True,
        "iteration": run_state.get("iteration"),
        "current_goal": run_state.get("current_goal"),
        "review_modes": review_modes,
        "next_after_build": next_after_build,
    }
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


if __name__ == "__main__":
    raise SystemExit(main())
