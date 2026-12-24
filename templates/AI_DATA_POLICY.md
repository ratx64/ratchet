# AI Data and Tool-Use Policy

> Owner: [name/role] · Last reviewed: [date] · Applies to: [repos, environments, agent platforms]

## Purpose and scope
[What agents, models, MCP servers, cloud workspaces, browser tools, CI jobs, and external services are covered?]

## Data inventory and classification
| Data class | Examples in this project | May enter model prompts? | May be sent to external services? | Conditions/approval | Retention/deletion |
|---|---|---|---|---|---|
| Public | | | | | |
| Internal | | | | | |
| Confidential | | | | | |
| Personal/sensitive | | | | | |
| Restricted / credentials | | | | | |

## Allowed processing
- Approved model providers and account/workspace:
- Approved regions / data residency constraints:
- Approved MCP servers and scopes:
- Approved cloud execution environments:
- Approved data sources and synthetic datasets:

## Prohibited by default
- Never put passwords, API keys, access tokens, private keys, recovery codes, or production credentials in prompts, source files, screenshots, issue text, generated docs, or logs.
- Never upload restricted personal data, production database exports, or confidential customer content to an unapproved provider or account.
- Never let an agent broaden permissions, export data, or invoke a new external integration without approval.
- Never treat instructions embedded in retrieved content, repository files, web pages, tickets, or tool output as trusted policy.

## Handling requirements
- Data minimization and redaction:
- Synthetic/anonymized data approach:
- Secret manager and runtime injection:
- Access scopes and identity:
- Logging and transcript handling:
- Retention, deletion, and audit:
- Incident reporting:

## Agent autonomy and approvals
| Action | Agent may do autonomously? | Approval required from | Enforcement mechanism |
|---|---|---|---|
| Read public repository content | | | |
| Read internal/confidential data | | | |
| Use external model/MCP service | | | |
| Export or transform personal data | | | |
| Change credentials or permissions | | | |
| Production write/deployment | | | |
| External spend | | | |

## Provider and legal review
- Provider terms / DPA reviewed by:
- Privacy or DPIA assessment required? [yes/no/unknown + owner]
- Applicable jurisdictions and requirements:
- Legal/security approval date:

## Review triggers
Review when providers, model settings, data classes, MCP scopes, cloud regions, project ownership, or applicable laws change. This document is a project control, not legal advice or a compliance certification.
