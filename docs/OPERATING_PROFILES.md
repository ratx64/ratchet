# Operating Profiles and Minimum Controls

Select a profile in `PROJECT.md` based on **impact of failure, data sensitivity, external exposure, and operational consequence**. Do not select by project size, deadline, or developer preference alone. The selected profile is a minimum floor; applicable law, contract, platform policy, customer requirements and organization policy may require more.

## Profiles

| Control | Explore | Build | Production | High assurance |
|---|---|---|---|---|
| Git checkpoint before agent edits | Required | Required | Required | Required |
| Synthetic data by default | Required | Required | Required | Required |
| Project brief + acceptance criteria | Short | Required | Required | Reviewed/approved |
| Dependency/license review | New deps only | All runtime deps | All direct/transitive material deps | Formal provenance/SBOM policy |
| Automated tests | Smoke | Unit + integration as relevant | CI test suite + E2E for critical flows | Independent validation and evidence |
| CI | Optional for disposable spike | Required before merge | Required + branch protection | Required + controlled runners |
| Security review | Basic abuse check | Baseline threats | Documented threat model + independent review for high risk | Qualified specialist review and evidence |
| AI data/tool policy | No secrets/customer data | Required for external AI/MCP or non-public data | Required | Approved provider, region, purpose and access controls |
| Agent autonomy | Sandbox only | Bounded local changes | Environment-separated, approved release path | Strict allow-lists, isolated execution, dual control where warranted |
| Release controls | None if disposable | Manual review if shared | Staged release, monitoring, backup/recovery, rollback/roll-forward | Formal change control, rehearsals, signed/provenance controls as appropriate |
| Operations | None if disposable | Named owner for shared service | On-call/incident owner, SLOs and alerts | Tested incident/continuity procedures |
| Independent review | Optional | Consequential changes | Security/data/architecture/high-impact changes | Independent review required |

## Profile definitions

### Explore
For short-lived experiments and prototypes with no production data, credentials, customer exposure or deployment authority. Use a disposable or isolated environment. If the experiment touches real data or external systems, raise the profile.

### Build
For MVPs, internal tools and maintained applications. Establish project intent, acceptance criteria, tests, CI, data handling rules for external tools, dependency hygiene and review for consequential changes.

### Production
For customer-facing or deployed services. Require ownership, threat modeling appropriate to the system, protected branches, verified CI, release criteria, monitoring, backup and recovery plans, migration strategy, rollback/roll-forward procedures and documented access boundaries.

### High assurance
For regulated, safety-critical, sensitive, financially material or otherwise high-impact systems. Require qualified security/privacy/legal/domain experts, formal risk acceptance, strong isolation, controlled identity and tool permissions, traceable evidence, independent validation and exercised operational response. This kit cannot certify such a system.

## Escalation triggers

Raise the profile when any of the following appears:

- Production credentials, customer records, personal/sensitive data or confidential source data.
- Public network exposure, authentication/authorization or multi-tenant boundaries.
- Payments, financial decisions, health/safety decisions, critical infrastructure or irreversible actions.
- Agent/MCP/plugin access that can modify, export, publish, spend, deploy or delete.
- Third-party integrations that transfer restricted information.
- Material downtime, integrity or legal consequence if the system fails.

## Exceptions

An exception must identify the exact control, why it is not feasible, compensating control, residual risk, named accepting owner, expiration/review date and approval evidence. Agents must not grant or accept exceptions on behalf of owners.
