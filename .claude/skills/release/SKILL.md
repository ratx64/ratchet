---
name: release
description: Prepare and assess a release using the project's actual CI, security, migration, rollout, monitoring, and recovery requirements. Use when preparing a production or staged deployment.
---

# Release Readiness

## Authority boundary

This skill may inspect, plan, run non-production checks, and prepare release artifacts. It must not deploy, migrate production data, change permissions/secrets, export restricted data, or incur external spend without the required human approval. A user request to "prepare" is not approval to execute.

## Procedure

1. Read the original release scope, `PROJECT.md`, `docs/RELEASE.md`, `docs/OPERATIONS.md`, `docs/SECURITY.md`, and relevant ADRs.
2. Inspect branch, commit, full diff, release version, CI state, open defects, feature flags, dependencies, and environment differences.
3. Confirm acceptance criteria and required test/security/review gates. Verify results from actual CI artifacts; do not infer green status from local assumptions.
4. Review migrations for compatibility, lock/availability impact, data backfill, idempotency, sequencing, and rollback/roll-forward strategy.
5. Confirm secrets are provided by approved runtime mechanisms and not in tracked files or artifacts.
6. Confirm observability, alert thresholds, responsible owners, capacity, external dependency health, and support readiness.
7. Confirm backup and restore evidence where data durability is relevant.
8. Define staged rollout/feature-flag strategy, health checks, observation window, stop criteria, and rollback triggers.
9. Have an independent reviewer assess material changes. Record unresolved risks and named risk acceptances.
10. Present a release-readiness report. Wait for explicit approval before any production action.
11. After an approved release, verify actual deployed version and critical user journeys, inspect telemetry, and record rollback readiness and follow-up work.

## Go / no-go report

- Release and commit:
- Scope:
- CI/test/security/review evidence:
- Migration/data risk:
- Monitoring and owners:
- Rollback/restore evidence:
- Unresolved issues and accepted risks:
- Approval required from:
- Decision: GO / NO-GO / BLOCKED

Never call a release production-ready solely because a checklist is complete. A plan is not execution evidence.
