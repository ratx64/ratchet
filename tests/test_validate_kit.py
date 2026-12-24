import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_kit  # noqa: E402
import sync_skills  # noqa: E402
import build_release  # noqa: E402


def _make_dir_link_or_junction(link_path: Path, target_dir: Path) -> str:
    """Create a directory symlink on POSIX or an unprivileged NTFS junction on Windows."""
    if os.name == "nt":
        proc = subprocess.run(
            ["cmd", "/c", "mklink", "/J", str(link_path), str(target_dir)],
            capture_output=True,
            text=True,
        )
        if proc.returncode != 0:
            raise OSError(f"mklink /J failed: {proc.stdout} {proc.stderr}")
        return "junction"
    link_path.symlink_to(target_dir, target_is_directory=True)
    return "symlink"


def _remove_dir_link(link_path: Path) -> None:
    if os.name == "nt" and hasattr(os.path, "isjunction") and os.path.isjunction(link_path):
        os.rmdir(link_path)
    elif link_path.is_symlink():
        link_path.unlink()


class FrontmatterTests(unittest.TestCase):
    def test_parses_name_and_description(self):
        metadata = validate_kit.parse_frontmatter(
            "---\nname: sample-skill\ndescription: A sample skill.\n---\n# Body\n"
        )
        self.assertEqual(metadata["name"], "sample-skill")
        self.assertEqual(metadata["description"], "A sample skill.")

    def test_parses_folded_block_scalar_length(self):
        long_desc = f"---\nname: sample-skill\ndescription: >-\n  {'A' * 600}\n  {'B' * 600}\n---\n# Body\n"
        metadata = validate_kit.parse_frontmatter(long_desc)
        self.assertEqual(len(metadata["description"]), 1201)

    def test_parses_empty_folded_block_scalar_as_empty_string(self):
        metadata = validate_kit.parse_frontmatter("---\nname: sample-skill\ndescription: >-\n---\n# Body\n")
        self.assertEqual(metadata["description"], "")

    def test_rejects_duplicate_keys(self):
        with self.assertRaises(ValueError):
            validate_kit.parse_frontmatter("---\nname: a\nname: b\ndescription: x\n---\n")

    def test_rejects_missing_frontmatter(self):
        with self.assertRaises(ValueError):
            validate_kit.parse_frontmatter("# No frontmatter\n")

    def test_rejects_unclosed_frontmatter(self):
        with self.assertRaises(ValueError):
            validate_kit.parse_frontmatter("---\nname: sample\n")


