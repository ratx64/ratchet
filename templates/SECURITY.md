# Security Requirements and Threat Model

> Owner: [name/role] · Last reviewed: [date] · Risk tier: [low/medium/high/critical]

## Scope and assets
- System boundaries:
- Sensitive assets and business impact:
- Data classes:
- Environments and trust boundaries:

## Actors and entry points
| Actor | Trust level | Capabilities | Entry points |
|---|---|---|---|

## Data flows and trust boundaries
[Add a data-flow diagram or concise description. Identify where untrusted input crosses a boundary and where data is stored, processed, or exported.]

## Threat scenarios
| Asset/boundary | Threat / abuse case | Preconditions | Impact | Likelihood | Mitigation | Verification evidence | Owner |
|---|---|---|---|---|---|---|---|

Consider authentication, authorization, tenant isolation, injection, SSRF, CSRF, XSS, secrets, supply chain, dependencies, data exposure, abuse/rate limits, availability, logs, backups, and administrative actions as applicable.

## Security requirements
- Authentication and session management:
- Authorization and least privilege:
- Input validation and output encoding:
- Tenant/data isolation:
- Encryption in transit/at rest:
- Secret handling and rotation:
- Dependency/build provenance:
- Logging, alerting, and audit trail:
- Backup, restore, and deletion:
- Incident response:

## Verification baseline
- Applicable standard/profile: [e.g. OWASP ASVS level and selected requirements]
- SAST / dependency / secret scanning:
- DAST / penetration test / abuse testing:
- Security test cases:
- Unresolved findings and accepted risks:

## Security gates
- Critical/high findings block release unless formally accepted by an authorized owner.
- Production credentials are never committed or placed in agent context.
- Privileged operations and changes to security boundaries require review.
- Security claims must cite actual test/review evidence.

## Residual risk and acceptance
| Finding | Residual risk | Accepted by | Expiry/review date | Compensating control |
|---|---|---|---|---|

This template is not a substitute for threat modeling, security testing, or qualified review. Use the current OWASP ASVS and relevant platform-specific guidance where applicable.
