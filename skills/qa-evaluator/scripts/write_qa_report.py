#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Write qa-report.md from normalized input.")
    parser.add_argument("input_path", help="JSON input describing the QA verdict")
    parser.add_argument("--project-root", default=".", help="Repo root that contains .codex/long-running")
    args = parser.parse_args(argv)

    artifact_root = Path(args.project_root).resolve() / ".codex" / "long-running"
    report = json.loads(Path(args.input_path).read_text())
    run_state_path = artifact_root / "run-state.json"
    run_state = json.loads(run_state_path.read_text())

    verdict = str(report["verdict"])
    next_skill = "implementation-builder" if verdict in {"blocked", "fail"} else "handoff-writer"
    status = "blocked" if verdict in {"blocked", "fail"} else "qa"

    (artifact_root / "qa-report.md").write_text(render_report(report))

    run_state["status"] = status
    run_state["active_skill"] = "qa-evaluator"
    run_state["next_skill"] = next_skill
    run_state["last_qa_verdict"] = verdict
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


def render_report(report: dict) -> str:
    lines = [
        "# QA Report",
        "",
        "## Verdict",
        "",
        f"`{report['verdict']}`",
        "",
        "## Summary",
        "",
        str(report.get("summary", "")).strip(),
        "",
        "## Evidence",
    ]
    for item in report.get("evidence", []):
        lines.append(f"- {item}")
    lines.extend(["", "## Defects"])
    for defect in report.get("defects", []):
        severity = defect.get("severity", "unknown")
        title = defect.get("title", "")
        impact = defect.get("impact", "")
        lines.append(f"- `{severity}` {title}: {impact}".rstrip(": "))
    lines.extend(["", "## Retest Conditions"])
    for item in report.get("retest_conditions", []):
        lines.append(f"- {item}")
    return "\n".join(lines).strip() + "\n"


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


if __name__ == "__main__":
    raise SystemExit(main())
