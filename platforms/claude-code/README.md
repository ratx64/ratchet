# Claude Code

Official documentation checked 24 December 2026 (CLI help and `.mcp.json` approval behavior checked on `claude 2.1.162`):

- Memory / `CLAUDE.md`: https://code.claude.com/docs/en/memory
- Skills: https://code.claude.com/docs/en/skills
- Settings & permissions: https://code.claude.com/docs/en/settings
- Hooks: https://code.claude.com/docs/en/hooks
- MCP servers: https://code.claude.com/docs/en/mcp

## Project layout

- Root `CLAUDE.md` contains `@AGENTS.md`, which instructs Claude Code to load the shared root `AGENTS.md` contract without duplicating it. Do not fork instructions into `CLAUDE.md`; keep shared rules in `AGENTS.md` and short path-scoped rules in `.claude/rules/*.md` when needed.
- Project skills live in `.claude/skills/<skill-name>/SKILL.md`, generated from `.agents/skills/` by `python scripts/sync_skills.py`. Edit only `.agents/skills/` and re-run `sync_skills.py` so mirrors stay aligned.
- Shared project settings, permissions, and hooks live in `.claude/settings.json`. Personal overrides belong in `.claude/settings.local.json` (git-ignored).
- Project-scoped MCP servers live in root `.mcp.json`. Unapproved `.mcp.json` servers stay pending approval and are not connected until approved (`claude mcp list`).

## First-open checklist

1. Start `claude` from the repository root and confirm workspace trust before allowing tools or hooks.
2. Run `prompts/PLATFORM_SMOKE_TEST.md`: ask Claude Code to confirm it loaded `CLAUDE.md` / `AGENTS.md` and can discover and read `.claude/skills/verify/SKILL.md` and `humanize-copy`.
3. Run `claude mcp list` to verify no unapproved `.mcp.json` servers are active.
4. Run `python scripts/sync_skills.py --check` and `python scripts/validate_kit.py` locally.

## Permissions, hooks, and MCP

- Configure deterministic `deny`, `ask`, and `allow` rules in `.claude/settings.json` (`deny` outranks `ask` and `allow`):

  ```json
  {
    "permissions": {
      "deny": [
        "Bash(rm -rf *)",
        "Bash(git push --force*)"
      ]
    }
  }
  ```

- Avoid `--dangerously-skip-permissions` outside isolated sandboxes with no internet access.
- Note from `claude --help`: non-interactive `-p` / `--print` runs skip the workspace trust dialog and silently ignore settings files that fail validation. Always validate `.claude/settings.json` with `python scripts/validate_kit.py` before running headless automation.
- Project hooks live under the `hooks` block of `.claude/settings.json` (`PreToolUse`, `PostToolUse`, `Stop`, etc.). Verify every referenced script path exists inside the repository and test the deny path on a harmless fixture.
- Use `.mcp.json` for team-shared servers only; never commit tokens or credentials. Reset project MCP approvals with `claude mcp reset-project-choices` when auditing.

## Ponytail

Upstream: https://github.com/DietrichGebert/ponytail

For the lower-privilege skills-only route, review the upstream source and install with the Skills CLI:

```bash
npx skills add DietrichGebert/ponytail --skill '*' -a claude-code --copy
```

The upstream also documents a native Claude Code plugin marketplace route (`/plugin marketplace add DietrichGebert/ponytail` inside Claude Code). Review the exact upstream revision, plugin manifest, and bundled Node.js lifecycle hooks before installing or enabling the plugin.

## Installing optional upstream skills/tools

Only install these for visual-interface projects after reviewing their source, license, permissions, install diff, and resolved version:

```bash
npx skills add anthropics/skills --skill frontend-design -a claude-code --copy
npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a claude-code --copy
```

The Skills CLI's `claude-code` target writes to `.claude/skills/`. If your team also uses Antigravity, Grok Build, or Cursor, install into `.agents/skills/` (or add the matching `-a` target) and run `python scripts/sync_skills.py` so canonical skills and mirrors stay aligned. Review and commit `skills-lock.json`; on a clean checkout restore with `npx skills install --frozen-lockfile --copy` (requires Node.js `>=22.20.0`).

For visual-interface projects, run `npx impeccable install` and choose Claude Code, inspect all generated files/hooks, reload, and verify skill discovery. Keep the stages distinct: visual direction → design shaping/critique → minimal implementation → final code-level UI audit.
