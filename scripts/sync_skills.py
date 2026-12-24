#!/usr/bin/env python3
"""Sync canonical .agents/skills to platform compatibility mirrors.

Only paths recorded in the manifest are considered kit-managed. Stale managed
files are removed; unrelated third-party skills in mirror directories remain.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / ".agents" / "skills"
TARGETS = [Path(".grok/skills"), Path(".claude/skills")]
MANIFEST = ROOT / ".skill-mirror-manifest.json"


def _is_link_or_junction(path: Path) -> bool:
    return path.is_symlink() or (hasattr(os.path, "isjunction") and os.path.isjunction(path))


def canonical_inventory() -> dict[str, bytes]:
    if _is_link_or_junction(SOURCE):
        raise ValueError(f"canonical skill root must not be a symlink or junction: {SOURCE}")
    if not SOURCE.is_dir():
        raise FileNotFoundError(f"canonical skill directory not found: {SOURCE}")
    inventory: dict[str, bytes] = {}
    source_root = SOURCE.resolve()
    for path in sorted(SOURCE.rglob("*")):
        if _is_link_or_junction(path):
            raise ValueError(f"symlinks and junctions are not allowed in canonical skills: {path.relative_to(ROOT)}")
        try:
            path.resolve().relative_to(source_root)
        except ValueError as exc:
            raise ValueError(f"canonical skill path escapes source root: {path}") from exc
        if path.is_file():
            relative = path.relative_to(SOURCE).as_posix()
            if ".." in Path(relative).parts:
                raise ValueError(f"unsafe canonical skill path: {relative}")
            inventory[relative] = path.read_bytes()
    if not inventory:
        raise ValueError("no canonical skill files found")
    for skill_dir in (p for p in SOURCE.iterdir() if p.is_dir()):
        if not (skill_dir / "SKILL.md").is_file():
            raise ValueError(f"skill directory has no SKILL.md: {skill_dir.name}")
    return inventory


def read_manifest() -> set[str]:
    if _is_link_or_junction(MANIFEST):
        raise ValueError(f"manifest must not be a symlink or junction: {MANIFEST.name}")
    if not MANIFEST.is_file():
        return set()
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("version") != 1 or not isinstance(data.get("managed_paths"), list):
        raise ValueError(f"unsupported or invalid manifest: {MANIFEST.name}")
    managed: set[str] = set()
    for item in data["managed_paths"]:
        if not isinstance(item, str) or not item or Path(item).is_absolute() or ".." in Path(item).parts:
            raise ValueError(f"unsafe managed path in {MANIFEST.name}: {item!r}")
        managed.add(Path(item).as_posix())
    return managed


def _safe_target(target: Path) -> bool:
    try:
        target.resolve(strict=False).relative_to(ROOT.resolve())
    except ValueError:
        return False
    current = target
    while current != ROOT and current != current.parent:
        if _is_link_or_junction(current):
            return False
        current = current.parent
    return True


def check_sync(inventory: dict[str, bytes]) -> list[str]:
    errors: list[str] = []
    try:
        previous = read_manifest()
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        return [f"invalid skill mirror manifest: {exc}"]
    expected = set(inventory)
    if not MANIFEST.is_file():
        errors.append("missing .skill-mirror-manifest.json; run scripts/sync_skills.py")
    elif previous != expected:
        errors.append("skill mirror manifest is stale; run scripts/sync_skills.py")
    for target_root in TARGETS:
        for relative, content in inventory.items():
            target = ROOT / target_root / relative
            if not _safe_target(target):
                errors.append(f"unsafe, symlinked, or junctioned mirror path: {target.relative_to(ROOT)}")
                continue
            if not target.is_file():
                errors.append(f"missing mirror file: {target.relative_to(ROOT)}")
            elif target.read_bytes() != content:
                errors.append(f"stale mirror file: {target.relative_to(ROOT)}")
        for relative in previous - expected:
            stale = ROOT / target_root / relative
            if not _safe_target(stale):
                errors.append(f"unsafe, symlinked, or junctioned obsolete mirror path: {stale.relative_to(ROOT)}")
            elif stale.exists():
                errors.append(f"obsolete managed mirror file remains: {stale.relative_to(ROOT)}")
    return errors


def sync(inventory: dict[str, bytes]) -> None:
    previous = read_manifest()
    expected = set(inventory)
    for target_root in TARGETS:
        target_base = ROOT / target_root
        if not _safe_target(target_base):
            raise ValueError(f"refusing to write unsafe, symlinked, or junctioned mirror directory: {target_base.relative_to(ROOT)}")
        target_base.mkdir(parents=True, exist_ok=True)
        for relative in previous - expected:
            stale = target_base / relative
            if not _safe_target(stale):
                raise ValueError(f"refusing to remove unsafe, symlinked, or junctioned mirror path: {stale.relative_to(ROOT)}")
            if stale.is_file():
                stale.unlink()
                print(f"Removed obsolete managed file: {stale.relative_to(ROOT)}")
                parent = stale.parent
                while parent != target_base and parent.exists():
                    try:
                        parent.rmdir()
                    except OSError:
                        break
                    parent = parent.parent
        for relative, content in inventory.items():
            target = target_base / relative
            if not _safe_target(target):
                raise ValueError(f"refusing to write unsafe, symlinked, or junctioned mirror path: {target.relative_to(ROOT)}")
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(content)
    MANIFEST.write_text(
        json.dumps({
            "version": 1,
            "canonical_root": ".agents/skills",
            "mirrors": [p.as_posix() for p in TARGETS],
            "managed_paths": sorted(expected),
        }, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if mirrors are missing or stale")
    args = parser.parse_args()
    try:
        inventory = canonical_inventory()
        if args.check:
            errors = check_sync(inventory)
            if errors:
                for error in errors:
                    print(f"ERROR: {error}", file=sys.stderr)
                return 1
            print(f"OK: {len(inventory)} canonical skill file(s) match all managed mirrors.")
            return 0
        sync(inventory)
        errors = check_sync(inventory)
        if errors:
            for error in errors:
                print(f"ERROR: {error}", file=sys.stderr)
            return 1
        print(f"Synced {len(inventory)} canonical skill file(s) to {len(TARGETS)} mirror(s).")
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