class LinkAndTableTests(unittest.TestCase):
    def test_detects_broken_local_link_and_image_link(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            docs = root / "docs"
            docs.mkdir()
            (root / "present.md").write_text("# Exists\n", encoding="utf-8")
            (docs / "README.md").write_text(
                "[ok](../present.md) [broken](missing.md) ![diagram](missing.png) [external](https://example.com)\n"
                "```markdown\n[ignored](does-not-exist.md)\n```\n",
                encoding="utf-8",
            )
            errors = []
            with patch.object(validate_kit, "ROOT", root):
                checked = validate_kit.validate_local_markdown_links(errors)
            self.assertEqual(checked, 3)
            self.assertEqual(len(errors), 2)
            self.assertTrue(any("missing.md" in e for e in errors))
            self.assertTrue(any("missing.png" in e for e in errors))

    def test_detects_markdown_table_column_mismatch(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "matrix.md").write_text(
                "| A | B | C |\n|---|---|---|\n| 1 | 2 | 3 |\n| 1 | 2 |\n",
                encoding="utf-8",
            )
            errors = []
            with patch.object(validate_kit, "ROOT", root):
                tables = validate_kit.validate_markdown_tables(errors)
            self.assertEqual(tables, 1)
            self.assertEqual(len(errors), 1)
            self.assertIn("expected 3, got 2", errors[0])


class HooksAndPermissionsTests(unittest.TestCase):
    def test_detects_nonexistent_hook_command_and_malformed_permissions(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / ".agents").mkdir()
            (root / ".agents/hooks.json").write_text(
                json.dumps({"guard": {"PreToolUse": [{"matcher": "run_command", "hooks": [{"type": "command", "command": "./scripts/missing.sh"}]}]}}),
                encoding="utf-8",
            )
            (root / ".grok/hooks").mkdir(parents=True)
            (root / ".grok/hooks/deny.json").write_text(
                json.dumps({"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "python ./scripts/no_such.py"}]}]}}),
                encoding="utf-8",
            )
            (root / ".claude").mkdir()
            (root / ".claude/settings.json").write_text(
                json.dumps({"permissions": {"deny": ["Bash(rm -rf *)", "BadRule((unclosed"]}}),
                encoding="utf-8",
            )
            (root / ".grok/config.toml").write_text('[permission]\ndeny = ["Bash(unclosed"]\n', encoding="utf-8")
            (root / ".cursor").mkdir()
            (root / ".cursor/hooks.json").write_text(
                json.dumps({"version": 1, "hooks": {"beforeShellExecution": [{"command": "./scripts/missing_cursor_hook.sh"}]}}),
                encoding="utf-8",
            )
            (root / ".mcp.json").write_text(json.dumps({"mcpServers": {"bad": {}}}), encoding="utf-8")
            (root / ".cursor/mcp.json").write_text(json.dumps({"notMcp": {}}), encoding="utf-8")
            errors = []
            with patch.object(validate_kit, "ROOT", root):
                validate_kit.validate_hooks_and_permissions(errors)
            self.assertTrue(any("missing.sh" in e for e in errors))
            self.assertTrue(any("no_such.py" in e for e in errors))
            self.assertTrue(any("missing_cursor_hook.sh" in e for e in errors))
            self.assertTrue(any("BadRule((unclosed" in e for e in errors))
            self.assertTrue(any("Bash(unclosed" in e for e in errors))
            self.assertTrue(any("invalid MCP server entry 'bad'" in e for e in errors))
            self.assertTrue(any("mcpServers" in e for e in errors))

    def test_accepts_existing_hook_script_and_valid_permission_rules(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "scripts").mkdir()
            (root / "scripts/guard.py").write_text("print('{}')\n", encoding="utf-8")
            (root / ".grok/hooks").mkdir(parents=True)
            (root / ".grok/hooks/deny.json").write_text(
                json.dumps({"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "python scripts/guard.py"}]}]}}),
                encoding="utf-8",
            )
            (root / ".grok/config.toml").write_text('[permission]\ndeny = ["Bash(rm -rf *)"]\n', encoding="utf-8")
            (root / ".mcp.json").write_text(json.dumps({"mcpServers": {"ok": {"command": "python", "args": ["-c", "pass"]}}}), encoding="utf-8")
            (root / ".cursor").mkdir()
            (root / ".cursor/mcp.json").write_text(json.dumps({"mcpServers": {"remote": {"url": "https://example.com/mcp"}}}), encoding="utf-8")
            errors = []
            with patch.object(validate_kit, "ROOT", root):
                validate_kit.validate_hooks_and_permissions(errors)
            self.assertEqual(errors, [])

    def test_claude_md_must_be_agents_md_pointer(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "VERSION").write_text("1.1.0\n", encoding="utf-8")
            (root / "README.md").write_text("# Ratchet v1.1.0\n", encoding="utf-8")
            (root / "CLAUDE.md").write_text("# Duplicated contract\n", encoding="utf-8")
            errors = []
            with patch.object(validate_kit, "ROOT", root):
                validate_kit.validate_layout(errors)
            self.assertTrue(any("CLAUDE.md" in e for e in errors))
            (root / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
            errors = []
            with patch.object(validate_kit, "ROOT", root):
                validate_kit.validate_layout(errors)
            self.assertEqual(errors, [])


class SyncTests(unittest.TestCase):
    def test_sync_updates_mirrors_and_preserves_unmanaged_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / ".agents/skills/sample/SKILL.md"
            source.parent.mkdir(parents=True)
            source.write_text("---\nname: sample\ndescription: test\n---\n", encoding="utf-8")
            unmanaged = root / ".grok/skills/third-party/SKILL.md"
            unmanaged.parent.mkdir(parents=True)
            unmanaged.write_text("third party", encoding="utf-8")
            with patch.object(sync_skills, "ROOT", root), patch.object(sync_skills, "SOURCE", root / ".agents/skills"), patch.object(sync_skills, "TARGETS", [Path(".grok/skills")]), patch.object(sync_skills, "MANIFEST", root / ".skill-mirror-manifest.json"):
                inventory = sync_skills.canonical_inventory()
                sync_skills.sync(inventory)
                self.assertEqual(sync_skills.check_sync(inventory), [])
                self.assertTrue(unmanaged.is_file())
                source.write_text("changed", encoding="utf-8")
                self.assertTrue(sync_skills.check_sync(sync_skills.canonical_inventory()))

    def test_manifest_rejects_parent_traversal(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            manifest = root / ".skill-mirror-manifest.json"
            manifest.write_text('{"version":1,"managed_paths":["../outside/SKILL.md"]}', encoding="utf-8")
            with patch.object(sync_skills, "ROOT", root), patch.object(sync_skills, "MANIFEST", manifest):
                with self.assertRaises(ValueError):
                    sync_skills.read_manifest()

    def test_sync_refuses_symlinked_or_junctioned_mirror_root(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            base = Path(temp_dir)
            root = base / "kit"
            outside = base / "outside"
            outside.mkdir()
            source = root / ".agents/skills/sample/SKILL.md"
            source.parent.mkdir(parents=True)
            source.write_text("content", encoding="utf-8")
            link = root / ".grok"
            _make_dir_link_or_junction(link, outside)
            try:
                with patch.object(sync_skills, "ROOT", root), patch.object(sync_skills, "SOURCE", root / ".agents/skills"), patch.object(sync_skills, "TARGETS", [Path(".grok/skills")]), patch.object(sync_skills, "MANIFEST", root / ".skill-mirror-manifest.json"):
                    with self.assertRaises(ValueError):
                        sync_skills.sync(sync_skills.canonical_inventory())
            finally:
                _remove_dir_link(link)

    def test_sync_removes_only_stale_managed_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / ".agents/skills/sample/SKILL.md"
            source.parent.mkdir(parents=True)
            source.write_text("content", encoding="utf-8")
            target = root / ".grok/skills/sample/SKILL.md"
            unrelated = root / ".grok/skills/external/SKILL.md"
            target.parent.mkdir(parents=True)
            unrelated.parent.mkdir(parents=True)
            target.write_text("old", encoding="utf-8")
            unrelated.write_text("keep", encoding="utf-8")
            with patch.object(sync_skills, "ROOT", root), patch.object(sync_skills, "SOURCE", root / ".agents/skills"), patch.object(sync_skills, "TARGETS", [Path(".grok/skills")]), patch.object(sync_skills, "MANIFEST", root / ".skill-mirror-manifest.json"):
                sync_skills.MANIFEST.write_text('{"version":1,"managed_paths":["sample/SKILL.md","removed/SKILL.md"]}', encoding="utf-8")
                (root / ".grok/skills/removed").mkdir()
                (root / ".grok/skills/removed/SKILL.md").write_text("old", encoding="utf-8")
                new_inventory = sync_skills.canonical_inventory()
                sync_skills.sync(new_inventory)
                self.assertFalse((root / ".grok/skills/removed/SKILL.md").exists())
                self.assertTrue(unrelated.is_file())


class ActionPinTests(unittest.TestCase):
    def test_rejects_short_sha(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            workflow_dir = root / ".github/workflows"
            workflow_dir.mkdir(parents=True)
            (workflow_dir / "ci.yml").write_text("steps:\n  - uses: actions/checkout@v4\n", encoding="utf-8")
            errors = []
            with patch.object(validate_kit, "ROOT", root):
                validate_kit.validate_ci_pins(errors)
            self.assertTrue(any("full 40-character SHA" in error for error in errors))

    def test_rejects_unpinned_composite_action(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            act_dir = root / ".github/actions/helper"
            act_dir.mkdir(parents=True)
            (act_dir / "action.yml").write_text("runs:\n  steps:\n    - uses: 'actions/checkout@v4'\n", encoding="utf-8")
            errors = []
            with patch.object(validate_kit, "ROOT", root):
                validate_kit.validate_ci_pins(errors)
            self.assertTrue(any("full 40-character SHA" in error for error in errors))

    def test_accepts_full_sha_on_separate_uses_line(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            workflow_dir = root / ".github/workflows"
            workflow_dir.mkdir(parents=True)
            (workflow_dir / "ci.yml").write_text(
                "steps:\n  - name: Checkout\n    uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1\n",
                encoding="utf-8",
            )
            errors = []
            with patch.object(validate_kit, "ROOT", root):
                count = validate_kit.validate_ci_pins(errors)
            self.assertEqual(count, 1)
            self.assertEqual(errors, [])

    def test_current_kit_workflow_has_two_full_sha_pins(self):
        errors = []
        count = validate_kit.validate_ci_pins(errors)
        self.assertEqual(count, 2)
        self.assertEqual(errors, [])


class SkillInventoryTests(unittest.TestCase):
    def _write_required_skills(self, root: Path, extra: set[str] | None = None) -> None:
        skills_root = root / ".agents/skills"
        for name in validate_kit.EXPECTED_SKILLS | (extra or set()):
            skill_dir = skills_root / name
            skill_dir.mkdir(parents=True, exist_ok=True)
            (skill_dir / "SKILL.md").write_text(
                f"---\nname: {name}\ndescription: Skill description.\n---\n",
                encoding="utf-8",
            )

    def test_external_skills_are_allowed_alongside_required_kit_skills(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self._write_required_skills(root, {"external-audit"})
            errors = []
            with patch.object(validate_kit, "ROOT", root):
                checked = validate_kit.validate_skills(errors)
            self.assertEqual(checked, len(validate_kit.EXPECTED_SKILLS) + 1)
            self.assertEqual(errors, [])

    def test_rejects_nested_skill_and_cross_root_duplicate_and_unknown_fields(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self._write_required_skills(root)
            nested = root / ".agents/skills/verify/nested-dup/SKILL.md"
            nested.parent.mkdir(parents=True)
            nested.write_text("---\nname: nested-dup\ndescription: Hidden nested skill.\n---\n", encoding="utf-8")
            dup = root / ".cursor/skills/verify/SKILL.md"
            dup.parent.mkdir(parents=True)
            dup.write_text("---\nname: verify\ndescription: Conflicting duplicate.\n---\n", encoding="utf-8")
            (root / ".agents/skills/verify/SKILL.md").write_text(
                "---\nname: verify\ndescription: Valid.\nunknown_key: bad\nallowed-tools: Bash(*)\n---\n",
                encoding="utf-8",
            )
            errors = []
            with patch.object(validate_kit, "ROOT", root):
                validate_kit.validate_skills(errors)
            self.assertTrue(any("nested SKILL.md" in e for e in errors))
            self.assertTrue(any("conflicts with canonical" in e for e in errors))
            self.assertTrue(any("unknown frontmatter field" in e for e in errors))
            self.assertTrue(any("allowed-tools" in e for e in errors))

    def test_rejects_folded_overlong_and_empty_folded_descriptions(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            self._write_required_skills(root)
            (root / ".agents/skills/verify/SKILL.md").write_text(
                f"---\nname: verify\ndescription: >-\n  {'A' * 600}\n  {'B' * 600}\n---\n",
                encoding="utf-8",
            )
            (root / ".agents/skills/review/SKILL.md").write_text(
                "---\nname: review\ndescription: >-\n---\n",
                encoding="utf-8",
            )
            errors = []
            with patch.object(validate_kit, "ROOT", root):
                validate_kit.validate_skills(errors)
            self.assertTrue(any("exceeds 1024 characters" in e for e in errors))
            self.assertTrue(any("description is required" in e for e in errors))


class ReleaseTests(unittest.TestCase):
    def test_archive_has_single_clean_top_level_and_valid_crc(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            destination = Path(temp_dir) / "kit.zip"
            with patch.object(build_release, "ROOT", ROOT):
                build_release.build_archive(destination)
                self.assertEqual(build_release.validate_archive(destination), [])
                with zipfile.ZipFile(destination) as archive:
                    names = archive.namelist()
                    self.assertTrue(any(name == "ratchet-v1.1.0/README.md" for name in names))
                    self.assertFalse(any("/ratchet/" in name or "/project-start-kit/" in name for name in names))
                    self.assertIsNone(archive.testzip())

    def test_archive_output_inside_source_tree_is_rejected(self):
        destination = ROOT / "unsafe-output.zip"
        with patch.object(build_release, "ROOT", ROOT):
            with self.assertRaises(ValueError):
                build_release.build_archive(destination)

    def test_archive_and_validator_reject_junction_or_symlink_escape(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            base = Path(temp_dir)
            kit = base / "kit"
            outside = base / "outside"
            outside.mkdir()
            (outside / "secret.txt").write_text("SECRET\n", encoding="utf-8")
            (kit / "docs").mkdir(parents=True)
            (kit / "VERSION").write_text("1.0.0\n", encoding="utf-8")
            (kit / "README.md").write_text("# Kit v1.0.0\n", encoding="utf-8")
            escape = kit / "docs/escape_link"
            _make_dir_link_or_junction(escape, outside)
            try:
                errors = []
                with patch.object(validate_kit, "ROOT", kit):
                    validate_kit.validate_tree_safety(errors)
                self.assertTrue(any("symlink or junction" in e for e in errors))
                with patch.object(build_release, "ROOT", kit):
                    with self.assertRaises(ValueError):
                        build_release.build_archive(base / "out.zip")
            finally:
                _remove_dir_link(escape)

    def test_archive_is_byte_reproducible(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            first = Path(temp_dir) / "first.zip"
            second = Path(temp_dir) / "second.zip"
            with patch.object(build_release, "ROOT", ROOT):
                build_release.build_archive(first)
                build_release.build_archive(second)
            self.assertEqual(hashlib.sha256(first.read_bytes()).digest(), hashlib.sha256(second.read_bytes()).digest())


if __name__ == "__main__":
    unittest.main()
