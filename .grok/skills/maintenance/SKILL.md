---
name: maintenance
description: Design, execute, or review recurring repository maintenance tasks such as flaky-test repair, dependency updates, dead-code cleanup, documentation drift, fuzzing, performance budgets, and CI optimization.
---

# Recurring Engineering Maintenance

## Purpose

Turn recurring maintenance into bounded, measurable, reviewable work. Automate observation and safe preparation; keep consequential changes reviewable and reversible.

## Before creating a routine

1. Read `AGENTS.md`, `PROJECT.md`, `docs/MAINTENANCE.md`, and relevant quality/security/operations docs.
2. Establish that the task addresses an observed issue, recurring toil, risk, or measurable improvement. Do not schedule work just because it is easy to automate.
3. Define baseline, target, measurement, schedule/trigger, owner, scope, time/token/cost budget, and stop condition.
4. Determine required data/access and whether the routine can run in a sandbox or read-only mode.
5. Define exclusions: production writes, destructive changes, secret/permission modifications, deployments, and external spend require explicit approval.
6. Decide output: report, issue, branch, or pull request. Prefer a reviewable PR over autonomous merges.

## Execution principles

- Start read-only. Gather evidence, reproduce, and report before editing.
- Keep each run bounded by time, scope, and resource budget.
- Make changes small and focused. Do not bundle unrelated cleanup with a maintenance fix.
- Preserve tests and meaningful assertions. Do not silence flakes by skipping tests or relaxing checks without root-cause analysis and approval.
- For fuzzing, use a safe test environment and synthetic data; never point fuzzers at production without explicit authorization.
- For dependencies, inspect changelogs, compatibility, license, vulnerabilities, lockfile effects, and rollback options.
- For CI/performance optimization, capture before/after measurements using the same workload and environment.
- For dead-code cleanup, prove references are absent, account for dynamic/reflection/plugin usage, and preserve public APIs unless removal is approved.
- For documentation drift, compare against source-of-truth implementation/configuration, not another stale document.
- Humanize any newly generated or materially rewritten human-facing copy.
- Run `verify` and request independent `review` for non-trivial changes.

## Routine safety

A recurring job may run unattended only if its access, data, schedule, budget, output, and stop conditions have been approved. A routine must not merge PRs, deploy, mutate production data, change credentials/permissions, or spend beyond its approved budget without explicit authorization.

Each run must be idempotent where possible, log its version and evidence, avoid concurrent conflicting runs, and stop safely on uncertainty or partial failure.

## Run report

- Routine and run ID/date:
- Trigger and scope:
- Baseline and target:
- Evidence gathered:
- Changes proposed/made:
- Checks and results:
- Cost/time consumed:
- PR/issue/report link:
- Risks and approvals still required:
- Next run / disable condition:
