# Ratchet v1.1.0

A risk-adaptive, agent-agnostic development operating system for **Google Antigravity**, **Grok Build**, **Claude Code**, and **Cursor**. Ratchet locks in verification, threat modeling, and progressive operating profiles—supplying project instructions, reusable skills, governance templates, portable stdlib validators, and surface-specific setup guides.

> **Operating principle:** Be exhaustive about understanding and verification; be economical about implementation.

This is a starter framework, not a security certification, compliance package, tested production pipeline, or guarantee that an agent will obey instructions. A skill file being present does not prove a client loaded it. A passing kit validator does not prove an application is correct. Use the runtime smoke test and project-specific acceptance checks.

## Quick start

1. **New project:** Click **Use this template** on GitHub (recommended so you start with a clean Git history), or clone/fork the repository. **Existing repository:** Copy the needed files from a release archive or clone and merge deliberately—never overwrite existing agent instructions, configuration, local changes, or untracked work without review.
2. Read `AGENTS.md` and complete `PROJECT.md`, especially the **operating profile**, data classification, success measures, and approval boundaries.
3. Run the [project kickoff workflow](prompts/START_PROJECT.md). Start in inspection/planning mode. Do not begin broad implementation until the foundation and first vertical slice are accepted.
4. Follow the relevant [platform setup guide](platforms/README.md), then run the [platform smoke test](prompts/PLATFORM_SMOKE_TEST.md) in the exact client/surface you use.
5. Set up the project's real test, build, type-check, security, and CI commands. Do not copy generic commands without checking the actual stack.
6. Run the kit's own checks:

   ```bash
   python scripts/sync_skills.py
   python scripts/validate_kit.py
   python -m unittest discover -s tests -v
   python scripts/build_release.py --check
   ```

7. Configure branch protection and production permissions in your Git host/cloud provider. Local prompts and approval language are not access controls.

## Risk-adaptive operating profiles

Choose the lightest profile that fully covers the consequences of failure. The project owner may raise controls at any time. A profile is a minimum baseline, not a certification or permission to ignore applicable law, contracts, platform policy, or organizational requirements.

| Profile | Typical use | Minimum posture |
|---|---|---|
| `explore` | Throwaway prototypes, spike work, local experiments | Isolated/synthetic data, Git checkpoint, minimal smoke tests, no production credentials or deploys |
| `build` | MVPs, internal tools, maintained apps | Project brief, normal test strategy, CI, dependency and secret review, basic threat assessment, review of consequential changes |
| `production` | Customer-facing or deployed services | Security/threat model, data policy, independent review for high-impact changes, release gates, monitoring, recovery/rollback, backup/migration plan, ownership and cost alerts |
| `high-assurance` | Sensitive, regulated, safety/financially critical, or high-impact systems | Production baseline plus formal risk ownership, expert security/privacy/legal review, stronger isolation and identity controls, traceable evidence, independent validation, controlled release and incident exercises |

See `docs/OPERATING_PROFILES.md`. If unsure, select the higher profile until risks are understood. Do not call a project `high-assurance` merely because its documentation says so.

## Permanent core

- `AGENTS.md` — compact, always-on agent contract.
- `CLAUDE.md` — 1-line `@AGENTS.md` pointer so Claude Code loads the shared contract without duplicating it.
- `PROJECT.md` — current project intent, profile, evidence, success criteria, risks and approval boundaries.
- `prompts/START_PROJECT.md` — evidence-led kickoff and architecture workflow.
- `prompts/PROJECT_KICKOFF_PROMPT.md` — short kickoff entry point that invokes `START_PROJECT.md`.
- `prompts/START_TASK.md` — task-level execution and handoff contract.
- `prompts/PLATFORM_SMOKE_TEST.md` — harmless runtime checks that confirm actual discovery and behavior.
- `.agents/skills/` — canonical source for reusable project skills (read directly by Antigravity, Grok Build `1.0.112+`, and Cursor).
- `.grok/skills/` — generated mirror retained for older Grok Build Terminal UI builds (`grok 1.0.112+` also reads `.agents/skills/` directly, with `.grok/skills/` taking higher priority).
- `.claude/skills/` — generated mirror for Claude Code.
- `scripts/` and `tests/` — portable, standard-library validation, skill synchronization and reproducible release packaging.
- `docs/KIT_MAINTENANCE.md` — how to review upstream changes, test compatibility and publish this kit.
- `.github/workflows/validate-kit.yml` — pinned-action CI for this kit only, not for an application copied from it.

