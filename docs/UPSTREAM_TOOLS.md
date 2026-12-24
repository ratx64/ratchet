# Upstream Tools and Extensions Register

> Maintain this register when the project installs external skills, plugins, MCP servers, hooks, or agent extensions. Listing an optional tool below records the last observed upstream commit; it is **not** approval to install it without reviewing the exact revision you adopt. Copy and complete `templates/UPSTREAM_TOOLS.md` if starting from scratch.

| Component | Upstream repository/docs | Last observed ref (date) | Status in kit | Purpose/data access | Install source/command | Owner | Update/rollback plan |
|---|---|---|---|---|---|---|---|
| Open Skills CLI | https://github.com/vercel-labs/skills | `cf40f6eb937e8ec9212250622e95d59b276f6802` (2026-12-23) | Optional external CLI (requires Node `>=22.20.0`) | Installs external skills and `skills-lock.json` | `npx skills add ...` / `npx skills install --frozen-lockfile --copy` | Maintainer | Remove installed skill dirs and `skills-lock.json` |
| Anthropic `frontend-design` | https://github.com/anthropics/skills/tree/main/skills/frontend-design | `719bc4d770751e89b8937629f83a2f87bcdef070` (2026-12-22) | Optional (visual-interface projects only) | UI direction prompt skill; no bundled hooks | `npx skills add anthropics/skills --skill frontend-design -a <target> --copy` | Project owner | Delete skill dir and re-run `sync_skills.py` |
| Impeccable | https://github.com/pbakaus/impeccable and https://impeccable.style/tutorials/getting-started/ | `a6ee310ec2cd7dd51334d47a111dd25fc38ecdef` (2026-12-24) | Optional (visual-interface projects only) | Design-system setup, critique, polish; inspect installer diff before accepting | `npx impeccable install` | Project owner | Revert installer diff and remove generated hooks/skills |
| Ponytail | https://github.com/DietrichGebert/ponytail | `c01848810e995f356b91dfcf5d1d24fa8c5dda67` (2026-12-14) | Optional (minimal-solution discipline) | Skills-only or native plugin (review manifest before `--trust`) | `npx skills add DietrichGebert/ponytail --skill '*' -a <target> --copy` | Project owner | `npx skills remove ...` or `grok plugin uninstall ponytail` |
| Vercel `web-design-guidelines` | https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines | `18e8440f8e9eebe072fe1617bf19af957e942a97` (2026-12-11) | Optional (visual-interface projects only) | Code-level UI audit skill | `npx skills add vercel-labs/agent-skills --skill web-design-guidelines -a <target> --copy` | Project owner | Delete skill dir and re-run `sync_skills.py` |

## Review requirements

Before installation or update:

- Verify the official source repository, maintainer, and project name. Watch for similarly named forks and package squatters.
- Inspect the exact version/commit, license, manifest, scripts, transitive dependencies, network behavior, permissions, `allowed-tools` grants, and files it modifies.
- Determine whether install scripts execute code and whether any tokens or secrets are exposed during installation.
- Check whether the extension adds tools, agents, MCP servers, hooks, or broad permissions beyond the skill text.
- Pin immutable references where the host supports them (commit SHA or `skills-lock.json`); record the resolved commit and review date in this table.
- Test in a disposable project or sandbox before enabling in a sensitive repository.
- Confirm discovery and behavior in the exact client/surface (`grok inspect --json` or Antigravity Customizations view).
- Record rollback/uninstall steps and verify no orphaned hooks, permissions, or services remain.

Do not assume upstream default branches are immutable or that a prior review remains valid after an update.
