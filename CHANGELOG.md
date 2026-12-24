# Changelog

## 1.1.0 — 2026-12-24

Added first-class **Claude Code** and **Cursor** support alongside Google Antigravity and Grok Build.

- Added root `CLAUDE.md` (`@AGENTS.md` pointer) so Claude Code loads the shared contract without duplicating `AGENTS.md` or inflating Grok's context window.
- Added dedicated setup guides: `platforms/claude-code/README.md` and `platforms/cursor/README.md`.
- Upgraded `.claude/skills/` mirror documentation to first-class Claude Code support and documented Cursor's native `.agents/skills/` discovery.
- Expanded `platforms/COMPATIBILITY_MATRIX.md`, `README.md`, `prompts/PLATFORM_SMOKE_TEST.md`, `prompts/START_PROJECT.md`, and `docs/KIT_MAINTENANCE.md` for all six surfaces.
- Added `.claude/settings.local.json` to `.gitignore` and `templates/.gitignore`.
- Extended `scripts/validate_kit.py` and `tests/test_validate_kit.py` to require and validate `CLAUDE.md` (`@AGENTS.md` pointer), `platforms/claude-code/README.md`, `platforms/cursor/README.md`, `.cursor/hooks.json` command paths, and `.mcp.json` / `.cursor/mcp.json` structure.

## 1.0.0 — 2026-12-24

Initial public open-source release of Ratchet (`ratx64/ratchet`) under the MIT License.

### Core framework & governance
- Added compact root agent contract (`AGENTS.md`), project brief (`PROJECT.md`), kickoff and task workflows (`prompts/START_PROJECT.md`, `prompts/PROJECT_KICKOFF_PROMPT.md`, `prompts/START_TASK.md`), and runtime smoke test (`prompts/PLATFORM_SMOKE_TEST.md`).
- Added progressive `explore`, `build`, `production`, and `high-assurance` operating profiles (`docs/OPERATING_PROFILES.md`) with escalation triggers and exception rules.
- Added eight canonical skills under `.agents/skills/`: `verify`, `review`, `humanize-copy`, `security-audit`, `release`, `eval`, `design-ui`, and `maintenance`, plus manifest-tracked compatibility mirrors in `.grok/skills/` and `.claude/skills/`.
- Added conditional project templates under `templates/`, including an AI-agent threat model mapped to OWASP Agentic AI Threats & Mitigations (`T1–T15` / `ASI01–ASI10`) and the NIST AI RMF Agentic Profile / AI Agent Standards Initiative.
- Strengthened independent review (`review` skill and `templates/QUALITY_STRATEGY.md`) with read-only posture, bounded handoff inputs, shared-instruction drift checks, and non-self-approval rules for `production` and `high-assurance` profiles.

### Platform support & evidence boundaries
- Added platform setup guides and compatibility matrix (`platforms/COMPATIBILITY_MATRIX.md`) separating `runtime-tested` evidence (`grok 1.0.112` Terminal UI and Antigravity App instructions/skills) from `source-verified` surfaces (`agy` CLI and Grok Agents Window).
- Documented Grok Terminal UI (`1.0.112+`) native `.agents/skills/` discovery, unified folder-trust gating (`AGENTS.md`, skills, hooks, MCP/LSP), fail-open hook defaults unless `"failClosed": true`, Auto-review classifier boundaries, and Antigravity MCP configuration paths.
- Added upstream extension register (`docs/UPSTREAM_TOOLS.md`) recording observed upstream commit SHAs and review requirements for optional frontend skills and the Open Skills CLI.

### Hardened validation, sync, packaging & CI
- Added standard-library Python validator (`scripts/validate_kit.py`), skill mirror sync (`scripts/sync_skills.py`), and byte-reproducible, CRC-checked release archive builder (`scripts/build_release.py`).
- Hardened all scripts against symlinks, unprivileged Windows NTFS directory junctions (`os.path.isjunction`), and repository-root escapes.
- Implemented strict Agent Skills YAML frontmatter parsing (including block scalars, duplicate-key rejection, field allowlist, and `allowed-tools` guardrails), recursive nested/duplicate skill checks, hook command-path existence checks, permission `Action(target)` syntax validation, Markdown table column-consistency checks, local Markdown link and image checks, and full 40-character SHA GitHub Actions pin checks across workflows and composite actions.
- Added 25 unit and adversarial regression tests (`tests/test_validate_kit.py`) and cross-platform GitHub Actions CI (`ubuntu-latest` and `windows-latest`) with full-SHA pinned actions and Dependabot updates.
- Added `LICENSE` (MIT), `SECURITY.md`, and `.github/CODEOWNERS` template.
