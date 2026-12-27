#!/usr/bin/env python3
"""Safely synchronize shared Copilot configuration into .NET projects."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import tempfile
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath

MANIFEST_NAME = ".dotnet-engineering-manifest.json"
MANIFEST_VERSION = 1
INSTRUCTIONS_PATH = ".github/instructions/dotnet-engineering.instructions.md"


class SyncError(Exception):
    """A safe synchronization could not be planned."""


@dataclass
class SyncPlan:
    target: Path
    copies: list[tuple[str, Path]] = field(default_factory=list)
    removals: list[str] = field(default_factory=list)
    preserved_obsolete: list[str] = field(default_factory=list)
    current: list[str] = field(default_factory=list)
    manifest: dict[str, str] = field(default_factory=dict)


def file_hash(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 128), b""):
            digest.update(chunk)
    return digest.hexdigest()


def source_files(source_root: Path) -> dict[str, Path]:
    github_source = source_root / ".github"
    files: dict[str, Path] = {}

    for folder in ("agents", "skills"):
        directory = github_source / folder
        if not directory.is_dir():
            raise SyncError(f"shared source folder is missing: {directory}")
        for source in sorted(directory.rglob("*")):
            if source.is_symlink() or not source.is_file() or ".DS_Store" in source.parts:
                continue
            relative = PurePosixPath(".github", *source.relative_to(github_source).parts)
            files[relative.as_posix()] = source

    instructions = source_root / INSTRUCTIONS_PATH
    if not instructions.is_file() or instructions.is_symlink():
        raise SyncError(f"shared instruction file is missing: {instructions}")
    files[INSTRUCTIONS_PATH] = instructions
    return files


def is_safe_managed_path(value: str) -> bool:
    if "\\" in value:
        return False
    path = PurePosixPath(value)
    if path.is_absolute() or path.as_posix() != value or any(part in (".", "..") for part in path.parts):
        return False
    if len(path.parts) >= 3 and path.parts[0] == ".github" and path.parts[1] in ("agents", "skills"):
        return True
    return value == INSTRUCTIONS_PATH


def destination_path(target: Path, relative: str) -> Path:
    current = target
    parts = PurePosixPath(relative).parts
    for index, part in enumerate(parts):
        current = current / part
        if current.is_symlink():
            raise SyncError(f"refusing to follow target symlink: {current}")
        if current.exists():
            is_last = index == len(parts) - 1
            if is_last and not current.is_file():
                raise SyncError(f"target path exists but is not a file: {current}")
            if not is_last and not current.is_dir():
                raise SyncError(f"target path component is not a directory: {current}")
    return current


def load_manifest(target: Path) -> dict[str, str]:
    relative = f".github/{MANIFEST_NAME}"
    path = destination_path(target, relative)
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        raise SyncError(f"cannot read sync manifest {path}: {error}") from error

    if not isinstance(data, dict) or type(data.get("version")) is not int or data["version"] != MANIFEST_VERSION:
        raise SyncError(f"unsupported or invalid sync manifest: {path}")
    entries = data.get("files")
    if not isinstance(entries, dict):
        raise SyncError(f"invalid files entry in sync manifest: {path}")

    result: dict[str, str] = {}
    for name, digest in entries.items():
        if (
            not isinstance(name, str)
            or not is_safe_managed_path(name)
            or not isinstance(digest, str)
            or len(digest) != 64
            or any(character not in "0123456789abcdef" for character in digest)
        ):
            raise SyncError(f"invalid entry in sync manifest: {path}")
        result[name] = digest
    return result


def validate_target(target: Path, source_root: Path) -> None:
    if not target.is_dir():
        raise SyncError(f"target directory does not exist: {target}")
    if target == source_root or target in source_root.parents or source_root in target.parents:
        raise SyncError(f"target overlaps the source repository: {target}")

    has_git_metadata = (target / ".git").exists() or (target / ".git").is_symlink()
    has_dotnet_project = any(
        any(target.glob(pattern)) for pattern in ("*.sln", "*.slnx", "*.csproj")
    ) or any(
        (target / name).is_file()
        for name in ("Directory.Build.props", "Directory.Packages.props")
    )
    if not has_git_metadata and not has_dotnet_project:
        raise SyncError(
            f"target does not look like a repository or .NET project root: {target} "
            "(expected .git, a solution, or a project file)"
        )


def plan_sync(target: Path, sources: dict[str, Path], force: bool) -> SyncPlan:
    previous = load_manifest(target)
    plan = SyncPlan(target=target)
    conflicts: list[str] = []
    desired_hashes = {name: file_hash(source) for name, source in sources.items()}

    for name, source in sources.items():
        destination = destination_path(target, name)
        previous_hash = previous.get(name)
        source_hash = desired_hashes[name]

        if not destination.exists():
            plan.copies.append((name, source))
        else:
            current_hash = file_hash(destination)
            if current_hash == source_hash:
                plan.current.append(name)
            elif previous_hash is None:
                if force:
                    plan.copies.append((name, source))
                else:
                    conflicts.append(f"{name} already exists and is not managed by this sync")
            elif current_hash == previous_hash or force:
                plan.copies.append((name, source))
            else:
                conflicts.append(f"{name} was edited locally since the last sync")
        plan.manifest[name] = source_hash

    for name, previous_hash in previous.items():
        if name in sources:
            continue
        destination = destination_path(target, name)
        if not destination.exists():
            continue
        if file_hash(destination) == previous_hash:
            plan.removals.append(name)
        elif force:
            plan.preserved_obsolete.append(name)
        else:
            conflicts.append(f"obsolete file {name} was edited locally; it will be preserved with --force")

    if conflicts:
        details = "\n  - ".join(conflicts)
        raise SyncError(
            f"conflicts in {target}:\n  - {details}\n"
            "No files were changed. Review the conflicts, then use --force only if overwriting "
            "conflicting current shared files is intended. Modified obsolete files will be preserved."
        )
    return plan


def atomic_copy(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary_name = tempfile.mkstemp(prefix=f".{destination.name}.", dir=destination.parent)
    os.close(descriptor)
    temporary = Path(temporary_name)
    try:
        shutil.copy2(source, temporary)
        os.replace(temporary, destination)
    finally:
        temporary.unlink(missing_ok=True)


def write_manifest(target: Path, entries: dict[str, str]) -> None:
    path = target / ".github" / MANIFEST_NAME
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(
        {"version": MANIFEST_VERSION, "files": dict(sorted(entries.items()))},
        indent=2,
    ) + "\n"
    descriptor, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
            stream.write(payload)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def show_plan(plan: SyncPlan, dry_run: bool) -> None:
    print(f"\n{plan.target}")
    verb = "Would install/update" if dry_run else "Installing/updating"
    for name, _ in plan.copies:
        print(f"{verb} {name}")
    for name in plan.current:
        print(f"Already current {name}")
    for name in plan.removals:
        print(f"{'Would remove' if dry_run else 'Removing obsolete'} {name}")
    for name in plan.preserved_obsolete:
        print(f"Preserving locally modified obsolete file {name}")


def apply_plan(plan: SyncPlan) -> None:
    for name, source in plan.copies:
        atomic_copy(source, destination_path(plan.target, name))
    for name in plan.removals:
        destination_path(plan.target, name).unlink()
    write_manifest(plan.target, plan.manifest)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Safely sync shared .NET Copilot configuration into repository or project roots."
    )
    parser.add_argument("targets", nargs="+", type=Path, help="One or more repository or .NET project roots")
    parser.add_argument("--dry-run", action="store_true", help="Show planned changes without writing files")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite conflicting current shared files; modified obsolete files are still preserved",
    )
    args = parser.parse_args()

    source_root = Path(__file__).resolve().parent.parent
    target_roots = list(dict.fromkeys(target.expanduser().resolve() for target in args.targets))
    try:
        sources = source_files(source_root)
        plans: list[SyncPlan] = []
        for target in target_roots:
            validate_target(target, source_root)
            plans.append(plan_sync(target, sources, args.force))
    except (OSError, SyncError) as error:
        parser.error(f"sync preflight failed: {error}")

    for plan in plans:
        show_plan(plan, args.dry_run)

    if args.dry_run:
        print("\nDry run only; no files were changed.")
        return 0

    try:
        for plan in plans:
            apply_plan(plan)
    except (OSError, SyncError) as error:
        print(f"Sync stopped before completion: {error}", file=sys.stderr)
        return 1

    print(f"\nSynced shared configuration into {len(plans)} project(s).")
    print("Project-specific copilot-instructions.md and AGENTS.md were left unchanged.")
    if any(plan.preserved_obsolete for plan in plans):
        print("Review preserved obsolete files; they are no longer managed by this sync.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
