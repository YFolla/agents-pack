---
name: docs-alignment-checklist
description: "Keep docs aligned with validated behavior. Use when you explicitly invoke $docs-alignment-checklist to update operator-facing or user-facing docs after behavior is known and verified. Do not use for speculative documentation."
---

Use this when the implementation and validation state are stable enough that documentation can safely catch up.

## Workflow

1. Confirm the described behavior is already validated.
2. Explain the real operator or user path in the simplest sequence first.
3. Tie important claims back to evidence.
4. Call out any remaining caveats directly.

## Operating Rules

- Do not document unverified behavior as done.
- Prefer simple rerun instructions over broad narrative.
- If concurrent changes make the docs ambiguous, leave a concrete blocker note.

## Deliverables

- What changed
- Operator flow
- Evidence source
- Remaining caveats
- Blockers, if any
