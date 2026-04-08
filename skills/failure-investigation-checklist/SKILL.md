---
name: failure-investigation-checklist
description: "Triage a failed run or blocked task into a root cause and next move. Use when you explicitly invoke $failure-investigation-checklist to isolate the first real failure, estimate confidence, recommend the smallest fix, and name the next owner. Do not use for broad redesign work."
---

Use this when a task failed, blocked, or produced contradictory evidence.

## Workflow

1. Identify the exact failing surface.
2. Separate root cause from symptom.
3. Estimate confidence in the diagnosis.
4. Recommend the smallest credible fix.
5. Name the right next owner.

## Operating Rules

- Find the first real error, not the loudest symptom.
- Prefer a bounded workflow or config correction before a wide code change.
- Do not call the issue fixed without evidence.

## Deliverables

- Failure
- Root cause
- Confidence
- Smallest fix
- Recommended owner