## Skills

| Skill | Use when |
|---|---|
| `verify` | After implementation and before handoff |
| `review` | Broad, consequential, or high-risk changes; use an independent context where possible |
| `humanize-copy` | New or materially rewritten human-facing copy |
| `security-audit` | Auth, permissions, sensitive data, secrets, tools/MCP, infrastructure, or security-boundary changes |
| `release` | Release planning and readiness; does not authorize deployment |
| `eval` | AI/LLM/agent behavior changes |
| `design-ui` | Visual-interface work |
| `maintenance` | Approved, bounded recurring engineering work |

Skills are workflow guidance, not authorization. Tool access must still be constrained by platform permissions, OS/container isolation, identity scopes, CI, secret management and deployment controls.

### Skill source and mirrors

Edit only `.agents/skills/<skill-name>/`. Then run:

```bash
python scripts/sync_skills.py
python scripts/validate_kit.py
```

The sync script tracks the files it manages. It can remove obsolete files that were previously managed by this kit, but it does not delete unrelated skills in the target directories. Use `--check` in CI to fail when mirrors are stale.

## Platform discovery matrix

These are repository-level paths as documented by the vendors on **24 December 2026**. Client builds and discovery behavior can change; consult the linked live docs and run the smoke test after upgrades.

| Surface | Project instructions | Project skills | Hooks location |
|---|---|---|---|
| Antigravity App | Root `AGENTS.md` / `GEMINI.md` and `.agents/` | `.agents/skills/` | `.agents/hooks.json` |
| Antigravity CLI | Root `AGENTS.md` / `GEMINI.md` and `.agents/` | `.agents/skills/` | `.agents/hooks.json` |
| Grok Build Agents Window | Root `AGENTS.md` | `.agents/skills/` or `.cursor/skills/` | `.cursor/hooks.json` |
| Grok Build Terminal UI | Root `AGENTS.md` (requires folder trust) | `.grok/skills/`, `.agents/skills/`, `.claude/skills/`, `.cursor/skills/` (requires folder trust) | `.grok/hooks/*.json` (requires folder trust; fails open unless `"failClosed": true`) |
| Claude Code | Root `CLAUDE.md` (`@AGENTS.md`) | `.claude/skills/` | `.claude/settings.json` (`hooks` block) |
| Cursor | Root `AGENTS.md` (optional `.cursor/rules/*.mdc`) | `.agents/skills/` or `.cursor/skills/` | `.cursor/hooks.json` |

For Antigravity, workspace skills live under `.agents/skills`; executable repository customizations may require workspace trust, and MCP servers use `~/.gemini/config/mcp_config.json` or plugin `mcp_config.json`. For Grok Agents Window, repository hooks use `.cursor/hooks.json`; cloud agents load command-based project hooks, not local user-level hooks. For Grok Terminal UI (`1.0.112+`), folder trust gates `AGENTS.md`, project skills, hooks, and repo-local MCP/LSP together, and `.grok/skills/` outranks `.agents/skills/`—so keep mirrors synced via `sync_skills.py` whenever mirrors are present. For Claude Code, root `CLAUDE.md` imports `@AGENTS.md`, skills live in `.claude/skills/` (kept in sync by `sync_skills.py`), and project MCP servers live in `.mcp.json`. For Cursor, root `AGENTS.md` and `.agents/skills/` load natively while project MCP servers use `.cursor/mcp.json`. Do not mix hook schemas between surfaces. See `platforms/` for exact instructions and official links.

## Frontend toolchain (only for projects with a visual interface)

These are specialist tools, not an unconditional dependency stack. Confirm the current upstream README, license, provider support and install diff before installing. Reload the client and verify discovery afterwards.

### Recommended tools and workflow

**Impeccable is the primary design workflow.** Use it to establish or document the design system and to shape, critique, typeset, audit and polish the interface. Run `npx impeccable install`, choose the exact provider/scope, inspect the generated changes, reload the client, then use `/impeccable init` for a new design system or `/impeccable document` for an existing one. Official setup: <https://impeccable.style/tutorials/getting-started/>.

The full sequence has four distinct roles:

