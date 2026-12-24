# Project Documentation Map

Keep the repository root small. `PROJECT.md` is the current project brief; `AGENTS.md` is the persistent agent contract. Add detailed docs only when risk or complexity justifies them. For the starter kit repository itself, use `docs/KIT_MAINTENANCE.md`; do not copy it into ordinary projects.

| Document | Trigger | Primary owner |
|---|---|---|
| `PRODUCT.md`, `DESIGN.md` | User-facing product, content or design system | Product/design owner |
| `ARCHITECTURE.md` | Meaningful components, data flow, integrations or deployments | Technical owner |
| `AI_DATA_POLICY.md` | Non-public data, external AI, MCP, plugins or cloud agents | Technical + privacy/security owner |
| `AI_AGENT_THREAT_MODEL.md` | Agent tools, untrusted retrieval, consequential tool use or multi-agent workflows | Security/technical owner |
| `SECURITY.md` | Accounts, personal data, payments, secrets, privileged operations or production infra | Security/technical owner |
| `QUALITY_STRATEGY.md` | Maintained software with meaningful behavior | Engineering owner |
| `OPERATIONS.md` | Deployed/operated service | Service owner |
| `RELEASE.md` | Controlled release or migration process | Release owner |
| `AI_EVALUATION.md` | Model-driven or agentic product behavior | AI/product owner |
| `TOOLING.md` | MCP, plugins, cloud agents or external integrations | Technical/security owner |
| `DEPENDENCIES.md` | Material dependencies or supply-chain/license concerns | Engineering/security owner |
| `UPSTREAM_TOOLS.md` | Agent skills/plugins, MCP, hooks or external developer tools are installed | Technical/security owner |
| `MAINTENANCE.md` | Recurring engineering automation | Engineering owner |
| `RISK_REGISTER.md` | Multiple material risks need owners and review dates | Project owner |
| ADRs | Consequential or costly-to-reverse choices | Decision owner |

Copy from `templates/` only when triggered. `templates/AI_AGENT_THREAT_MODEL.md` contains the complete threat-model worksheet. Do not copy every template. A missing document is better than a stale document that falsely implies a review happened.
