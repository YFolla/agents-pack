# Contract-Based QA

- Verify the iteration against the current contract and the current `.codex/contracts/<feature-slug>.md`, not a vague sense of completeness.
- Confirm in-scope behavior before chasing extra polish.
- Check whether the contract-defined automated commands were run and whether they passed.
- Call out regressions and missing acceptance checks explicitly.
- If evidence is missing, say so instead of inferring a pass.
- If only manual review remains, require the contract to explain why no viable automated check exists yet.
