# agents-pack

`agents-pack` is a deliberate v1 bundle of reusable skills and agent prompts for startup teams using Codex-style workflows.

This repo is intentionally small. It packages the reusable planning, implementation, review, and handoff flow from `Agency` without pulling in the converter toolchain, internal pilots, or niche vertical bundles.

## Included in v1

### Core workflow skills

- `project-planner`
- `implementation-builder`
- `design-critic`
- `qa-evaluator`
- `handoff-writer`
- `loop-director`

### Specialist skills

- `agency-frontend-developer`
- `agency-backend-architect`
- `agency-senior-project-manager`
- `agency-reality-checker`
- `agency-evidence-collector`
- `agency-api-tester`
- `agency-devops-automator`
- `agency-experiment-tracker`

### Agent support skills

- `delivery-readiness-review`
- `delivery-routing-checklist`
- `implementation-issue-format`
- `qa-signoff-checklist`
- `failure-investigation-checklist`
- `docs-alignment-checklist`

### Generalized agent prompts

- `delivery-lead`
- `product-manager`
- `release-reviewer`
- `failure-investigator`
- `technical-writer`

## Intentionally excluded in v1

- The converter and publishing project from `Agency`
- The Paperclip and MimicMe pilot package
- `enterprise-rag-architect`
- `retrieval-evaluator`
- `agency-lsp-index-engineer`

Those are strong assets, but they are either too internal, too toolchain-heavy, or too specialized for the first public pack.

## Repo layout

- `skills/` contains installable skill directories
- `agents/` contains generalized role prompts that compose the included skills
- `docs/v1-bundle.md` explains the bundle choices
- `pack-manifest.json` is the machine-readable bundle manifest
- `.codex/` contains the durable plan and contract used to shape this pack

## Using the pack

Each folder under `skills/` is a self-contained skill bundle with `SKILL.md` and `agents/openai.yaml`.

The included skills are explicit-only by default. Invoke them intentionally with `$skill-name` or by selecting them in a compatible skills UI.

The `agents/` directory is a prompt library. Treat those files as adaptable role definitions for your own company, repo, or operating cadence rather than as turnkey automation.

## Validate the pack

Run:

```bash
python3 scripts/validate_pack.py
```

That check verifies the manifest, required docs, skill directories, agent prompts, and the lean v1 repo boundaries.
