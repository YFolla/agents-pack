---
name: qa-signoff-checklist
description: "Final evidence-backed signoff checklist. Use when you explicitly invoke $qa-signoff-checklist to certify a bounded slice after implementation and review evidence are available. Do not use for implementation or design scoring."
---

Use this when the work is close to done and the question is whether the slice is truly ready to sign off.

## Workflow

1. Confirm the intended scope.
2. Review the evidence and the checks that actually ran.
3. Separate confirmed issues from missing evidence.
4. End with an explicit `pass`, `blocked`, or `fail` verdict.

## Operating Rules

- Do not sign off from plausibility alone.
- Keep the next action bounded when the slice is not ready.
- Distinguish bugs from validation gaps and documentation gaps.

## Deliverables

- Scope
- Evidence reviewed
- Confirmed result
- Remaining gaps
- Verdict
- Required next move
