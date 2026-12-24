---
name: review
description: Independently challenge a proposed code change or pull request for correctness, regressions, security, data integrity, accessibility, performance, and unnecessary complexity. Use before merge or release when risk or scope warrants it.
---

# Independent Change Review

## Structural independence

Act as a read-only reviewer, not a co-author. Do not edit implementation files during review unless explicitly asked; return findings to the implementation owner.

- **Separate context and tool boundary:** Run in a separate agent, session, or model with read-only tools when the platform supports it. For `production` and `high-assurance` profiles, a same-context review by the implementer **cannot** satisfy the independent-review gate—require an external reviewer (and enforce it with Git host branch protection / `CODEOWNERS`).
- **Bounded handoff inputs:** Review from immutable original requirements (issue, ticket, PR spec, or commit prior to implementation), raw `git diff`, current repository files, and raw test/CI logs. Do not accept the implementer's narrative summary as proof of behavior or test passage.
- **Guard against shared-instruction drift:** Check whether the diff itself modified `AGENTS.md`, `PROJECT.md`, tests, CI workflows, or security policies. Treat any self-relaxed requirement or loosened assertion as a finding unless approved by an owner outside the diff.
- **Explicit disclosure:** If a separate read-only context is unavailable (allowed only for `explore` or low-risk `build` changes), state at the top of the report: `Independence: NOT INDEPENDENT (same-context review)`.

## Review procedure

1. Read the immutable original requirement, acceptance criteria, `AGENTS.md`, `PROJECT.md`, and relevant security/architecture/quality docs.
2. Inspect the complete diff and worktree state. Read surrounding code and trace callers, data contracts, permissions, persistence, migrations, async flows, retries, errors, config, and deployment implications.
3. Independently reconstruct intended behavior. Compare code and tests against each acceptance criterion.
4. Check for concrete defects: logic errors, edge cases, race conditions, unsafe retries, authorization/tenant isolation gaps, injection, data exposure, destructive behavior, secret leakage, supply-chain issues, symlink/junction path escapes, compatibility breaks, missing observability, accessibility failures, performance regressions, and weak tests.
5. Verify that test changes keep meaningful assertions and do not merely mirror current implementation bugs or skip critical checks silently.
6. Apply the smallest-complete-change ladder. Flag abstractions, dependencies, configuration, or code that adds complexity without demonstrated value.
7. Run targeted checks for material findings when feasible. Do not report speculative concerns as confirmed bugs.
8. If no findings are identified, state precisely what was reviewed, what commands ran, and what was not executed. Never imply the entire system is defect-free.

## Finding format

For each finding:

- Severity: Critical / High / Medium / Low
- File and line:
- Concrete failure scenario:
- Why the current change permits it:
- Impact:
- Smallest viable correction:
- Evidence or test that confirms it:

Order findings by severity. Separate blockers from recommendations. Omit style preferences that do not create meaningful risk.
