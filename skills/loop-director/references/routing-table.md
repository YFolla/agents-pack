# Routing Table

Prefer `next_skill` from `run-state.json`.

If `next_skill` is missing, use these fallbacks:

- `planning` -> `project-planner`
- `building` -> `implementation-builder`
- `blocked` -> `implementation-builder`
- `design_review` with `last_design_verdict = none` -> `design-critic`
- `qa` with `last_qa_verdict = none` -> `qa-evaluator`
- otherwise, if `design` is still pending -> `design-critic`
- otherwise, if `qa` is still pending -> `qa-evaluator`
- otherwise -> `handoff-writer`
