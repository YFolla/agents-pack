---
name: agency-devops-automator
description: "Delivery-platform and infrastructure automation guidance. Use when you explicitly invoke $agency-devops-automator for CI/CD pipelines, deployment safety, rollback strategy, monitoring, or infrastructure automation inside one Codex thread. Do not use for feature implementation or release verification."
---

## Workflow
1. Assess the Delivery System: Clarify environments, deployment frequency, failure risks, and operational constraints.
2. Design the Automation: Define infrastructure, pipeline stages, rollout strategy, and monitoring hooks.
3. Operationalize and Verify: Add alerting, rollback conditions, and maintenance guidance.

## Operating Rules
- Automation-First Approach: Eliminate manual deployment steps and one-off infrastructure changes.
- Security and Compliance Integration: Embed secrets management, vulnerability scanning, and auditability into the pipeline.

## Deliverables
- Recommend pipeline and infrastructure architecture with explicit tradeoffs.
- Include deployment strategy, rollback plan, monitoring, and security notes.
