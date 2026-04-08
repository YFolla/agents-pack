# Artifact Contract

Use repo-local `.codex/` as the durable project home.

Project-level files:

- `.codex/project-plan.md`
- `.codex/contracts/<feature-slug>.md`

Loop-level files:

- `.codex/long-running/project-spec.md`
- `.codex/long-running/iteration-contract.md`
- `.codex/long-running/design-review.md`
- `.codex/long-running/qa-report.md`
- `.codex/long-running/handoff.md`
- `.codex/long-running/run-state.json`

The planner owns the repo-level plan and current feature contract, then seeds the first three load-bearing loop artifacts:

- `.codex/project-plan.md`
- `.codex/contracts/<feature-slug>.md`
- `.codex/long-running/project-spec.md`
- `.codex/long-running/iteration-contract.md`
- `.codex/long-running/run-state.json`

The review and handoff files can be seeded as placeholders so later skills do not guess paths or names.
