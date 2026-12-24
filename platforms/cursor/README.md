# Cursor

Official documentation checked 24 December 2026:

- Rules & `AGENTS.md`: https://cursor.com/docs/context/rules
- Skills: https://cursor.com/docs/context/skills
- Hooks: https://cursor.com/docs/agent/hooks
- MCP servers: https://cursor.com/docs/context/mcp

## Project layout

- Root `AGENTS.md` is the shared project contract; Cursor reads root and nested `AGENTS.md` files natively. Use `.cursor/rules/*.mdc` only for short, glob-scoped or path-specific rules—do not duplicate root `AGENTS.md`.
- Project skills are discovered directly from `.agents/skills/<skill-name>/SKILL.md` (Cursor also supports `.cursor/skills/<skill-name>/SKILL.md`). Keep Ratchet's canonical skills in `.agents/skills/` and avoid creating conflicting duplicates under `.cursor/skills/`.
- Project hooks live in `.cursor/hooks.json` (`"version": 1`, camelCase lifecycle events such as `beforeShellExecution`, `preToolUse`, `postToolUse`, `stop`). Do not copy Antigravity `.agents/hooks.json` or Claude `.claude/settings.json` hook schemas into `.cursor/hooks.json`.
- Project MCP servers live in `.cursor/mcp.json` (`{"mcpServers": {...}}`).

## First-open checklist

1. Open the repository root in Cursor.
2. Check Cursor Settings → Rules & Skills (or type `/` in Agent chat) to confirm `AGENTS.md` and the 8 skills from `.agents/skills/` are discovered.
3. Run `prompts/PLATFORM_SMOKE_TEST.md` and confirm the agent reads `AGENTS.md`, `verify`, and `humanize-copy`.
4. Run `python scripts/validate_kit.py` locally.

## Rules, hooks, and MCP

- Keep `.cursor/rules/*.mdc` minimal and scoped with `globs` rather than setting `alwaysApply: true` on large documents that duplicate `AGENTS.md`.
- `.cursor/hooks.json` executes local scripts over stdio JSON. Review every command before enabling hooks, verify script paths exist (`python scripts/validate_kit.py`), and test the deny path on a harmless fixture. Note that cloud/background agents can differ from desktop sessions in which lifecycle events fire (for example, `sessionStart` differences); verify behavior for the exact mode you use.
- Restrict `.cursor/mcp.json` to approved servers and least-privilege scopes. Never commit API keys or tokens; inject secrets from the environment.
- Workspace rules and hooks do not replace OS isolation, container sandboxes, Git branch protection, or deployment IAM.

## Ponytail

Upstream: https://github.com/DietrichGebert/ponytail

The lower-privilege default is the skills-only route via the Open Skills CLI:

```bash
npx skills add DietrichGebert/ponytail --skill '*' -a cursor --copy
python scripts/sync_skills.py  # keeps .grok/skills and .claude/skills mirrors in sync
```

The upstream also provides a Cursor hook installer (`node ponytail/scripts/cursor-hooks.js install --project`) that merges entries into `.cursor/hooks.json`, as well as a rule-only `.cursor/rules/ponytail.mdc` alternative. Do not run the hook installer until you have reviewed the upstream commit and scripts; avoid combining both the rule and hooks simultaneously.

## Installing optional upstream skills/tools

Only install these for visual-interface projects after reviewing their source, license, permissions, install diff, and resolved version:

```bash
npx skills add anthropics/skills --skill frontend-design -a cursor --copy
npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a cursor --copy
```

The Skills CLI's `cursor` target writes to `.agents/skills/`, which Cursor, Antigravity, and Grok Build (`1.0.112+`) all read directly. Run `python scripts/sync_skills.py` afterwards if your team also uses Claude Code (`.claude/skills/`) or older Grok Terminal UI builds (`.grok/skills/`). Review and commit `skills-lock.json`; on a clean checkout restore with `npx skills install --frozen-lockfile --copy` (requires Node.js `>=22.20.0`).

For visual-interface projects, run `npx impeccable install` and choose Cursor, inspect all generated files before accepting, reload, and verify skill discovery. Keep the stages distinct: visual direction → design shaping/critique → minimal implementation → final code-level UI audit.
