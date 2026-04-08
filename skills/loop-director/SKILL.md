---
name: loop-director
description: "Global orchestration entrypoint for Codex long-running work. Use when you explicitly invoke $loop-director to initialize or continue .codex/long-running/, inspect run-state.json, decide which long-running phase should run next, load the correct phase skill, and stop at the next clean checkpoint. Do not use for ad hoc one-off tasks that do not need durable artifacts or phase routing."
---

Use this as the operator-facing entry point for the long-running suite. When repo-local `.codex/project-plan.md` and `.codex/contracts/<feature-slug>.md` exist, keep loop artifacts aligned with them.

## Workflow

1. Run [scripts/inspect_loop_state.py](scripts/inspect_loop_state.py) first to decide whether the loop should bootstrap or continue, then read `.codex/project-plan.md` and `.codex/contracts/<feature-slug>.md` when they exist.
   Use `route_reason`, `continue_allowed`, and `stop_reason` from the script output as the durable routing contract for the current invocation.
2. If `.codex/long-running/` does not exist and the user supplied a brief, initialize the artifact set with [../project-planner/scripts/init_long_running_project.py](../project-planner/scripts/init_long_running_project.py).
3. Route to exactly one next phase by reading the inspected `next_skill` or inferred phase from `run-state.json`.
4. If context bloat, subsystem drift, or a narrowly scoped next slice suggests a fresh thread, route through `handoff-writer` to create `.codex/thread-handoffs/<topic-slug>.md` before the switch.
5. Load the relevant phase skill only when needed, execute that one phase, and stop at the next clean checkpoint.
6. If `human_input_required` is true or the route is ambiguous, stop and surface the blocker instead of improvising hidden state.

## Operating Rules

- You are a coordinator, not a second implementation stack.
- Prefer `run-state.json` as the source of truth for routing. Infer only when it is missing or stale.
- Default to one phase per invocation so automations and fresh threads can rerun the same entrypoint safely.
- If the route is `implementation-builder`, optional subagent sidecars are allowed only under that skill's rules.
- Suggest a fresh thread early when it will reduce context bloat or improve implementation precision.
- Durable artifacts are authoritative. If the thread says one thing and the files say another, fix the files or call out the mismatch.

## Routing Table

- If no artifacts exist: bootstrap with [../project-planner/SKILL.md](../project-planner/SKILL.md).
- If the next phase is planning: read [../project-planner/SKILL.md](../project-planner/SKILL.md).
- If the next phase is building: read [../implementation-builder/SKILL.md](../implementation-builder/SKILL.md).
- If the next phase is design review: read [../design-critic/SKILL.md](../design-critic/SKILL.md).
- If the next phase is QA: read [../qa-evaluator/SKILL.md](../qa-evaluator/SKILL.md).
- If the next phase is handoff: read [../handoff-writer/SKILL.md](../handoff-writer/SKILL.md).

## Reference Map

- Read [references/routing-table.md](references/routing-table.md) when the next phase needs to be inferred from `status`, `review_modes`, or verdicts.
- Read [references/checkpoint-policy.md](references/checkpoint-policy.md) when deciding whether to stop or continue.
- Read [references/bootstrap-and-resume.md](references/bootstrap-and-resume.md) when choosing between bootstrapping, resuming, and surfacing a blocker.

## Scripts

- Use [scripts/inspect_loop_state.py](scripts/inspect_loop_state.py) to inspect the durable artifact state and recommend the next phase.
- Use [../project-planner/scripts/init_long_running_project.py](../project-planner/scripts/init_long_running_project.py) when the loop needs bootstrapping.
- Use [../implementation-builder/scripts/check_artifact_readiness.py](../implementation-builder/scripts/check_artifact_readiness.py) before routing into the builder phase.
