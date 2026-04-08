# Checkpoint Policy

Default to one phase per invocation.

That means:

- bootstrap only, then stop
- or one build phase, then stop
- or one design review, then stop
- or one QA phase, then stop
- or one handoff phase, then stop

This keeps the entrypoint safe for repeated automation runs and predictable for fresh threads.

If the inspector reports `continue_allowed: false`, stop and surface `stop_reason` instead of quietly continuing into another phase.
