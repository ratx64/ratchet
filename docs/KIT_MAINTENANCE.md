# Maintaining Ratchet

This document governs changes to the starter kit itself. It is separate from `docs/MAINTENANCE.md`, which governs maintenance tasks in projects created with the kit.

## Principles

- Treat platform compatibility as a tested claim, not a folder-name guess.
- Prefer vendor documentation and upstream source over secondary summaries.
- Separate documented behavior, local structural tests and live runtime evidence.
- Pin automation dependencies by immutable commit SHA where the platform supports it.
- Keep one canonical copy of kit-owned skills and generate mirrors; never hand-edit generated mirrors.
- Review optional upstream skills/plugins/MCP servers as software dependencies with permissions and supply-chain risk.
- Do not silently add permissions, hooks, telemetry, network calls or automatic destructive actions.
- Keep the always-on agent contract focused. Put procedures in skills and deterministic checks in scripts/CI.

## Supported surfaces

The maintained surfaces are listed in `platforms/COMPATIBILITY_MATRIX.md`:

- Google Antigravity App
- Google Antigravity CLI
- Grok Build Agents Window
- Grok Build Terminal UI
- Claude Code
- Cursor

A vendor may change one surface without changing the others. Record exact client version, OS, documentation URL and access date when a surface is reviewed. Do not copy hook schemas across surfaces.

## Update workflow

1. Inspect upstream changelogs and official documentation for each maintained surface.
2. Inspect source repositories for every upstream skill/plugin/tool used in the README or platform guides. Verify owner, repository, release/ref, license, manifest, scripts, permissions, external data flow and uninstall path.
3. Update `docs/UPSTREAM_TOOLS.md` with the resolved version/commit and review date for dependencies actually installed in the kit's test environment. Optional tools that are only recommended remain explicitly optional.
4. Update platform guides and `platforms/COMPATIBILITY_MATRIX.md` together. Mark claims as documentation-verified until an actual client smoke test is completed.
5. Update canonical kit skills only under `.agents/skills/`. Add or remove skills deliberately, update `scripts/validate_kit.py` and tests, then run `python scripts/sync_skills.py`.
6. Run from repository root:

   ```bash
   python scripts/sync_skills.py --check
   python -m unittest discover -s tests -v
   python scripts/validate_kit.py
   python scripts/build_release.py --check
   ```

7. For platform changes, run `prompts/PLATFORM_SMOKE_TEST.md` on each available surface. Record client version and evidence. If a surface cannot be accessed, leave it marked `runtime validation required`.
8. Review the diff for unexpected files, permissions, hooks, credentials, telemetry, network calls, stale paths and unrelated changes.
9. Update `VERSION`, `CHANGELOG.md` and the compatibility research date. Build the release archive and inspect its contents before publishing.

## Versioning

- **Patch:** typo, clarification or documentation-only correction that does not change file layout, behavior or requirements.
- **Minor:** additive, backward-compatible skills, templates, checks or workflows.
- **Major:** breaking directory, manifest, skill, project-instruction or workflow changes requiring migration.

Keep `VERSION`, the README heading, release archive name and changelog version aligned. The validator checks the first three where possible.

## Evidence levels

| Label | Meaning | Example |
|---|---|---|
| `source-verified` | Confirmed in current official vendor/upstream documentation or source | Skill discovery path is documented |
| `kit-tested` | Exercised by this repository's scripts/tests | Mirror synchronization passes |
| `runtime-tested` | Exercised in the actual client/surface with version recorded | Client lists and invokes `verify` |
| `project-tested` | Exercised against a real project/system | Browser journey or release rollback test passes |

Never promote an evidence label based on inference. A local validator cannot certify an agent runtime or an application.

## Release checklist

- [ ] All upstream URLs resolve to the intended project and owner.
- [ ] Third-party code and extensions have been reviewed at the exact installed ref.
- [ ] Platform matrix has a research date and evidence boundary.
- [ ] All kit-owned skills have valid frontmatter and synchronized mirrors.
- [ ] Additional user-installed skills remain allowed and are not overwritten or removed unexpectedly.
- [ ] JSON and local links validate.
- [ ] GitHub Actions use full-length commit SHAs.
- [ ] Unit tests pass.
- [ ] Kit validator passes.
- [ ] Archive is reproducible, path-safe, CRC-valid and contains only the intended release files.
- [ ] Platform smoke tests are recorded where real clients are available; unavailable surfaces remain unverified.
- [ ] Version and changelog are updated.
- [ ] Final diff and archive contents are reviewed by a person other than the implementer for material releases.

## Rollback

Keep the previous released archive and its checksum. If a release introduces incorrect platform paths, unsafe behavior or broken validation, publish a corrected version and mark the faulty version as superseded. Do not overwrite or silently replace a published artifact.
