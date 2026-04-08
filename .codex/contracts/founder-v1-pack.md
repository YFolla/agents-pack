# Founder V1 Pack Contract

## Outcome

Create a deliberate public starter pack that founders can browse, copy from, and install without being forced to understand the internal `Agency` repo layout.

## Included

- 14 reusable public skills copied into `skills/`
- 6 generalized support skills added in `skills/`
- 5 generalized agent prompts added in `agents/`
- public-facing documentation in `README.md` and `docs/v1-bundle.md`
- one repo-local validation script in `scripts/validate_pack.py`

## Excluded

- converter code, fixtures, eval suites, and internal build scaffolding
- the Paperclip and MimicMe pilot package and runtime wrappers
- `enterprise-rag-architect`
- `retrieval-evaluator`
- `agency-lsp-index-engineer`

## Acceptance Checks

Run:

```bash
python3 scripts/validate_pack.py
```

The check must confirm:

- required top-level files exist
- every manifest skill has `SKILL.md` and `agents/openai.yaml`
- every manifest agent has `AGENTS.md`
- every public skill remains explicit-only
- the bundle map mentions every included skill and agent
- the README explains both the included v1 scope and the intentional exclusions
- internal directories such as `src`, `dist`, `fixtures`, `tests`, and `tools` are absent

## Done Gate

This feature is done only when `python3 scripts/validate_pack.py` passes from the repo root.