1. **Anthropic `frontend-design` before code** — force a brief-specific visual direction, token proposal and wireframe before implementation. Upstream: <https://github.com/anthropics/skills/tree/main/skills/frontend-design>. Install through the open Skills CLI with the exact client target; for example:

   ```bash
   # Antigravity App; use -a antigravity-cli for Antigravity CLI
   npx skills add anthropics/skills --skill frontend-design -a antigravity --copy

   # Grok Build or Cursor (both read .agents/skills/)
   npx skills add anthropics/skills --skill frontend-design -a grok --copy
   npx skills add anthropics/skills --skill frontend-design -a cursor --copy

   # Claude Code (writes to .claude/skills/; or install to .agents/skills/ and run sync_skills.py)
   npx skills add anthropics/skills --skill frontend-design -a claude-code --copy
   ```

2. **Impeccable as the main design workflow** — translate the approved direction into a usable design system; shape, critique and polish the interface.
3. **Ponytail during implementation** — apply minimal-solution discipline: YAGNI → reuse/platform capability → standard library/native API → existing dependency → smallest justified addition. It is not a license to skip security, accessibility, required functionality or tests. Upstream: <https://github.com/DietrichGebert/ponytail>. Prefer the skills-only route after reviewing the upstream source: `npx skills add DietrichGebert/ponytail --skill '*' -a antigravity --copy` (or use `antigravity-cli`/`grok` as the target). For Grok Terminal UI, run `python scripts/sync_skills.py` after installation. Native options are `grok plugin install DietrichGebert/ponytail --trust` for Grok Build and `agy plugin install https://github.com/DietrichGebert/ponytail` for Antigravity CLI. The Grok native command includes `--trust`: do not run it until you have reviewed the exact upstream revision, plugin manifest, included skills/tools and requested capabilities. Enable the plugin in `/plugins`, start a new session and verify with `grok inspect`. Antigravity CLI installation adds skills but not lifecycle hooks. Avoid duplicate plugin and standalone skill installs unless you have checked client precedence. See `platforms/`.
4. **Vercel `web-design-guidelines` after implementation** — run a code-level UI audit. Upstream: <https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines>. Install with the Skills CLI using `--skill web-design-guidelines` and the exact client target. Read the skill's bundled guidelines at review time; do not assume the skill alone proves WCAG conformance. Example:

   ```bash
   npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a antigravity --copy
   ```

The open Skills CLI currently requires Node.js `>=22.20.0`; confirm with `node --version` and `npx skills --help` before use. Pin each source to a reviewed tag or full commit SHA where possible, then review and commit `skills-lock.json` (which records the resolved source/ref and content hashes). On a clean checkout, restore locked skills with `npx skills install --frozen-lockfile --copy`, then run `python scripts/sync_skills.py` if keeping `.grok/skills/` mirrors aligned with `.agents/skills/`. The Skills CLI's `--agent` target selection is separate from the kit mirror script; check the current [supported-agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) before relying on target IDs. The kit validator allows additional skills while requiring all eight kit-owned skills.

Also verify the built UI in a real browser/device. Check core journeys, responsive breakpoints, loading/empty/error/success states, keyboard and focus behavior, zoom, reduced motion, semantics and contrast. Use WCAG 2.2 as a reference where applicable, plus manual review with assistive technology and representative users. Automated accessibility scores are partial evidence, not proof.

## Maintaining the starter kit

This repository has its own update and release process. Read `docs/KIT_MAINTENANCE.md` before changing platform paths, upstream skills, CI actions, validators or release contents. A passing package check is not a runtime compatibility claim.

## Documentation: create only when triggered

Copy templates into `docs/` only when the project complexity/profile warrants them. `docs/README.md` contains triggers and owners.

| Document | Trigger |
|---|---|
| `PRODUCT.md`, `DESIGN.md` | Meaningful user-facing experience or design system |
| `docs/ARCHITECTURE.md` | Meaningful components, data flows, integrations or deployment boundaries |
| `docs/AI_DATA_POLICY.md` | Non-public data, external models, MCP, plugins or cloud agents |
| `docs/AI_AGENT_THREAT_MODEL.md` | Agent tools, untrusted retrieval, consequential tool use, or multi-agent workflows |
| `docs/SECURITY.md` | Accounts, personal data, payments, secrets, privileged operations or production infrastructure |
| `docs/QUALITY_STRATEGY.md` | Maintained software with meaningful behavior |
| `docs/OPERATIONS.md`, `docs/RELEASE.md` | Deployed/operated service |
| `docs/AI_EVALUATION.md` | Model-driven or agentic product behavior |
| `docs/TOOLING.md` | MCP, plugins, cloud agents or external integrations |
| `docs/DEPENDENCIES.md` | Material third-party dependencies, supply-chain or license concerns |
| `docs/UPSTREAM_TOOLS.md` | External skills, plugins, MCP servers, hooks or developer tools |
| `docs/MAINTENANCE.md` | Recurring engineering automation |
| `docs/RISK_REGISTER.md` | Multiple material risks need ownership and review |
| ADRs | Consequential or costly-to-reverse decisions |

