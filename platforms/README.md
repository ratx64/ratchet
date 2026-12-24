# Platform Setup Guides

Follow the guide for the exact development surface, not just the vendor name:

- [Google Antigravity App / CLI](google-antigravity/README.md)
- [Grok Build Agents Window](grok-build/README.md#agents-window)
- [Grok Build Terminal UI](grok-build/README.md#terminal-ui)
- [Cross-platform compatibility matrix](COMPATIBILITY_MATRIX.md)

Skills and hooks use different project directories and event schemas between surfaces. Never copy a hook configuration from one surface into another without checking the current schema. Complete `prompts/PLATFORM_SMOKE_TEST.md` after initial setup, after adding skills/hooks, and after major client updates.

The open Skills CLI currently recognizes `antigravity`, `antigravity-cli`, and `grok` as agent IDs and installs project copies into `.agents/skills/`. Grok Terminal UI (`1.0.112+`) reads `.agents/skills/` directly after folder trust, while `.grok/skills/` takes higher priority and is retained for legacy Terminal UI compatibility—run `python scripts/sync_skills.py` after adding external skills so `.grok/skills/` stays aligned and does not shadow `.agents/skills/`. See the [Skills CLI agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) and [command reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).

Official platform docs checked 24 December 2026. Runtime loading remains to be verified in the user's installed client.
