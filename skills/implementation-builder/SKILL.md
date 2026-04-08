---
name: implementation-builder
description: "Global long-running execution for Codex. Use when you explicitly invoke $implementation-builder to execute one bounded iteration from .codex/long-running/iteration-contract.md, make coherent progress against the contract, optionally escalate to specialist subagents for bounded sidecar work, and hand off into design review, QA, or handoff writing. Do not use to rewrite the project spec or to serve as the final evaluator of your own work."
---

Treat `.codex/contracts/<feature-slug>.md` as the feature-level source of truth when present, and `.codex/long-running/` as the current iteration state for long-running work.

## Workflow

1. Read `.codex/project-plan.md` and the relevant `.codex/contracts/<feature-slug>.md` when present, then read `project-spec.md`, `iteration-contract.md`, and `run-state.json` before changing code.
2. Execute one bounded slice from the current iteration contract without silently absorbing unrelated backlog.
3. Run or improve the contract-defined automated checks that correspond to the slice before calling it ready.
4. Stop at a coherent checkpoint and route to `design-critic`, `qa-evaluator`, or `handoff-writer` based on the review modes and the current state.

## Operating Rules

- The current contract is authoritative. Do not rewrite scope mid-iteration unless the user or planner changes it.
- The feature is not done until its contract-defined automated checks pass.
- If only manual review remains, the contract should say exactly why it cannot yet be automated.
- Subagents are optional sidecars only after the contract is fixed.
- Only propose sidecar specialists when the current session policy allows them and the user agrees.
- Sidecar specialists must not replace the shared artifact flow.
- Do not treat your own self-evaluation as the final verdict for design or QA.

## Outputs

- code changes for the bounded slice
- `.codex/long-running/run-state.json`
- optional brief build notes appended to `.codex/long-running/handoff.md`

## Reference Map

- Read [references/contract-execution.md](references/contract-execution.md) when deciding how much work belongs in one iteration.
- Read [references/review-routing.md](references/review-routing.md) when deciding whether the next skill is design review, QA, or handoff.
- Read [references/subagent-escalation.md](references/subagent-escalation.md) when a large task would benefit from bounded specialist help.

## Scripts

- Use [scripts/check_artifact_readiness.py](scripts/check_artifact_readiness.py) to verify the required artifacts exist and optionally mark the run state as `building`.
