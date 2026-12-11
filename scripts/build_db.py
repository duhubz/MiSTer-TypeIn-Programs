#!/usr/bin/env python3
"""Validate the game catalog and build a MiSTer Downloader database.

The repository is the human-friendly source of truth: one directory per game
holding ``game.json``, the playable image variants, and a readable source
listing. This script checks that metadata and files agree, then emits a
``db.json`` plus ``db.json.zip`` whose paths map onto the MiSTer SD card.

Usage:
    python3 scripts/build_db.py --check
    python3 scripts/build_db.py --out-dir dist

Exit status is non-zero on any validation failure.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import time
import zipfile
from pathlib import Path
from typing import Any
from urllib.parse import quote

REPO_ROOT = Path(__file__).resolve().parent.parent

# Filenames may include single interior spaces and ASCII parentheses; download URLs are percent-encoded.
SAFE_FILENAME = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9._()-]| (?=[A-Za-z0-9_(-]))*$")


class CatalogError(ValueError):
    """A game manifest or its files do not match the expected layout."""


def _read_json(path: Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise CatalogError(f"{path}: invalid JSON: {exc}") from exc
    if not isinstance(data, dict):
        raise CatalogError(f"{path}: expected a JSON object")
    return data


def _resolve_edition(editions: dict[str, Any], edition: str) -> tuple[str, str]:
    spec = editions[edition]
    if isinstance(spec, str) and spec:
        return edition, spec
    if isinstance(spec, dict):
        mister_folder = spec.get("mister_folder")
        repo_folder = spec.get("repo_folder", edition)
        if (
            isinstance(mister_folder, str)
            and mister_folder
            and isinstance(repo_folder, str)
            and repo_folder
        ):
            return repo_folder, mister_folder
    raise CatalogError(f"systems.json: invalid edition config for {edition!r}")


def load_systems(repo_root: Path) -> dict[str, Any]:
    config = _read_json(repo_root / "systems.json")
    for key in ("db_id", "base_files_url", "collection_folder", "editions", "systems"):
        if key not in config:
            raise CatalogError(f"systems.json: missing {key!r}")
    if not isinstance(config["editions"], dict) or not config["editions"]:
        raise CatalogError("systems.json: 'editions' must be a non-empty object")
    for edition in config["editions"]:
        _resolve_edition(config["editions"], edition)
    if not config["base_files_url"].endswith("/"):
        raise CatalogError("systems.json: base_files_url must end with '/'")
    for system_id, system in config["systems"].items():
        for key in ("name", "mister_folder", "extensions"):
            if key not in system:
                raise CatalogError(f"systems.json: {system_id} missing {key!r}")
    return config


def discover_games(repo_root: Path) -> list[Path]:
    games_root = repo_root / "games"
    if not games_root.is_dir():
        raise CatalogError(f"{games_root}: missing games directory")
    manifests = sorted(games_root.glob("*/*/game.json"))
    if not manifests:
        raise CatalogError("no games/*/*/game.json manifests found")
    return manifests


def _validate_variant(
    config: dict[str, Any],
    system_id: str,
    game_dir: Path,
    edition: str,
    variant: dict[str, Any],
) -> dict[str, Any]:
    system = config["systems"][system_id]
    label = f"{game_dir.name}/{edition}"

    filename = variant.get("file")
    if not filename:
        raise CatalogError(f"{label}: variant is missing 'file'")
    if not SAFE_FILENAME.match(filename):
        raise CatalogError(
            f"{label}: filename {filename!r} must be ASCII with no leading/trailing/"
            "double spaces or path separators"
        )

    suffix = Path(filename).suffix.lower()
    extensions = [ext.lower() for ext in system["extensions"]]
    if suffix not in extensions:
        raise CatalogError(
            f"{label}: extension {suffix!r} is not one of {extensions} "
            f"for {system_id}"
        )

    repo_folder, _ = _resolve_edition(config["editions"], edition)
    path = game_dir / repo_folder / filename
    if not path.is_file():
        raise CatalogError(f"{label}: missing file {path}")

    data = path.read_bytes()
    md5 = hashlib.md5(data).hexdigest()
    sha256 = hashlib.sha256(data).hexdigest()

    if "size" in variant and variant["size"] != len(data):
        raise CatalogError(
            f"{label}: size mismatch: manifest says {variant['size']}, "
            f"file is {len(data)}"
        )
    if "md5" in variant and variant["md5"].lower() != md5:
        raise CatalogError(
            f"{label}: md5 mismatch: manifest says {variant['md5']}, file is {md5}"
        )
    if "sha256" in variant and variant["sha256"].lower() != sha256:
        raise CatalogError(
            f"{label}: sha256 mismatch: manifest says {variant['sha256']}, "
            f"file is {sha256}"
        )

    return {
        "file": filename,
        "size": len(data),
        "md5": md5,
        "sha256": sha256,
    }


def validate_catalog(repo_root: Path) -> dict[str, Any]:
    """Validate every manifest and return the data needed for the database."""
    config = load_systems(repo_root)
    editions = config["editions"]
    games: list[dict[str, Any]] = []

    for manifest_path in discover_games(repo_root):
        game_dir = manifest_path.parent
        system_id = game_dir.parent.name
        if system_id not in config["systems"]:
            raise CatalogError(
                f"{manifest_path}: unknown system {system_id!r}; add it to "
                "systems.json"
            )
        manifest = _read_json(manifest_path)
        for key in ("id", "system", "title", "variants"):
            if key not in manifest:
                raise CatalogError(f"{manifest_path}: missing {key!r}")
        if manifest["id"] != game_dir.name:
            raise CatalogError(
                f"{manifest_path}: id {manifest['id']!r} does not match the "
                f"directory name {game_dir.name!r}"
            )
        if manifest["system"] != system_id:
            raise CatalogError(
                f"{manifest_path}: system {manifest['system']!r} does not match "
                f"the directory {system_id!r}"
            )
        if not isinstance(manifest["variants"], dict) or not manifest["variants"]:
            raise CatalogError(f"{manifest_path}: 'variants' must be a non-empty object")

        resolved: dict[str, dict[str, Any]] = {}
        for edition, variant in manifest["variants"].items():
            if edition not in editions:
                raise CatalogError(
                    f"{manifest_path}: unknown edition {edition!r}; "
                    f"expected one of {sorted(editions)}"
                )
            resolved[edition] = _validate_variant(
                config, system_id, game_dir, edition, variant
            )

        games.append(
            {
                "manifest": manifest,
                "system": system_id,
                "game_dir": game_dir,
                "resolved": resolved,
            }
        )

    return {"config": config, "games": games}


def build_database(
    repo_root: Path,
    timestamp: int | None = None,
    base_files_url: str | None = None,
) -> dict[str, Any]:
    catalog = validate_catalog(repo_root)
    config = catalog["config"]
    editions = config["editions"]
    base = base_files_url or config["base_files_url"]
    if not base.endswith("/"):
        raise CatalogError("base files URL must end with '/'")
    folders: dict[str, dict[str, Any]] = {}
    files: dict[str, dict[str, Any]] = {}

    for game in catalog["games"]:
        system_id = game["system"]
        mister_folder = config["systems"][system_id]["mister_folder"]
        for edition, resolved in game["resolved"].items():
            repo_folder, edition_mister_folder = _resolve_edition(editions, edition)
            relative = "/".join(
                [
                    "games",
                    mister_folder,
                    config["collection_folder"],
                    edition_mister_folder,
                    resolved["file"],
                ]
            )
            if relative in files:
                raise CatalogError(f"duplicate database path: {relative}")

            # The database key is the SD-card path, but the download URL must
            # point at the file where it actually lives in this repository.
            repo_relative = (
                game["game_dir"] / repo_folder / resolved["file"]
            ).relative_to(repo_root).as_posix()

            for parent in reversed(Path(relative).parents):
                key = str(parent).replace("\\", "/")
                if key in (".", ""):
                    continue
                folders.setdefault(key, {"path": "pext"})

            files[relative] = {
                "hash": resolved["md5"],
                "size": resolved["size"],
                "url": base + quote(repo_relative, safe="/"),
                "path": "pext",
                "tags": [system_id, edition, "type-in"],
            }

    return {
        "v": 1,
        "db_id": config["db_id"],
        "timestamp": int(timestamp if timestamp is not None else time.time()),
        "files": files,
        "folders": folders,
    }


def write_database(db: dict[str, Any], out_dir: Path) -> tuple[Path, Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    db_path = out_dir / "db.json"
    zip_path = out_dir / "db.json.zip"
    payload = json.dumps(db, indent=2, ensure_ascii=False, sort_keys=True) + "\n"
    db_path.write_text(payload, encoding="utf-8")
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("db.json", payload)
    return db_path, zip_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=REPO_ROOT,
        help="repository root (default: the directory above scripts/)",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=REPO_ROOT / "dist",
        help="output directory for db.json and db.json.zip",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate manifests and files without writing anything",
    )
    parser.add_argument(
        "--base-files-url",
        help="override systems.json base_files_url",
    )
    args = parser.parse_args(argv)

    repo_root = args.repo_root.resolve()
    try:
        db = build_database(repo_root, base_files_url=args.base_files_url)
        file_count = len(db["files"])
        folder_count = len(db["folders"])
        if args.check:
            print(
                f"OK: {file_count} files, {folder_count} folders, "
                f"db_id={db['db_id']}"
            )
            return 0
        db_path, zip_path = write_database(db, args.out_dir)
        print(f"wrote {db_path} ({db_path.stat().st_size} bytes)")
        print(f"wrote {zip_path} ({zip_path.stat().st_size} bytes)")
        print(f"{file_count} files, {folder_count} folders, db_id={db['db_id']}")
        return 0
    except CatalogError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
