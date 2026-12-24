# Platform Setup Guides

Follow the guide for the exact development surface, not just the vendor name:

- [Google Antigravity App / CLI](google-antigravity/README.md)
- [Grok Build Agents Window](grok-build/README.md#agents-window)
- [Grok Build Terminal UI](grok-build/README.md#terminal-ui)
- [Claude Code](claude-code/README.md)
- [Cursor](cursor/README.md)
- [Cross-platform compatibility matrix](COMPATIBILITY_MATRIX.md)

Skills and hooks use different project directories and event schemas between surfaces. Never copy a hook configuration from one surface into another without checking the current schema. Complete `prompts/PLATFORM_SMOKE_TEST.md` after initial setup, after adding skills/hooks, and after major client updates.

The open Skills CLI recognizes `antigravity`, `antigravity-cli`, `grok`, and `cursor` (installing into `.agents/skills/`) as well as `claude-code` (installing into `.claude/skills/`). Run `python scripts/sync_skills.py` after adding canonical skills to `.agents/skills/` so both `.claude/skills/` (for Claude Code) and `.grok/skills/` (for older Grok Terminal UI builds, which otherwise outrank `.agents/skills/`) stay aligned. See the [Skills CLI agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) and [command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).

Official platform docs checked 24 December 2026. Runtime loading remains to be verified in the user's installed client.
