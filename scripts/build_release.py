#!/usr/bin/env python3
"""Build a clean, reproducible Ratchet ZIP archive."""
from __future__ import annotations

import argparse
import os
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXCLUDED_PARTS = {".git", ".venv", "node_modules", "__pycache__", ".pytest_cache"}
EXCLUDED_SUFFIXES = {".pyc", ".pyo", ".DS_Store"}
FIXED_ZIP_TIMESTAMP = (1980, 1, 1, 0, 0, 0)


def _is_link_or_junction(path: Path) -> bool:
    return path.is_symlink() or (hasattr(os.path, "isjunction") and os.path.isjunction(path))


def included_files() -> list[Path]:
    files: list[Path] = []
    root_resolved = ROOT.resolve()
    for dirpath, dirnames, filenames in os.walk(ROOT, followlinks=False):
        current_dir = Path(dirpath)
        rel_dir = current_dir.relative_to(ROOT)
        if any(part in EXCLUDED_PARTS for part in rel_dir.parts):
            dirnames[:] = []
            continue
        if current_dir != ROOT:
            if _is_link_or_junction(current_dir):
                raise ValueError(f"release source must not contain symlinks or junctions: {rel_dir.as_posix()}")
            try:
                current_dir.resolve().relative_to(root_resolved)
            except ValueError as exc:
                raise ValueError(f"release source directory escapes kit root: {rel_dir.as_posix()}") from exc

        kept_dirs: list[str] = []
        for dirname in sorted(dirnames):
            if dirname in EXCLUDED_PARTS:
                continue
            subdir = current_dir / dirname
            rel_sub = subdir.relative_to(ROOT)
            if _is_link_or_junction(subdir):
                raise ValueError(f"release source must not contain symlinks or junctions: {rel_sub.as_posix()}")
            try:
                subdir.resolve().relative_to(root_resolved)
            except ValueError as exc:
                raise ValueError(f"release source directory escapes kit root: {rel_sub.as_posix()}") from exc
            kept_dirs.append(dirname)
        dirnames[:] = kept_dirs

        for filename in sorted(filenames):
            path = current_dir / filename
            relative = path.relative_to(ROOT)
            if any(part in EXCLUDED_PARTS for part in relative.parts):
                continue
            if _is_link_or_junction(path):
                raise ValueError(f"release source must not contain symlinks or junctions: {relative.as_posix()}")
            try:
                path.resolve().relative_to(root_resolved)
            except ValueError as exc:
                raise ValueError(f"release source file escapes kit root: {relative.as_posix()}") from exc
            if path.suffix in EXCLUDED_SUFFIXES or path.name == ".DS_Store":
                continue
            files.append(path)
    return sorted(files, key=lambda p: p.relative_to(ROOT).as_posix())


def build_archive(destination: Path) -> None:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    try:
        destination.resolve(strict=False).relative_to(ROOT.resolve())
    except ValueError:
        pass
    else:
        raise ValueError("release output must be outside the kit source tree")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in included_files():
            member = Path(f"ratchet-v{version}") / path.relative_to(ROOT)
            info = zipfile.ZipInfo(member.as_posix(), date_time=FIXED_ZIP_TIMESTAMP)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = (0o100644 & 0xFFFF) << 16
            archive.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def validate_archive(path: Path) -> list[str]:
    errors: list[str] = []
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    prefix = f"ratchet-v{version}/"
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        if not names:
            errors.append("archive is empty")
        if len(names) != len(set(names)):
            errors.append("archive contains duplicate member names")
        if any(name.startswith(prefix + "ratchet/") or name.startswith(prefix + "project-start-kit/") for name in names):
            errors.append("archive contains a duplicated nested kit directory")
        if any(name.startswith("/") or ".." in Path(name).parts for name in names):
            errors.append("archive contains an unsafe path")
        if any(not name.startswith(prefix) for name in names):
            errors.append("archive contains a file outside the versioned top-level directory")
        if not any(name == prefix + "README.md" for name in names):
            errors.append("archive is missing top-level README.md")
        expected = {prefix + path.relative_to(ROOT).as_posix() for path in included_files()}
        if set(names) != expected:
            errors.append("archive members do not exactly match the source inventory")
        if any(name.startswith(prefix + "skills-src/") for name in names):
            errors.append("archive contains obsolete skills-src directory")
        corrupt = archive.testzip()
        if corrupt:
            errors.append(f"archive CRC check failed for {corrupt}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="output ZIP path (default: sibling ratchet-vVERSION.zip)")
    parser.add_argument("--check", action="store_true", help="build and inspect a temporary ZIP without writing the release artifact")
    args = parser.parse_args()
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    try:
        if args.check:
            with tempfile.TemporaryDirectory() as temp_dir:
                temp_path = Path(temp_dir) / "kit.zip"
                build_archive(temp_path)
                errors = validate_archive(temp_path)
        else:
            output = args.output or ROOT.parent / f"ratchet-v{version}.zip"
            build_archive(output)
            errors = validate_archive(output)
            if errors:
                print("Release archive validation failed:")
            else:
                print(f"Built {output} ({output.stat().st_size:,} bytes)")
    except (OSError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("OK: release archive layout is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
