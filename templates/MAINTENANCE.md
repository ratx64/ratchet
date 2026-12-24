# Engineering Maintenance Plan

> Owner: [name/role] · Last reviewed: [date]

## Maintenance objectives
[Observed recurring toil, reliability risk, performance target, or documentation obligation.]

## Routine inventory
| Routine | Trigger/schedule | Baseline | Target | Data/access | Budget/limit | Output | Owner | Approval boundary |
|---|---|---|---|---|---|---|---|---|

## Candidate recurring tasks
- Flaky test root-cause analysis:
- Dependency/security updates:
- Dead-code and stale feature-flag review:
- Fuzz/property-based testing in safe environments:
- CI duration and reliability:
- Bundle size/performance regression:
- Documentation drift:
- Backup/restore checks:
- Accessibility/security regression review:

## Safety requirements
- Start read-only and produce a report before write actions.
- Use synthetic/anonymized data where possible.
- Bound each run by scope, duration, and cost.
- Prefer issue/branch/PR output over automatic merge or production mutation.
- Never deploy, merge, delete data, alter credentials/permissions, export restricted data, or exceed spend budgets without approval.
- Make routines idempotent, observable, and safe to disable.

## Results and review
| Date/run | Result vs baseline | Changes/PR | Checks | Spend | Owner review | Follow-up |
|---|---|---|---|---:|---|---|

Disable or redesign a routine if it produces low-value noise, repeatedly fails, causes regressions, or cannot show measurable benefit.
