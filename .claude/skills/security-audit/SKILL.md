---
name: security-audit
description: Perform a scoped, evidence-based security review of code, architecture, infrastructure, dependencies, data flows, or agent tool access. Use for security-sensitive changes and before meaningful releases.
---

# Security Audit

## Scope and limits

This is a structured review, not a penetration-test certification, legal opinion, or guarantee of security. State the scope, environment, exclusions, and evidence. Do not probe production or third-party systems without explicit authorization.

## Procedure

1. Read `AGENTS.md`, `PROJECT.md`, `docs/AI_DATA_POLICY.md`, `docs/AI_AGENT_THREAT_MODEL.md`, `docs/UPSTREAM_TOOLS.md`, and `docs/SECURITY.md` if present.
2. Inspect Git status and diff. Preserve uncommitted user work.
3. Identify assets, actors, entry points, trust boundaries, data flows, privileged actions, and external dependencies.
4. Verify authentication, authorization, tenant isolation, input validation, output encoding, session handling, secrets, error paths, logging, rate limits, file handling, network access, and data retention as applicable.
5. Examine dependency manifests/lockfiles and existing CI security scans. Use established scanners already configured; recommend a maintained scanner (for example, Gitleaks for secrets or an ecosystem-native dependency scanner) only when missing and justified.
6. Map web application requirements to a suitable OWASP ASVS version/profile when applicable. Do not claim ASVS compliance from an informal review.
7. For AI/agent workflows, inspect prompt-injection boundaries, tool permissions, MCP scopes, untrusted retrieved content, extension/plugin provenance, secret exposure, data sent to third-party providers, cloud-runtime assumptions, subagent trust and consequential tool side effects. Map findings to the AI-agent threat model when applicable.
8. Validate findings with safe, bounded tests. Do not exfiltrate data, exploit live systems, or make destructive changes.
9. Separate confirmed findings from hypotheses and missing evidence.

## Finding format

- Severity: Critical / High / Medium / Low / Informational
- Affected component and location:
- Preconditions and concrete attack path:
- Impact and affected data/assets:
- Evidence/reproduction:
- Recommended correction:
- Verification required:
- Owner / acceptance authority:

## Release guidance

Critical/high unresolved findings block release by default. Any exception requires explicit acceptance by an authorized owner, a documented expiry/review date, and compensating controls. Never silently accept a risk on behalf of the owner.
