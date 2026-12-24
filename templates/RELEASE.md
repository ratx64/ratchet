# Release and Change Management

> Release owner: [name/role] · Last reviewed: [date]

## Release model
- Environments and promotion path:
- Versioning/tagging:
- Change window / freeze rules:
- Required approvals:

## Release gates
- [ ] Scope and acceptance criteria are met.
- [ ] Relevant CI checks pass.
- [ ] Independent review is complete for material/risky changes.
- [ ] Security, dependency and secrets checks are reviewed.
- [ ] Migrations are backward-compatible or safely sequenced.
- [ ] Backup and restore expectations are met.
- [ ] Monitoring, alerts and owner coverage are ready.
- [ ] Rollback/roll-forward plan is documented and tested where feasible.
- [ ] User-facing copy passed the humanize-copy editorial gate.
- [ ] Known risks and deferred work are accepted by an authorized owner.

## Migration plan
| Step | Precondition | Action | Compatibility concern | Verification | Recovery |
|---|---|---|---|---|---|

## Rollout plan
- Feature flags / canary / staged rollout:
- Health checks and observation window:
- Stop/rollback thresholds:
- Decision owner:

## Rollback / recovery
- Trigger conditions:
- Exact procedure:
- Data implications:
- Required access and approver:
- Last safe test and evidence:

## Post-release verification
- Critical user journeys:
- Error/latency/availability checks:
- Data correctness:
- Customer/support feedback:
- Follow-up actions and owners:

Never claim production deployment or rollback readiness based only on a written plan. Record actual deployment/test evidence.
