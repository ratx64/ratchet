#!/usr/bin/env python3
"""Validate Ratchet using only the Python standard library."""
from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import sys
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover - Python <3.11 fallback
    tomllib = None  # type: ignore[assignment]

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "LICENSE", "SECURITY.md", "VERSION", "AGENTS.md", "CLAUDE.md", "PROJECT.md", "README.md", "CHANGELOG.md",
    "prompts/START_PROJECT.md", "prompts/START_TASK.md",
    "prompts/PROJECT_KICKOFF_PROMPT.md", "prompts/PLATFORM_SMOKE_TEST.md",
    "docs/README.md", "docs/OPERATING_PROFILES.md", "docs/UPSTREAM_TOOLS.md", "docs/KIT_MAINTENANCE.md",
    "platforms/README.md", "platforms/COMPATIBILITY_MATRIX.md",
    "platforms/google-antigravity/README.md", "platforms/grok-build/README.md",
    "platforms/claude-code/README.md", "platforms/cursor/README.md",
    "scripts/sync_skills.py", "scripts/build_release.py", "tests/test_validate_kit.py",
    "templates/AI_DATA_POLICY.md", "templates/AI_AGENT_THREAT_MODEL.md", "templates/SECURITY.md",
    "templates/QUALITY_STRATEGY.md", "templates/RELEASE.md", "templates/AI_EVALUATION.md",
    "templates/MAINTENANCE.md", "templates/UPSTREAM_TOOLS.md",
    ".github/workflows/validate-kit.yml", ".github/dependabot.yml",
]
EXPECTED_SKILLS = {
    "verify", "review", "humanize-copy", "security-audit", "release", "eval", "design-ui", "maintenance"
}
ALLOWED_FRONTMATTER_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
MIRROR_ROOTS = [Path(".grok/skills"), Path(".claude/skills")]
EXTRA_SKILL_ROOTS = [Path(".cursor/skills")]
EXCLUDED_PARTS = {".git", ".venv", "node_modules", "__pycache__", ".pytest_cache"}
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
ACTION_RE = re.compile(r"""^\s*(?:-\s*)?uses:\s*['"]?([^\s#'"]+)['"]?""", re.MULTILINE)
SHA_RE = re.compile(r"^[0-9a-f]{40}$")
SKILL_NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$")
PERM_ACTION_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_:*.-]*$")
INTERPRETERS = {"python", "python3", "py", "node", "bash", "sh", "zsh", "pwsh", "powershell"}


def _is_link_or_junction(path: Path) -> bool:
    return path.is_symlink() or (hasattr(os.path, "isjunction") and os.path.isjunction(path))


def _unquote_scalar(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1]
    return value


