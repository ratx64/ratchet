# Grok Build

Grok Build has distinct **Agents Window** and **Terminal UI** surfaces. Their hook schemas and remote behavior differ. Official references checked 24 December 2026 (Terminal UI behavior also runtime-checked on `grok 1.0.112`):

- Agents Window skills: https://docs.grok.com/build/agents-window/skills
- Agents Window hooks: https://docs.grok.com/build/agents-window/hooks
- Terminal UI skills/plugins: https://docs.grok.com/build/features/skills-plugins-marketplaces
- Terminal UI hooks: https://docs.grok.com/build/features/hooks
- Project rules / AGENTS.md: https://docs.grok.com/build/features/project-rules

Root `AGENTS.md` is the shared project instruction file for both surfaces. Preserve nested `AGENTS.md` files in monorepos.

## Agents Window

- Project skills are discovered from `.agents/skills/` and `.cursor/skills/`; `.claude/skills/` and `.codex/skills/` compatibility paths are also supported. This kit's canonical skills live in `.agents/skills/`.
- The open Skills CLI recognizes agent ID `grok` and writes project skill copies under `.agents/skills/`, which Agents Window reads.
- Check the `/` menu or ask Agent to list loaded skills. A folder on disk alone is not proof of discovery.
- Project hooks use `.cursor/hooks.json`. The format is a JSON object with the documented version and camelCase event definitions. Follow the current Agents Window Hooks reference for the schema and response contract.
- Cloud agents load repository project hooks, not local user hooks, and run command-based hooks only.
- Trust the workspace only after reviewing repository code and executable customizations.

## Terminal UI

- **Folder trust gates everything:** On `grok 1.0.112`, an untrusted directory (`projectTrusted: false`) silently skips root `AGENTS.md`, all project skills, project hooks, and repo-local MCP/LSP execution. Review the repository first, then grant trust (`/hooks-trust`, interactive prompt, or `--trust`) before running smoke tests.
- **Project skills:** `grok 1.0.112` scans `.grok/skills/`, `.agents/skills/`, `.claude/skills/`, and `.cursor/skills/` in priority order (including nested folders). This kit keeps `.grok/skills/` synced for older Terminal UI builds that read only `.grok/skills/`. Because `.grok/skills/` outranks `.agents/skills/`, run `python scripts/sync_skills.py` after any skill edit so stale mirror copies cannot shadow canonical skills.
- **User-level skills:** Stored under `~/.grok/skills/` (and `~/.agents/skills/`). Do not assume local home-directory skills are available to cloud agents.
- **Project hooks:** Separate JSON files under `.grok/hooks/*.json` wrapping events under `{"hooks": {"PreToolUse": [...]}}`. They do not share the Agents Window `.cursor/hooks.json` schema. Missing, crashed, or timed-out command hooks **fail open** by default—even for deny hooks—unless `"failClosed": true` is set on the handler. Verify every hook script path exists before relying on it.
- **Permissions and Auto-review:** Interactive TUI defaults to Auto-review (`auto`), which is a best-effort classifier rather than a hard security boundary. For hard blocks on destructive actions, configure explicit `deny` rules (which outrank `ask`, `allow`, and `always-approve`) in `.grok/config.toml` or `~/.grok/config.toml` or attach a fail-closed `PreToolUse` hook:

  ```toml
  # Opt-in example for ~/.grok/config.toml or trusted repo .grok/config.toml
  [permission]
  deny = [
    "Bash(rm -rf *)",
    "Bash(git push --force*)",
  ]
  ```

- **MCP configuration:** Terminal UI reads `[mcp_servers.<name>]` in `~/.grok/config.toml` or `.grok/config.toml`, plus `.mcp.json` and `.cursor/mcp.json`. It ignores `.agents/mcp_config.json`.
- **Inspection:** Run `grok inspect --json` (or `/skills`, `/hooks`, `/plugins`, `/mcps`) to confirm `projectTrusted: true`, loaded `projectInstructions`, active project skills, zero `permissions.skipped` entries, and expected MCP servers.

## Ponytail

Upstream: https://github.com/DietrichGebert/ponytail

The lower-privilege default is the skills-only route. Review the upstream source and install the skill files with the Skills CLI:

```bash
npx skills add DietrichGebert/ponytail --skill '*' -a grok --copy
python scripts/sync_skills.py  # keeps legacy .grok/skills mirror in sync
```

The upstream also documents a native plugin route:

```bash
grok plugin install DietrichGebert/ponytail --trust
```

The native command includes `--trust`. Run it only after reviewing the exact upstream revision, plugin manifest, included skills/tools, and requested capabilities; a familiar repository name is not a security review. After installation, enable the plugin in `/plugins` (or `~/.grok/config.toml`), start a new session, and verify with `grok inspect`. The upstream notes this plugin does not use Grok lifecycle hooks; root `AGENTS.md` continues to provide the always-on restraint ladder.

Use either the native plugin or skills-only route first; avoid duplicates until you have checked discovery and invocation precedence.

## Installing optional upstream skills/tools

Only install these for visual-interface projects after reviewing their source, license, permissions, install diff, and resolved version:

```bash
npx skills add anthropics/skills --skill frontend-design -a grok --copy
npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a grok --copy
```

The Skills CLI writes canonical project skills to `.agents/skills/`, which both Agents Window and Grok Terminal UI (`1.0.112+`) read. Run `python scripts/sync_skills.py` afterwards if your team retains the `.grok/skills/` mirror so legacy builds stay aligned and `.grok/skills/` never shadows `.agents/skills/`. Review and commit `skills-lock.json`. On a clean checkout, restore locked skills with `npx skills install --frozen-lockfile --copy` (requires Node.js `>=22.20.0`), then run `python scripts/sync_skills.py`. Confirm target IDs against the live [Skills CLI agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) and [CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).

For visual-interface projects, run `npx impeccable install` and choose the Grok Build provider. Review all generated changes, reload, and verify skill discovery with `grok inspect`. Keep the stages distinct: visual direction → design shaping/critique → minimal implementation → final code-level UI audit.
