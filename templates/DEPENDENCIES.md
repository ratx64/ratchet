# Dependency and Supply-Chain Policy

> Owner: [name/role] · Last reviewed: [date]

## Scope

Include application packages, build plugins, AI skills, agent plugins, MCP servers, browser extensions, GitHub Actions, CI images, code generators and external APIs. These components can execute code or receive project data even when they are not conventional application dependencies.

## Dependency principles
- Prefer standard library, native platform features, and already-installed dependencies where appropriate.
- Add a dependency only when its value exceeds security, maintenance, licensing, performance, and operational costs.
- Do not install a dependency simply because an agent prefers its API or has seen it in examples.

## Approval criteria
For each new direct dependency, record:

| Package | Version/range | Purpose | License | Source/maintainer | Security status | Transitive impact | Exit/replacement plan | Owner |
|---|---|---|---|---|---|---|---|---|

Check supported runtime versions, release activity, maintainer health, vulnerability history, license compatibility, install scripts/native binaries, transitive dependencies, provenance, and lockfile behavior.

## Extension and agent-tool review

For skills/plugins/MCP/hooks/CI actions, record the upstream repository, exact version or commit, license, maintainer/provenance, install scripts, capabilities/permissions, data shared, runtime discovery status, owner, update cadence and uninstall/rollback plan. See `templates/UPSTREAM_TOOLS.md` where a separate register is warranted.

## Controls
- Commit lockfiles when appropriate for the ecosystem.
- Use trusted registries and approved package sources.
- Prefer reproducible installs and verify package integrity/provenance where supported.
- Use automated dependency and vulnerability review at a cadence proportionate to risk.
- Generate an SBOM when required by customer, regulatory, security, or operational requirements.
- Define update/patch ownership and an end-of-life policy.
- Never run untrusted package install scripts or arbitrary code with production credentials.

## Exceptions
| Dependency | Reason for exception | Risk | Compensating control | Approved by | Review/expiry |
|---|---|---|---|---|---|
