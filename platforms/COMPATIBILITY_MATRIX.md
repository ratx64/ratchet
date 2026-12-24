# Platform Compatibility Matrix

**Research date:** 24 December 2026. **Status:** mixed — see per-surface evidence labels below. Complete `prompts/PLATFORM_SMOKE_TEST.md` in your installed client and record exact versions and outputs.

This matrix separates vendor documentation from observed runtime introspection. A file on disk does not prove a client loaded or enforced it.

| Capability | Antigravity App | Antigravity CLI | Grok Agents Window | Grok Terminal UI |
|---|---|---|---|---|
| Root instructions | `AGENTS.md`, `GEMINI.md` | `AGENTS.md`, `GEMINI.md` | `AGENTS.md` | `AGENTS.md` family (requires folder trust) |
| Project skill root | `.agents/skills/` | `.agents/skills/` | `.agents/skills/` or `.cursor/skills/` | `.grok/skills/`, `.agents/skills/`, `.claude/skills/`, `.cursor/skills/` (priority order; requires folder trust) |
| Kit canonical skills | Direct | Direct | Direct | Direct on Grok 1.0.112+; `.grok/skills/` mirror retained for legacy builds (keep synced so mirrors do not shadow `.agents/skills/`) |
| Project hook config | `.agents/hooks.json` | `.agents/hooks.json` | `.cursor/hooks.json` | `.grok/hooks/*.json` (requires folder trust; fails open unless `"failClosed": true`) |
| MCP config | Global `~/.gemini/config/mcp_config.json` or plugin `plugins/<name>/mcp_config.json` | Global `~/.gemini/config/mcp_config.json` or plugin `plugins/<name>/mcp_config.json` | `.cursor/mcp.json` / workspace MCP | `.grok/config.toml` `[mcp_servers.*]`, `.cursor/mcp.json`, `.mcp.json` |
| Skills CLI target | `antigravity` | `antigravity-cli` | `grok` | `grok` (plus `sync_skills.py` if keeping `.grok/skills/` mirror) |
| Cloud/remote nuance | Repo skills load in supported remote flows; executable customizations depend on trust/environment | Repo skills load in supported remote flows; executable customizations depend on trust/environment | Project hooks load in cloud agents; local user hooks do not; cloud agents support command hooks only | Check cloud-worker sync, folder trust, and plugin semantics for the exact release |
| Runtime confirmation | Customizations view / `/agy-customizations` and smoke test | `agy` customization inspection and smoke test | `/` skill menu/customization UI and smoke test | `grok inspect --json`, `/skills`, `/hooks`, and smoke test |
| Current evidence level | Partially `runtime-tested` (instructions + skills); hooks/MCP/permissions `source-verified` | `source-verified` (`agy` CLI not runtime-tested) | `source-verified` (GUI/cloud not runtime-tested) | `runtime-tested` (`grok 1.0.112`, Windows) |

## Evidence boundaries

- **Antigravity App:** Live workspace sessions confirmed root `AGENTS.md` and `.agents/skills/*/SKILL.md` discovery without requiring `.git`. Bundled Antigravity customization docs specify `.agents/hooks.json` for workspace hooks and `~/.gemini/config/mcp_config.json` or `plugins/<name>/mcp_config.json` for MCP servers. Restricted Mode can block executable customizations until workspace trust is granted.
- **Antigravity CLI:** Discovery paths and `Deny > Ask > Allow` permission precedence are documentation-verified only until tested with an installed `agy` binary.
- **Grok Agents Window:** Official docs distinguish this surface from Terminal UI; project skill locations include `.agents/skills/` and `.cursor/skills/`, and project hooks use `.cursor/hooks.json`. Cloud agents load command-based project hooks, not local user hooks. Runtime validation on Agents Window remains required.
- **Grok Terminal UI (`grok 1.0.112`):** Runtime `grok inspect --json` confirmed three behaviors that affect setup:
  1. **Unified folder trust:** In an untrusted folder (`projectTrusted: false`), Grok silently skips root `AGENTS.md`, all project skills, and project hooks. Grant trust before testing discovery.
  2. **Native `.agents/skills/` discovery:** Grok 1.0.112 discovers skills in `.grok/skills/`, `.agents/skills/`, `.claude/skills/`, and `.cursor/skills/` in priority order, including nested folders. Because `.grok/skills/` outranks `.agents/skills/`, always run `python scripts/sync_skills.py` whenever mirrors are kept, or delete stale mirrors.
  3. **Permissive skill loading and fail-open hooks:** Grok 1.0.112 loads malformed `SKILL.md` files (truncating overlong descriptions to 1024 characters) and loads hooks with missing scripts without startup errors; missing or crashing hooks fail open unless `"failClosed": true` is set. Default Auto-review (`auto`) is a best-effort classifier, not a hard security boundary—use explicit `[permission] deny` rules or fail-closed `PreToolUse` hooks for hard blocks.
- **Skills CLI:** Upstream `vercel-labs/skills` lists `antigravity`, `antigravity-cli`, and `grok` targeting `.agents/skills/` and requires Node.js `>=22.20.0`. Check the live list before relying on target IDs.

## Updating this matrix

When a vendor changes discovery:

1. Capture the official documentation URL and access date.
2. Update the platform guide and this matrix together.
3. Run filesystem validation and all unit tests.
4. Test discovery and harmless invocation in the actual client surfaces available to maintainers.
5. Record exact client versions, OS, evidence and known gaps.
6. Do not mark `runtime-tested` when only docs, local paths or CI were checked.
