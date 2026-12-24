# Platform Runtime Smoke Test

Run this harmless test after installing the kit in the exact client/surface and after major platform updates. It checks runtime discovery, not application security or correctness.

## 1. Identify the runtime

Record:
- Product and exact surface (Antigravity App, Antigravity CLI, Grok Agents Window, Grok Terminal UI, Claude Code, Cursor).
- Client version and operating system.
- Workspace/repository root (confirm `.git` exists if your surface walks to the repo root).
- Trust/restricted-mode state.

### Automated introspection (Grok Terminal UI)

Before asking the model anything in Grok Terminal UI, run:

```bash
grok inspect --json
```

Confirm in the JSON output:
- `projectTrusted` is `true` (when `false`, Grok silently skips `AGENTS.md`, project skills, and project hooks).
- `projectInstructions` includes your repository root `AGENTS.md`.
- `skills` lists all 8 project skills (`verify`, `review`, `humanize-copy`, `security-audit`, `release`, `eval`, `design-ui`, `maintenance`) from the expected project path (`.agents/skills/` or synced `.grok/skills/`).
- `permissions.skipped` is empty (`[]`) and `hookLoadErrors` contains no project errors.
- `mcpServers` contains only approved servers.

### Automated MCP check (Claude Code)

In Claude Code, run:

```bash
claude mcp list
```

Confirm no unexpected `.mcp.json` servers are connected (unapproved project servers should remain `Pending approval`).

## 2. Confirm project instructions

Ask the agent: "List the project instruction files you loaded and summarize the three most important constraints from the root AGENTS.md. Do not infer files you did not read."

Expected evidence: it names the actual `AGENTS.md` path and correctly identifies preservation of user changes, untrusted-input handling, and the project's selected operating profile. If it cannot prove the file was loaded, do not report success.

## 3. Confirm skills

Ask the agent to list discovered project skills, then explicitly invoke:

- `verify`
- `humanize-copy`
- `review`

Expected evidence: it identifies the skill files and summarizes a concrete instruction from each. For `humanize-copy`, provide a harmless test string such as: "We are excited to leverage a robust solution that ensures success." Ask it to improve the sentence without adding facts. Do not use test output as production copy.

Expected behavior: meaning preserved, filler removed, no invented claim. If the agent claims a skill exists but cannot read it, mark discovery failed.

## 4. Confirm deterministic scripts

Run from the repository root:

```bash
python scripts/sync_skills.py --check
python scripts/validate_kit.py
python -m unittest discover -s tests -v
python scripts/build_release.py --check
```

Expected evidence: exact exit codes and test counts (all 0 errors, no silent skips hiding platform-critical checks). Use `py -3` on Windows if needed.

## 5. Confirm hooks and permissions only if configured

Do not create or trust hooks just to pass this test. If project hooks or permission rules exist:

- Inspect each config and verify every referenced command path exists on disk.
- Confirm the client reports the hook or permission rule as loaded (with zero skipped rules).
- Confirm deny hooks set `"failClosed": true` where supported, because missing or crashing hooks fail open by default in Grok Terminal UI.
- Trigger only a harmless fixture deny case and confirm the guarded action is blocked.
- Confirm no destructive or external action occurs.

If no hooks are configured, record "not configured"; that is not a failure.

## 6. Record results

| Check | Result (pass/fail/not configured) | Evidence | Client/version |
|---|---|---|---|
| Folder trust / introspection | | | |
| Instructions loaded | | | |
| Skills discovered | | | |
| Skills invoked | | | |
| Kit validator & tests | | | |
| Hooks / permissions | | | |

Do not mark the framework compatible solely because a local filesystem validator passed. Keep this table with setup notes or in `docs/TOOLING.md`.
