# Google Antigravity App and CLI

Official documentation checked 24 December 2026 (Antigravity App instructions and `.agents/skills/` discovery also runtime-checked):

- Customization discovery: https://antigravity.google/docs/customization-discovery/
- Skills: https://antigravity.google/docs/skills/
- Features (rules, skills, MCP, hooks): https://antigravity.google/docs/features/
- Hooks: https://antigravity.google/docs/hooks/
- Workspace trust: https://antigravity.google/docs/workspace-trust/

## Project layout

- Keep shared instructions in root `AGENTS.md`. Antigravity also recognizes `GEMINI.md`. Each rule file is subject to Antigravity's per-file cap (24 KB) and aggregate rules token budget.
- Keep project skills one level below `.agents/skills/<skill-name>/SKILL.md`. Always include both `name` (matching the folder name) and `description` in frontmatter so skills stay valid across strict Agent Skills parsers and Antigravity's bundled skill rules.
- Antigravity reads workspace customizations from `.agents/`; prefer this path over legacy `.agent/` for new projects.
- Each skill directory must sit directly under `.agents/skills/` unless you add a supported `.agents/skills.json` discovery manifest.
- Project-level skills committed to the repository are the portable option for team and supported remote workflows. Personal-only skill locations do not travel with a repository.

## First-open checklist

1. Open the repository root as the workspace (or start `agy` from it).
2. Check the workspace trust state. In Restricted Mode, executable project customizations such as hooks, MCP, environment variables, and executable plugin components can remain blocked until the workspace is trusted. Do not trust an unfamiliar repository simply to make hooks run.
3. Use the Customizations view or `/agy-customizations` to confirm discovered rules and skills.
4. Run `prompts/PLATFORM_SMOKE_TEST.md`; ask the agent to list the exact discovered skills and read `verify` and `humanize-copy`.
5. Run `python scripts/validate_kit.py` locally.

## Rules, hooks, permissions, and MCP

- Root `AGENTS.md` is the shared behavioral baseline. Use `.agents/rules/*.md` for short conditional rules only; avoid duplicating root instructions.
- Workspace hooks use `.agents/hooks.json` (named hook keys mapping to events such as `PreToolUse` returning JSON `{"decision": "deny" | "ask" | "force_ask" | "allow"}`). Read the current Hooks reference before creating one, and verify every referenced command path exists.
- Antigravity's permission engine evaluates `action(target)` rules with strict precedence: **`Deny > Ask > Allow`**. Configure explicit `Deny` rules for destructive commands rather than relying on prose alone.
- Per Antigravity's customization documentation, MCP servers are configured in global `~/.gemini/config/mcp_config.json` or inside plugins at `plugins/<plugin_name>/mcp_config.json` (not an arbitrary repo file). Add only necessary servers and least-privilege scopes; never commit credentials or tokens.
- Hook and agent approvals do not replace OS permissions, container isolation, provider-side access controls, or deployment IAM.

## Ponytail

Upstream: https://github.com/DietrichGebert/ponytail

The upstream installation guide documents Antigravity CLI installation as:

```bash
agy plugin install https://github.com/DietrichGebert/ponytail
```

This installs skills only; lifecycle hooks are not installed for Antigravity, so root `AGENTS.md` remains the always-on restraint ladder. Verify installed commands in your client (upstream verified against Antigravity CLI 1.3.3).

For Antigravity App or a Skills CLI-only setup:

```bash
npx skills add DietrichGebert/ponytail --skill '*' -a antigravity --copy
```

Use `-a antigravity-cli` for the CLI target. Avoid combining duplicate plugin and skills-only installations unless you have checked client precedence.

## Installing optional upstream skills/tools

Only install these for visual-interface projects after reviewing their source, license, permissions, install diff, and resolved version. The open Skills CLI supports `antigravity` (App) and `antigravity-cli` (CLI):

```bash
# App
npx skills add anthropics/skills --skill frontend-design -a antigravity --copy
npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a antigravity --copy

# CLI
npx skills add anthropics/skills --skill frontend-design -a antigravity-cli --copy
npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a antigravity-cli --copy
```

Review and commit `skills-lock.json` if teammates should restore the same skill content. On a clean checkout, use `npx skills install --frozen-lockfile --copy` (requires Node.js `>=22.20.0`). Confirm agent IDs and flags against the live [Skills CLI agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) and [CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).

For the design workflow, use Anthropic `frontend-design` before coding; run `npx impeccable install` and select Antigravity for design-system setup, shaping, critique, and polish; apply Ponytail's minimal-solution ladder during implementation; and run Vercel `web-design-guidelines` afterwards. Review Impeccable's installer diff and provider selection before accepting changes. Do not install frontend tooling for backend-only work.
