---
name: handoff-writer
description: "Global long-running handoff writing for Codex. Use when you explicitly invoke $handoff-writer to create a fresh-thread resume packet in .codex/long-running/handoff.md, update run-state.json with the next action and next skill, and preserve enough state for a later Codex session or automation run to resume work. Do not use for project replanning, implementation, or evaluation."
---

Write handoffs for a fresh reader who only has the repo, `.codex/project-plan.md`, the relevant `.codex/contracts/<feature-slug>.md`, and `.codex/long-running/`.

## Workflow

1. Summarize the current state without relying on hidden thread context.
2. State the exact next action and the next skill that should pick up the work.
3. List the exact files to inspect first and any unresolved questions.
4. When the work should continue in a new thread, create `.codex/thread-handoffs/<topic-slug>.md` and point back to the project plan and relevant feature contract.
5. Update `handoff.md` and `run-state.json` so a fresh thread can resume cleanly.

## Operating Rules

- Optimize for resumption, not storytelling.
- Be concise, specific, and operational.
- If the next step depends on a blocker, state it directly.
- Keep file paths explicit so the next thread does not have to search.
- Prefer one focused thread handoff over a sprawling resume packet when the next slice is narrowly scoped.

## Outputs

- `.codex/long-running/handoff.md`
- optional `.codex/thread-handoffs/<topic-slug>.md`
- `.codex/long-running/run-state.json`

## Reference Map

- Read [references/handoff-rules.md](references/handoff-rules.md) when deciding what information belongs in a resumable handoff.
- Read [references/resume-checklist.md](references/resume-checklist.md) when listing next actions, files, and blockers.

## Scripts

- Use [scripts/write_handoff.py](scripts/write_handoff.py) to turn normalized handoff input into `handoff.md` and a run-state update.
