---
name: delivery-readiness-review
description: "Readiness check for a bounded delivery slice. Use when you explicitly invoke $delivery-readiness-review to confirm that a task is scoped, owned, and verification-ready before implementation starts. Do not use for implementation, design critique, or final QA verdicts."
---

Use this when a team is about to start one bounded slice of work and needs a quick readiness review.

## Workflow

1. Confirm the goal: make sure the task explains why the slice matters.
2. Confirm the scope: make sure one team can finish it without widening the brief.
3. Confirm the path: name the owner, inputs, workspaces, and verification path before coding begins.

## Operating Rules

- Keep the slice small enough to finish cleanly.
- Name the expected validation path up front.
- Stop and call out missing inputs instead of guessing through them.

## Deliverables

- A short readiness note with blockers, owner, and expected evidence.
- A recommendation to start or to tighten the slice first.
