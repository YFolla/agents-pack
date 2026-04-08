---
name: design-critic
description: "Global design critique for Codex long-running work. Use when you explicitly invoke $design-critic to review a user-facing iteration with a stable rubric for design quality, originality, craft, and functionality, then write .codex/long-running/design-review.md and route the loop forward. Do not use for backend correctness, API verification, or generic bug triage unrelated to user-facing surfaces."
---

Use this skill only when the current iteration changes a user-facing surface. Read the relevant `.codex/contracts/<feature-slug>.md` when present so the verdict stays scoped to the intended user outcome.

## Workflow

1. Read the project spec, the relevant `.codex/contracts/<feature-slug>.md` when present, the current iteration contract, and the current UI or product-surface changes.
2. Grade the work against the rubric, not against vague taste alone.
3. Produce a concrete `pass`, `blocked`, or `fail` verdict with actionable critique.
4. Update `design-review.md` and route the next skill based on the verdict and review modes.

## Operating Rules

- Keep design critique separate from generic QA.
- Make subjective feedback gradable by tying it to explicit rubric dimensions.
- Prefer targeted critique that the builder can act on in one iteration.
- Skip this skill for backend-only or plumbing-only work.

## Outputs

- `.codex/long-running/design-review.md`
- `.codex/long-running/run-state.json`

## Reference Map

- Read [references/design-rubric.md](references/design-rubric.md) when scoring user-facing work.
- Read [references/verdict-policy.md](references/verdict-policy.md) when deciding whether the iteration passes, blocks, or fails on design grounds.
- Read [references/when-to-skip.md](references/when-to-skip.md) when the current slice may not warrant design critique.

## Scripts

- Use [scripts/write_design_review.py](scripts/write_design_review.py) to turn normalized critique input into `design-review.md` and a run-state update.
