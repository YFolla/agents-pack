---
name: project-planner
description: "Global long-running planning for Codex. Use when you explicitly invoke $project-planner to turn a short brief into .codex/long-running/project-spec.md, seed .codex/long-running/iteration-contract.md, choose design and/or QA review modes, and initialize run-state.json for an artifact-driven loop. Do not use for code execution, design scoring, or final QA verdicts."
---

Use repo-local `.codex/` as the durable project home. Use `.codex/long-running/` as the loop artifact home unless the user explicitly chooses another path.

## Workflow

1. Expand the brief into a practical project plan in `.codex/project-plan.md` with goals, constraints, success criteria, and a prioritized backlog.
2. Create or refresh `.codex/contracts/<feature-slug>.md` before substantial implementation work starts.
3. Seed `.codex/long-running/project-spec.md` and `.codex/long-running/iteration-contract.md` from the current repo-level plan and feature contract.
4. Choose `design`, `qa`, or both review modes for the current iteration, then initialize or refresh the loop artifacts so the next skill can build without depending on thread memory.

## Operating Rules

- Keep the spec high level enough that bad low-level guesses do not cascade into execution.
- Turn the first slice into a bounded iteration, not an entire roadmap hidden inside one contract.
- Make the feature contract concrete: define required behavior, expected artifacts, automated checks, and the done gate.
- Design review is for user-facing work. QA is for correctness, regression, and release risk.
- Manual review belongs in the feature contract only when no viable automated check exists yet.
- Durable files are the source of truth. If the thread and artifacts disagree, fix the artifacts.

## Outputs

- `.codex/project-plan.md`
- `.codex/contracts/<feature-slug>.md`
- `.codex/long-running/project-spec.md`
- `.codex/long-running/iteration-contract.md`
- `.codex/long-running/run-state.json`

## Reference Map

- Read [references/artifact-contract.md](references/artifact-contract.md) when deciding what the repo-level and loop-level artifacts must contain.
- Read [references/planning-rules.md](references/planning-rules.md) when choosing the right level of specificity and slicing.
- Read [references/review-mode-selection.md](references/review-mode-selection.md) when deciding whether the iteration should route through design review, QA, or both.

## Scripts

- Use [scripts/init_long_running_project.py](scripts/init_long_running_project.py) to initialize `.codex/long-running/` after the repo-level plan and feature contract are clear enough to seed the first iteration.
