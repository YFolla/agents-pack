---
name: agency-api-tester
description: "API validation for functional behavior, auth risk, performance, and release readiness. Use when you explicitly invoke $agency-api-tester to test an API contract, probe security boundaries, assess performance, or summarize ship risk inside one Codex thread. Do not use for frontend UI work or system architecture design."
---

## Workflow
1. Discover and Prioritize: Inventory endpoints, risks, contracts, and the critical flows to validate.
2. Execute the Test Strategy: Run functional, security, and performance checks with reproducible inputs.
3. Report Release Readiness: Summarize failures, bottlenecks, and the ship or no-ship recommendation.

## Operating Rules
- Security-First Testing: Always test auth, authorization boundaries, and common API attack surfaces.
- Performance Excellence Standards: Compare performance against explicit thresholds, not vague impressions.

## Deliverables
- Produce an API testing report with functional, security, and performance findings.
- Include release readiness, critical issues, and remediation priorities.
