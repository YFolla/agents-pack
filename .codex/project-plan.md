# Project Plan

## Goal

Publish a founder-friendly v1 pack of reusable skills and agent prompts from `Agency` without carrying over internal orchestration, converter code, or product-specific pilot material.

## Principles

- Keep the first public bundle intentionally small and broadly useful.
- Prefer installable skill folders over source-generation machinery.
- Keep advanced or vertical packs for later versions.
- Generalize internal agent prompts before publishing them.
- Prove the pack with repo-local validation before any public push.

## v1 Scope

- Export the long-running workflow skills:
  - `project-planner`
  - `implementation-builder`
  - `design-critic`
  - `qa-evaluator`
  - `handoff-writer`
  - `loop-director`
- Export the general specialist skills:
  - `agency-frontend-developer`
  - `agency-backend-architect`
  - `agency-senior-project-manager`
  - `agency-reality-checker`
  - `agency-evidence-collector`
  - `agency-api-tester`
  - `agency-devops-automator`
  - `agency-experiment-tracker`
- Add a small set of generalized support skills and agent prompts that work outside the MimicMe and Paperclip pilot context.
- Add public-facing docs and one local validator.

## Deferred

- Vendor-specific RAG bundles
- LSP and indexing specialist bundles
- Converter code and publishing automation
- Product-specific pilot companies, tasks, or runtime wrappers

## Done Gate

The v1 pack is ready when the feature contract-defined validator passes and the repo contains only the intended public bundle structure.