def parse_frontmatter(text: str) -> dict[str, object]:
    """Parse Agent Skills YAML frontmatter including block scalars and nested maps."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing opening YAML frontmatter delimiter")
    try:
        end = next(i for i, line in enumerate(lines[1:], 1) if line.strip() == "---")
    except StopIteration as exc:
        raise ValueError("missing closing YAML frontmatter delimiter") from exc

    fm_lines = lines[1:end]
    fields: dict[str, object] = {}
    i = 0
    while i < len(fm_lines):
        line = fm_lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        if line[:1].isspace():
            raise ValueError(f"unexpected indented frontmatter line: {line!r}")
        if ":" not in line:
            raise ValueError(f"unsupported frontmatter line: {line}")
        key, raw_rest = line.split(":", 1)
        key = key.strip()
        if not key:
            raise ValueError(f"empty frontmatter key on line: {line!r}")
        if key in fields:
            raise ValueError(f"duplicate frontmatter key: {key!r}")
        rest = raw_rest.strip()

        if rest in (">", ">-", ">+", "|", "|-", "|+"):
            block_lines: list[str] = []
            i += 1
            while i < len(fm_lines) and (fm_lines[i][:1].isspace() or not fm_lines[i].strip()):
                block_lines.append(fm_lines[i])
                i += 1
            non_empty = [bl for bl in block_lines if bl.strip()]
            if not non_empty:
                fields[key] = ""
                continue
            indent = min(len(bl) - len(bl.lstrip(" \t")) for bl in non_empty)
            stripped = [bl[indent:] if len(bl) >= indent else "" for bl in block_lines]
            if rest.startswith(">"):
                paragraphs: list[str] = []
                current: list[str] = []
                for s in stripped:
                    if not s.strip():
                        if current:
                            paragraphs.append(" ".join(current))
                            current = []
                    else:
                        current.append(s.strip())
                if current:
                    paragraphs.append(" ".join(current))
                fields[key] = "\n\n".join(paragraphs)
            else:
                fields[key] = "\n".join(stripped).rstrip("\n")
            continue

        if rest == "":
            nested_lines: list[str] = []
            i += 1
            while i < len(fm_lines) and (fm_lines[i][:1].isspace() or not fm_lines[i].strip()):
                if fm_lines[i].strip() and not fm_lines[i].lstrip().startswith("#"):
                    nested_lines.append(fm_lines[i].strip())
                i += 1
            if not nested_lines:
                fields[key] = ""
            elif all(nl.startswith("- ") for nl in nested_lines):
                fields[key] = [_unquote_scalar(nl[2:].strip()) for nl in nested_lines]
            else:
                mapping: dict[str, str] = {}
                for nl in nested_lines:
                    if ":" not in nl:
                        raise ValueError(f"unsupported nested frontmatter line under {key!r}: {nl!r}")
                    nk, nv = nl.split(":", 1)
                    mapping[nk.strip()] = _unquote_scalar(nv.strip())
                fields[key] = mapping
            continue

        fields[key] = _unquote_scalar(rest)
        i += 1

    return fields


def validate_tree_safety(errors: list[str]) -> None:
    """Reject any symlink, Windows NTFS junction, or path escaping ROOT anywhere in the kit."""
    root_resolved = ROOT.resolve()
    for dirpath, dirnames, filenames in os.walk(ROOT, followlinks=False):
        current = Path(dirpath)
        rel_dir = current.relative_to(ROOT)
        if any(part in EXCLUDED_PARTS for part in rel_dir.parts):
            dirnames[:] = []
            continue
        kept_dirs: list[str] = []
        for dirname in sorted(dirnames):
            if dirname in EXCLUDED_PARTS:
                continue
            sub = current / dirname
            rel_sub = sub.relative_to(ROOT).as_posix()
            if _is_link_or_junction(sub):
                errors.append(f"symlink or junction not allowed in kit tree: {rel_sub}")
                continue
            try:
                sub.resolve().relative_to(root_resolved)
            except ValueError:
                errors.append(f"directory escapes kit root: {rel_sub}")
                continue
            kept_dirs.append(dirname)
        dirnames[:] = kept_dirs

        for filename in sorted(filenames):
            fpath = current / filename
            rel_file = fpath.relative_to(ROOT).as_posix()
            if _is_link_or_junction(fpath):
                errors.append(f"symlink or junction not allowed in kit tree: {rel_file}")
                continue
            try:
                fpath.resolve().relative_to(root_resolved)
            except ValueError:
                errors.append(f"file escapes kit root: {rel_file}")


def validate_required_files(errors: list[str]) -> None:
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            errors.append(f"required file missing: {relative}")


def _validate_skill_metadata(skill_file: Path, expected_dir_name: str, is_kit_owned: bool, errors: list[str]) -> None:
    rel = skill_file.relative_to(ROOT)
    try:
        metadata = parse_frontmatter(skill_file.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, ValueError) as exc:
        errors.append(f"{rel}: {exc}")
        return

    unknown = sorted(set(metadata) - ALLOWED_FRONTMATTER_FIELDS)
    if unknown:
        errors.append(f"{rel}: unknown frontmatter field(s): {unknown}")

    skill_name = metadata.get("name")
    if not isinstance(skill_name, str) or skill_name != expected_dir_name:
        errors.append(f"{rel}: name must match folder {expected_dir_name!r}")
    elif len(skill_name) > 64 or not SKILL_NAME_RE.fullmatch(skill_name):
        errors.append(f"{rel}: skill name must be 1-64 lowercase kebab-case characters")

    description = metadata.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append(f"{rel}: description is required")
    elif len(description) > 1024:
        errors.append(f"{rel}: description exceeds 1024 characters ({len(description)})")

    if "compatibility" in metadata:
        compat = metadata["compatibility"]
        if not isinstance(compat, str) or len(compat) > 500:
            errors.append(f"{rel}: compatibility must be a string <= 500 characters")

    if "allowed-tools" in metadata:
        allowed = metadata["allowed-tools"]
        if is_kit_owned:
            errors.append(f"{rel}: kit-owned skills must not declare allowed-tools grants")
        else:
            raw_tools = " ".join(allowed) if isinstance(allowed, list) else str(allowed)
            if "*" in raw_tools:
                errors.append(f"{rel}: wildcard allowed-tools grant is not allowed: {raw_tools!r}")


def validate_skills(errors: list[str]) -> int:
    canonical_root = ROOT / ".agents" / "skills"
    if _is_link_or_junction(canonical_root):
        errors.append("canonical skill directory .agents/skills must not be a symlink or junction")
        return 0
    if not canonical_root.is_dir():
        errors.append("missing canonical skill directory .agents/skills")
        return 0

    canonical_skills = sorted(p for p in canonical_root.iterdir() if p.is_dir())
    found = {p.name for p in canonical_skills}
    missing = EXPECTED_SKILLS - found
    if missing:
        errors.append(f"required kit skills missing: {sorted(missing)}")

    seen_lower: dict[str, str] = {}
    checked = 0
    for skill_dir in canonical_skills:
        low = skill_dir.name.lower()
        if low in seen_lower:
            errors.append(f"case-colliding duplicate skill directory: {skill_dir.name!r} vs {seen_lower[low]!r}")
        seen_lower[low] = skill_dir.name

        if _is_link_or_junction(skill_dir):
            errors.append(f"skill directory must not be a symlink or junction: {skill_dir.name}")
            continue
        try:
            skill_dir.resolve().relative_to(canonical_root.resolve())
        except ValueError:
            errors.append(f"skill directory escapes canonical root: {skill_dir.name}")
            continue

        skill_file = skill_dir / "SKILL.md"
        if _is_link_or_junction(skill_file):
            errors.append(f"skill file must not be a symlink or junction: {skill_file.relative_to(ROOT)}")
            continue
        if not skill_file.is_file():
            errors.append(f"{skill_file.relative_to(ROOT)} is missing")
            continue

        checked += 1
        _validate_skill_metadata(skill_file, skill_dir.name, skill_dir.name in EXPECTED_SKILLS, errors)

    # Reject nested SKILL.md files anywhere under .agents/skills/ (depth != 1)
    for skill_md in sorted(canonical_root.rglob("SKILL.md")):
        if _is_link_or_junction(skill_md):
            continue
        rel_parts = skill_md.relative_to(canonical_root).parts
        if len(rel_parts) != 2:
            errors.append(f"nested SKILL.md is not allowed (must sit one level below .agents/skills/): {skill_md.relative_to(ROOT)}")

    # Check mirror and extra skill roots (.grok/skills, .claude/skills, .cursor/skills) for nested or shadowing duplicates
    for alt_rel in MIRROR_ROOTS + EXTRA_SKILL_ROOTS:
        alt_root = ROOT / alt_rel
        if not alt_root.is_dir() or _is_link_or_junction(alt_root):
            continue
        for skill_md in sorted(alt_root.rglob("SKILL.md")):
            if _is_link_or_junction(skill_md):
                continue
            rel_parts = skill_md.relative_to(alt_root).parts
            if len(rel_parts) != 2:
                errors.append(f"nested SKILL.md is not allowed in {alt_rel.as_posix()}: {skill_md.relative_to(ROOT)}")
                continue
            skill_dir_name = rel_parts[0]
            if alt_rel in EXTRA_SKILL_ROOTS and skill_dir_name in found:
                errors.append(f"duplicate skill {skill_dir_name!r} in {alt_rel.as_posix()} conflicts with canonical .agents/skills/{skill_dir_name}")

    return checked


def validate_skill_mirrors(errors: list[str]) -> int:
    try:
        sys.path.insert(0, str(ROOT / "scripts"))
        import sync_skills  # pylint: disable=import-outside-toplevel
        inventory = sync_skills.canonical_inventory()
        mirror_errors = sync_skills.check_sync(inventory)
    except Exception as exc:  # validation should surface, not hide, malformed sync state
        errors.append(f"cannot validate skill mirrors: {exc}")
        return 0
    errors.extend(mirror_errors)
    return len(inventory)


def validate_json(errors: list[str]) -> int:
    checked = 0
    for path in ROOT.rglob("*.json"):
        if any(part in EXCLUDED_PARTS for part in path.parts):
            continue
        if _is_link_or_junction(path):
            continue
        checked += 1
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            errors.append(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")
    return checked


def _validate_permission_rule(rule: object, source_label: str, errors: list[str]) -> None:
    if not isinstance(rule, str) or not rule.strip():
        errors.append(f"malformed permission rule in {source_label}: must be a non-empty string")
        return
    text = rule.strip()
    if "(" not in text and ")" not in text:
        if not PERM_ACTION_RE.fullmatch(text):
            errors.append(f"malformed permission rule in {source_label}: {rule!r}")
        return
    open_idx = text.find("(")
    if open_idx <= 0 or not text.endswith(")"):
        errors.append(f"malformed permission rule syntax in {source_label}: {rule!r}")
        return
    action = text[:open_idx]
    target = text[open_idx + 1:-1]
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.-]*", action) or not target.strip():
        errors.append(f"malformed permission rule action/target in {source_label}: {rule!r}")
        return
    depth = 0
    for ch in target:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth < 0:
                errors.append(f"unbalanced parentheses in permission rule in {source_label}: {rule!r}")
                return
    if depth != 0:
        errors.append(f"unbalanced parentheses in permission rule in {source_label}: {rule!r}")


def _check_hook_command(command: object, hook_file: Path, errors: list[str]) -> None:
    rel = hook_file.relative_to(ROOT).as_posix()
    if not isinstance(command, str) or not command.strip():
        errors.append(f"hook command must be a non-empty string in {rel}")
        return
    try:
        tokens = shlex.split(command, posix=True)
    except ValueError:
        tokens = command.strip().split()
    if not tokens:
        errors.append(f"empty hook command in {rel}")
        return

    candidates: list[str] = []
    first = tokens[0]
    if first.startswith(("./", "../", "/", "\\")) or "/" in first or "\\" in first:
        candidates.append(first)
    elif Path(first).stem.lower() in INTERPRETERS:
        idx = 1
        while idx < len(tokens) and tokens[idx].startswith("-"):
            if tokens[idx] in ("-c", "-e", "-m", "-Command"):
                idx = len(tokens)
                break
            idx += 1
        if idx < len(tokens):
            arg = tokens[idx]
            if arg.startswith(("./", "../", "/", "\\")) or "/" in arg or "\\" in arg or arg.endswith((".py", ".sh", ".js", ".mjs", ".ps1")):
                candidates.append(arg)

    root_resolved = ROOT.resolve()
    for cand in candidates:
        if cand.startswith(("$", "%", "~")):
            continue
        p = Path(cand)
        if p.is_absolute():
            resolved = p.resolve()
            if not resolved.exists():
                errors.append(f"hook command path does not exist in {rel}: {cand!r}")
            continue
        # Resolve relative to repo root or hook file directory
        found_path = None
        for base in (ROOT, hook_file.parent):
            candidate_path = (base / p).resolve()
            try:
                candidate_path.relative_to(root_resolved)
            except ValueError:
                continue
            if candidate_path.exists():
                found_path = candidate_path
                break
        if found_path is None:
            errors.append(f"hook command path does not exist within kit root in {rel}: {cand!r}")


def _extract_hook_commands(obj: object, out: list[object]) -> None:
    if isinstance(obj, dict):
        if "command" in obj:
            out.append(obj["command"])
        for val in obj.values():
            _extract_hook_commands(val, out)
    elif isinstance(obj, list):
        for item in obj:
            _extract_hook_commands(item, out)


def validate_hooks_and_permissions(errors: list[str]) -> int:
    """Validate any configured hook files and permission rules in JSON or TOML."""
    checked = 0
    hook_files: list[Path] = []
    for candidate in (ROOT / ".agents" / "hooks.json", ROOT / ".cursor" / "hooks.json"):
        if candidate.is_file() and not _is_link_or_junction(candidate):
            hook_files.append(candidate)
    grok_hooks_dir = ROOT / ".grok" / "hooks"
    if grok_hooks_dir.is_dir() and not _is_link_or_junction(grok_hooks_dir):
        hook_files.extend(sorted(p for p in grok_hooks_dir.glob("*.json") if p.is_file() and not _is_link_or_junction(p)))

    for hfile in hook_files:
        checked += 1
        try:
            data = json.loads(hfile.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            continue  # JSON syntax errors already reported by validate_json
        if not isinstance(data, dict):
            errors.append(f"hook file must contain a JSON object: {hfile.relative_to(ROOT).as_posix()}")
            continue
        commands: list[object] = []
        _extract_hook_commands(data, commands)
        for cmd in commands:
            _check_hook_command(cmd, hfile, errors)

    # Claude / Grok JSON settings files
    for srel in (Path(".claude/settings.json"), Path(".claude/settings.local.json"), Path(".grok/settings.json")):
        sfile = ROOT / srel
        if not sfile.is_file() or _is_link_or_junction(sfile):
            continue
        checked += 1
        try:
            data = json.loads(sfile.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            continue
        if not isinstance(data, dict):
            errors.append(f"settings file must contain a JSON object: {srel.as_posix()}")
            continue
        perms = data.get("permissions")
        if isinstance(perms, dict):
            for bucket in ("allow", "ask", "deny"):
                rules = perms.get(bucket)
                if rules is None:
                    continue
                if not isinstance(rules, list):
                    errors.append(f"permissions.{bucket} must be a list in {srel.as_posix()}")
                    continue
                for rule in rules:
                    _validate_permission_rule(rule, f"{srel.as_posix()} permissions.{bucket}", errors)
        if "hooks" in data:
            commands = []
            _extract_hook_commands(data["hooks"], commands)
            for cmd in commands:
                _check_hook_command(cmd, sfile, errors)

    # Grok project config.toml
    grok_toml = ROOT / ".grok" / "config.toml"
    if grok_toml.is_file() and not _is_link_or_junction(grok_toml):
        checked += 1
        if tomllib is not None:
            try:
                toml_data = tomllib.loads(grok_toml.read_text(encoding="utf-8"))
            except (OSError, UnicodeDecodeError, ValueError) as exc:
                errors.append(f"invalid TOML in .grok/config.toml: {exc}")
                toml_data = None
            if isinstance(toml_data, dict):
                perm_tbl = toml_data.get("permission") or toml_data.get("permissions")
                if isinstance(perm_tbl, dict):
                    for bucket in ("allow", "ask", "deny"):
                        rules = perm_tbl.get(bucket)
                        if isinstance(rules, list):
                            for rule in rules:
                                _validate_permission_rule(rule, f".grok/config.toml [permission].{bucket}", errors)
                if "hooks" in toml_data:
                    commands = []
                    _extract_hook_commands(toml_data["hooks"], commands)
                    for cmd in commands:
                        _check_hook_command(cmd, grok_toml, errors)

    # Project MCP configs (.mcp.json for Claude Code / Grok, .cursor/mcp.json for Cursor / Grok)
    for mrel in (Path(".mcp.json"), Path(".cursor/mcp.json")):
        mfile = ROOT / mrel
        if not mfile.is_file() or _is_link_or_junction(mfile):
            continue
        checked += 1
        try:
            mdata = json.loads(mfile.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            continue
        if not isinstance(mdata, dict) or not isinstance(mdata.get("mcpServers"), dict):
            errors.append(f"MCP config must contain an object with 'mcpServers' map: {mrel.as_posix()}")
            continue
        for srv_name, srv_cfg in mdata["mcpServers"].items():
            if not isinstance(srv_cfg, dict) or not any(
                isinstance(srv_cfg.get(k), str) and srv_cfg.get(k).strip()
                for k in ("command", "url", "serverUrl")
            ):
                errors.append(f"invalid MCP server entry {srv_name!r} in {mrel.as_posix()}: expected command or url")
    return checked


def _split_table_cells(line: str) -> list[str]:
    stripped = line.strip()
    if stripped.startswith("|"):
        stripped = stripped[1:]
    if stripped.endswith("|") and not stripped.endswith("\\|"):
        stripped = stripped[:-1]
    return re.split(r"(?<!\\)\|", stripped)


def validate_markdown_tables(errors: list[str]) -> int:
    """Verify every Markdown pipe-table row has the same column count as its header."""
    tables_checked = 0
    for md in ROOT.rglob("*.md"):
        if any(part in EXCLUDED_PARTS for part in md.parts) or _is_link_or_junction(md):
            continue
        try:
            lines = md.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        in_fence = False
        i = 0
        while i < len(lines) - 1:
            stripped = lines[i].lstrip()
            if stripped.startswith(("```", "~~~")):
                in_fence = not in_fence
                i += 1
                continue
            if not in_fence and "|" in lines[i] and TABLE_SEP_RE.match(lines[i + 1]):
                header_cols = len(_split_table_cells(lines[i]))
                sep_cols = len(_split_table_cells(lines[i + 1]))
                tables_checked += 1
                if sep_cols != header_cols:
                    errors.append(
                        f"Markdown table column mismatch in {md.relative_to(ROOT).as_posix()}:{i + 2} "
                        f"(expected {header_cols}, got {sep_cols})"
                    )
                j = i + 2
                while j < len(lines) and lines[j].strip().startswith("|"):
                    row_cols = len(_split_table_cells(lines[j]))
                    if row_cols != header_cols:
                        errors.append(
                            f"Markdown table column mismatch in {md.relative_to(ROOT).as_posix()}:{j + 1} "
                            f"(expected {header_cols}, got {row_cols})"
                        )
                    j += 1
                i = j
                continue
            i += 1
    return tables_checked


def validate_local_markdown_links(errors: list[str]) -> int:
    checked = 0
    for md in ROOT.rglob("*.md"):
        if any(part in EXCLUDED_PARTS for part in md.parts) or _is_link_or_junction(md):
            continue
        try:
            lines = md.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError) as exc:
            errors.append(f"cannot read {md.relative_to(ROOT)}: {exc}")
            continue
        in_fence = False
        for line in lines:
            if line.lstrip().startswith(("```", "~~~")):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for match in LINK_RE.finditer(line):
                target = match.group(1).strip().split()[0].strip("<>")
                if not target or target.startswith(("https://", "http://", "mailto:", "#", "data:")):
                    continue
                target_path = target.split("#", 1)[0].split("?", 1)[0]
                if not target_path:
                    continue
                checked += 1
                resolved = (md.parent / target_path).resolve()
                try:
                    resolved.relative_to(ROOT.resolve())
                except ValueError:
                    errors.append(f"link escapes kit root in {md.relative_to(ROOT)}: {target}")
                    continue
                if not resolved.exists():
                    errors.append(f"broken local link in {md.relative_to(ROOT)}: {target}")
    return checked


def validate_ci_pins(errors: list[str]) -> int:
    workflow_files: list[Path] = []
    wf_dir = ROOT / ".github" / "workflows"
    if wf_dir.is_dir():
        workflow_files.extend(sorted(wf_dir.glob("*.yml")))
        workflow_files.extend(sorted(wf_dir.glob("*.yaml")))
    actions_dir = ROOT / ".github" / "actions"
    if actions_dir.is_dir():
        workflow_files.extend(sorted(actions_dir.rglob("*.yml")))
        workflow_files.extend(sorted(actions_dir.rglob("*.yaml")))

    checked = 0
    for workflow in workflow_files:
        if _is_link_or_junction(workflow):
            continue
        try:
            text = workflow.read_text(encoding="utf-8")
        except OSError as exc:
            errors.append(f"cannot read workflow {workflow.relative_to(ROOT)}: {exc}")
            continue
        for reference in ACTION_RE.findall(text):
            if reference.startswith(("./", "docker://")):
                continue
            checked += 1
            if "@" not in reference:
                errors.append(f"unpinned GitHub Action in {workflow.relative_to(ROOT)}: {reference}")
                continue
            owner_repo, ref = reference.rsplit("@", 1)
            if "/" not in owner_repo or not SHA_RE.fullmatch(ref):
                errors.append(f"GitHub Action must be pinned to a full 40-character SHA in {workflow.relative_to(ROOT)}: {reference}")
    return checked


def validate_layout(errors: list[str]) -> None:
    forbidden = [ROOT / "ratchet", ROOT / "project-start-kit", ROOT / "skills-src"]
    for path in forbidden:
        if path.exists():
            errors.append(f"unexpected legacy/empty path: {path.relative_to(ROOT)}")
    if not (ROOT / "VERSION").is_file():
        return
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        errors.append("VERSION must be semantic version MAJOR.MINOR.PATCH")
    if f"v{version}" not in (ROOT / "README.md").read_text(encoding="utf-8"):
        errors.append("README version does not match VERSION")
    claude_md = ROOT / "CLAUDE.md"
    if claude_md.is_file() and not _is_link_or_junction(claude_md):
        non_empty = [line.strip() for line in claude_md.read_text(encoding="utf-8").splitlines() if line.strip()]
        if non_empty != ["@AGENTS.md"]:
            errors.append("CLAUDE.md must contain only the '@AGENTS.md' pointer so instructions do not drift")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quiet", action="store_true", help="print only errors and final status")
    args = parser.parse_args()
    errors: list[str] = []
    validate_tree_safety(errors)
    validate_required_files(errors)
    validate_layout(errors)
    skills = validate_skills(errors)
    mirror_files = validate_skill_mirrors(errors)
    json_files = validate_json(errors)
    hook_perm_files = validate_hooks_and_permissions(errors)
    tables = validate_markdown_tables(errors)
    links = validate_local_markdown_links(errors)
    pinned_actions = validate_ci_pins(errors)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(
            f"FAILED: {len(errors)} issue(s); skills={skills}, mirror_files={mirror_files}, "
            f"JSON={json_files}, hook_perm_configs={hook_perm_files}, tables={tables}, "
            f"local_links={links}, action_refs={pinned_actions}"
        )
        return 1
    if not args.quiet:
        print(f"Canonical skills: {skills}; mirrored files checked: {mirror_files}")
        print(
            f"JSON files: {json_files}; hook/permission configs: {hook_perm_files}; "
            f"Markdown tables: {tables}; local Markdown links: {links}; pinned GitHub Actions: {pinned_actions}"
        )
    print("OK: Ratchet validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
