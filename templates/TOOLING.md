# Agent, Tool, and Integration Inventory

> Owner: [name/role] · Last reviewed: [date]

| Tool / MCP / plugin | Purpose | Data accessed/sent | Scopes/permissions | Environment | Owner | Cost/limits | Fallback | Review date |
|---|---|---|---|---|---|---|---|---|

## Approval and security checks
- [ ] Each integration has a documented purpose and owner.
- [ ] Requested scopes are least-privilege.
- [ ] No secrets are committed or placed in model-visible text.
- [ ] Data classification is compatible with provider and environment.
- [ ] Write/destructive actions are disabled or require approval unless explicitly authorized.
- [ ] Access can be revoked and credentials rotated.
- [ ] Usage, logs, retention and costs are understood.

## MCP-specific notes
Record server transport, tool allowlist/denylist, authentication source, data sent, timeouts, failure behavior, and whether the server is available to local or cloud agents. Do not copy tokens or credential values into this document.
