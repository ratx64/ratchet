---
name: verify
description: Verify a change against acceptance criteria using the repository's real tests, execution harness, and independent observable evidence. Use after implementation and before handoff or release.
---

# Verify a Change

## Purpose

Prove the changed behavior works in the actual project environment. Verification is evidence collection, not a confidence statement.

## Procedure

1. Read `AGENTS.md`, `PROJECT.md`, relevant project docs, and the task's original acceptance criteria.
2. Inspect Git status and the complete diff. Preserve pre-existing work. Identify the exact behavior and files in scope.
3. Discover commands from manifests, task scripts, Makefiles, CI, existing docs, and recent build logs. Do not invent commands or install a new test runner without justification.
4. Capture the baseline and distinguish pre-existing failures from failures introduced by the change.
5. Choose checks proportionate to risk: formatting/lint/type checks; targeted unit/component tests; integration/contract tests; end-to-end tests for critical journeys; security/dependency/secret checks; accessibility/responsive checks for UI; profiling/benchmarks for performance claims; migration/backup/restore/rollback checks for operational changes.
6. Run targeted checks first, then the broader relevant suite. Record exact commands, environment, exit status, and links/artifacts.
7. For frontend work, run the real app and use a browser/device harness when available. Inspect screenshots at representative widths; test keyboard navigation, focus, forms, errors, empty/loading/success states, zoom/reflow, contrast, and reduced motion as relevant. Automated accessibility scans are not proof of full accessibility.
8. For APIs/services, exercise actual contracts and meaningful failure paths. For data changes, verify invariants, idempotency, and recovery where relevant.
9. Inspect generated artifacts and the final diff. Check that tests actually exercise the claimed behavior rather than only implementation details.
10. Report pass/fail/blocked/not-run accurately. State remaining uncertainty and risk.

## Completion report

- Acceptance criterion:
- Evidence/artifact:
- Command or manual action:
- Result:
- Environment/version:
- Not tested and why:
- Remaining risk:

## Rules

- Never claim a test, browser check, audit, benchmark, deployment, or rollback was completed unless it was actually executed.
- A green build does not prove product usefulness, security, accessibility, or production readiness.
- A screenshot proves appearance at one state and viewport only; it does not prove interactions, accessibility, or responsive behavior generally.
- Do not mask failures by deleting tests, loosening assertions, skipping checks, or changing baselines without a documented reason and approval.
- If a check cannot run, say so and provide the smallest credible alternative. Do not fabricate evidence.
