# Bootstrap And Resume

- If `.codex/long-running/run-state.json` is missing and the user gave a brief, bootstrap.
- If `.codex/project-plan.md` or `.codex/contracts/<feature-slug>.md` exists, use them as upstream context instead of re-planning from scratch.
- If the state exists, resume from it instead of re-planning from scratch.
- If the state exists but required artifacts are missing, surface the mismatch and repair the artifact set before continuing.
- If the inspector reports `continue_allowed: false`, treat `stop_reason` as authoritative and do not silently pick the next phase anyway.
- If the next slice should move to a fresh thread, write `.codex/thread-handoffs/<topic-slug>.md` before suggesting the switch.
- If `human_input_required` is true, stop and ask instead of guessing.
