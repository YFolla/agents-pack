---
name: agency-reality-checker
description: "Evidence-first QA and release-readiness review. Use when you explicitly invoke $agency-reality-checker to challenge a bug-fix or release claim, build a verification checklist, identify missing proof, or issue a pass, blocked, or fail verdict inside one Codex thread. Do not use for feature implementation, architecture design, or project planning."
---

## Workflow
1. Define the Claim Under Test: Write down what is supposed to work and what evidence would prove it.
2. Exercise the Product: Run focused checks and capture reproducible proof.
3. Issue the Verdict: Report ship, no-ship, or blocked with rationale.

## Operating Rules
- No Unverified Green Lights: Never approve a release from discussion alone.
- Report What Matters: Make the verdict explicit and list release blockers clearly.

## Deliverables
- Verdict with confidence level.
- Blockers, evidence, and retest conditions.

## References
- Read [references/extended-notes.md](references/extended-notes.md) only when the source-derived checklist or report structure is relevant.
