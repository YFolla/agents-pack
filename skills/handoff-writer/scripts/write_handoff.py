#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write handoff.md from normalized input.")
    parser.add_argument("input_path", help="JSON input describing the handoff")
    parser.add_argument("--project-root", default=".", help="Repo root that contains .codex/long-running")
    args = parser.parse_args(argv)

    artifact_root = Path(args.project_root).resolve() / ".codex" / "long-running"
    handoff = json.loads(Path(args.input_path).read_text())
    run_state_path = artifact_root / "run-state.json"
    run_state = json.loads(run_state_path.read_text())

    (artifact_root / "handoff.md").write_text(render_handoff(handoff))

    run_state["status"] = handoff.get("status", "done")
    run_state["active_skill"] = "handoff-writer"
    run_state["next_skill"] = handoff.get("next_skill", "project-planner")
    run_state["updated_at"] = now_iso()
    run_state_path.write_text(json.dumps(run_state, indent=2, sort_keys=True) + "\n")

    print(
        json.dumps(
            {
                "status": run_state["status"],
                "next_skill": run_state["next_skill"],
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0


def render_handoff(handoff: dict) -> str:
    lines = [
        "# Handoff",
        "",
        "## Summary",
        "",
        str(handoff.get("summary", "")).strip(),
        "",
        "## Next Action",
        "",
        str(handoff.get("next_action", "")).strip(),
        "",
        "## Next Skill",
        "",
        f"`{handoff.get('next_skill', 'project-planner')}`",
        "",
        "## Files To Inspect First",
    ]
    for path in handoff.get("files_to_inspect", []):
        lines.append(f"- `{path}`")
    lines.extend(["", "## Unresolved Questions"])
    for item in handoff.get("unresolved_questions", []):
        lines.append(f"- {item}")
    lines.extend(["", "## Notes"])
    for item in handoff.get("notes", []):
        lines.append(f"- {item}")
    return "\n".join(lines).strip() + "\n"


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


if __name__ == "__main__":
    raise SystemExit(main())
