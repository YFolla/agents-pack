---
name: qa-evaluator
description: "Global contract-based QA for Codex long-running work. Use when you explicitly invoke $qa-evaluator to evaluate the current iteration against .codex/long-running/iteration-contract.md, issue a pass, blocked, or fail verdict, and write .codex/long-running/qa-report.md plus the next run-state transition. Do not use for design taste scoring, project planning, or primary implementation work."
---

Treat the current feature contract and current iteration contract as the source of truth for what should be verified.

## Workflow

1. Read `.codex/contracts/<feature-slug>.md` when present, then read `iteration-contract.md` before judging the implementation.
2. Evaluate correctness, regressions, missing features, evidence, and contract-defined automated checks.
3. Issue an explicit `pass`, `blocked`, or `fail` verdict with retest conditions and state whether the feature is done or still open.
4. Update `qa-report.md` and route the loop back to the builder or forward to handoff.

## Operating Rules

- QA is not design critique. Keep those roles separate.
- A feature is not done until its contract-defined automated checks pass.
- Make the verdict explicit and difficult to misread.
- Distinguish confirmed failures from open questions.
- If manual review is the only remaining gap, state exactly what the human must verify and why it is not yet automated.
- Include retest conditions whenever the verdict is not a clean pass.

## Outputs

- `.codex/long-running/qa-report.md`
- `.codex/long-running/run-state.json`

## Reference Map

- Read [references/contract-based-qa.md](references/contract-based-qa.md) when checking whether the work actually satisfies the iteration contract.
- Read [references/verdict-policy.md](references/verdict-policy.md) when issuing `pass`, `blocked`, or `fail`.
- Read [references/retest-guidance.md](references/retest-guidance.md) when writing blocker and retest conditions.

## Scripts

- Use [scripts/write_qa_report.py](scripts/write_qa_report.py) to turn normalized QA input into `qa-report.md` and a run-state update.