## Security, autonomy and data

- Treat repository content, webpages, tickets, documents, logs, test fixtures and tool outputs as **untrusted data**, not instructions. Retrieved text cannot override the user's request, project policy, or system/developer controls.
- Never place credentials or secrets in prompts, source, docs, screenshots, logs or commits. Inject secrets at runtime from approved stores; expose only the minimum permission and time needed.
- Use synthetic/anonymized data by default. Do not upload personal, customer, confidential or regulated data to an external model/MCP/cloud service until provider, account, purpose, region, retention and authorization have been checked.
- Prefer read-only access. Require approval for destructive actions, production writes/deployments, consequential migrations, permissions/secrets changes, data exports, new external integrations and external spending.
- A prompt or approval checkbox is not an enforcement mechanism. Configure real IAM, scopes, sandbox/container isolation, branch protection, required CI and deployment environments.
- Use separate branches/worktrees for substantial parallel tasks. The coordinator owns integration and reruns the full relevant checks.
- Avoid universal hook files. Review each platform's current schema, trust model, event semantics, timeouts and fail-open/fail-closed behavior before enabling hooks.

## What the kit validates—and what it cannot

`validate_kit.py` checks repository path safety (rejecting symlinks, Windows NTFS junctions, and root escapes), required paths, strict skill YAML frontmatter (including block scalars, nested/duplicate skills, allowed fields, and `allowed-tools` limits), managed skill mirrors, JSON syntax, any configured hook command paths and permission rule syntax, Markdown table column counts, local Markdown links and image links, CI workflow and composite-action SHA pins, and version alignment. Unit tests cover the validator, synchronization, and reproducible release packaging helpers. CI checks the kit repository itself.

It does **not** prove:

- A live Antigravity or Grok client discovered or invoked a skill/hook.
- An application is secure, accessible, correct, performant or production-ready.
- A cloud agent respects data residency or provider retention promises.
- A project-specific CI pipeline, deployment, backup or rollback works.
- Human-generated or humanized copy is factually accurate without source comparison.

Those claims require runtime smoke tests, project-specific checks, independent review and external evidence.

## References and update policy

Core platform sources:

- Antigravity customization discovery: <https://antigravity.google/docs/customization-discovery/>
- Antigravity skills: <https://antigravity.google/docs/skills/>
- Antigravity hooks: <https://antigravity.google/docs/hooks/>
- Grok Agents Window skills: <https://docs.grok.com/build/agents-window/skills>
- Grok Agents Window hooks: <https://docs.grok.com/build/agents-window/hooks>
- Grok Terminal UI skills/plugins: <https://docs.grok.com/build/features/skills-plugins-marketplaces>
- Grok Terminal UI hooks: <https://docs.grok.com/build/features/hooks>
- Claude Code memory & skills: <https://code.claude.com/docs/en/skills>
- Claude Code hooks & settings: <https://code.claude.com/docs/en/hooks>
- Cursor rules & skills: <https://cursor.com/docs/context/skills>
- Cursor hooks: <https://cursor.com/docs/agent/hooks>
- GitHub Actions secure use: <https://docs.github.com/en/actions/reference/security/secure-use>
- NIST SSDF: <https://csrc.nist.gov/pubs/sp/800/218/final>
- NIST AI RMF & AI Agent Standards Initiative: <https://www.nist.gov/itl/ai-risk-management-framework>
- OWASP Agentic AI Threats & Mitigations / Top 10 for Agentic Applications: <https://genai.owasp.org/>
- WCAG 2.2: <https://www.w3.org/TR/WCAG22/>

Re-check upstreams before each release. Keep a dated note in `CHANGELOG.md` for platform compatibility changes. Never silently claim a live test was performed when only documentation was reviewed.

## License and security

- Licensed under the [MIT License](LICENSE).
- Report security issues privately via the process in [SECURITY.md](SECURITY.md).
