"""Offline tests for the Downloader database builder."""

from __future__ import annotations

import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import build_db  # noqa: E402


SYSTEMS = {
    "db_id": "test_typein",
    "base_files_url": "https://example.invalid/repo/main/",
    "collection_folder": "_Type-Ins",
    "editions": {"original": "Original", "mister": "MiSTer Edition"},
    "systems": {
        "pc6001": {
            "name": "NEC PC-6001",
            "mister_folder": "PC6001",
            "extensions": [".p6t"],
        }
    },
}


class BuildDbTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        (self.root / "systems.json").write_text(json.dumps(SYSTEMS), encoding="utf-8")
        self.game_dir = self.root / "games" / "pc6001" / "demo"
        for edition in ("original", "mister"):
            (self.game_dir / edition).mkdir(parents=True)
        (self.game_dir / "original" / "Demo One.p6t").write_bytes(b"abc")
        (self.game_dir / "mister" / "Demo One.p6t").write_bytes(b"abcd")
        self.write_manifest()

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def write_manifest(self, **overrides) -> None:
        manifest = {
            "id": "demo",
            "system": "pc6001",
            "title": "Demo One",
            "variants": {
                "original": {"file": "Demo One.p6t", "size": 3},
                "mister": {"file": "Demo One.p6t", "size": 4},
            },
        }
        manifest.update(overrides)
        (self.game_dir / "game.json").write_text(
            json.dumps(manifest), encoding="utf-8"
        )

    def test_build_maps_paths_folders_and_hashes(self) -> None:
        db = build_db.build_database(self.root, timestamp=1234)

        self.assertEqual(db["v"], 1)
        self.assertEqual(db["db_id"], "test_typein")
        self.assertEqual(db["timestamp"], 1234)

        original = "games/PC6001/_Type-Ins/Original/Demo One.p6t"
        mister = "games/PC6001/_Type-Ins/MiSTer Edition/Demo One.p6t"
        self.assertEqual(
            sorted(db["files"]), sorted([original, mister])
        )
        self.assertEqual(db["files"][original]["hash"], hashlib.md5(b"abc").hexdigest())
        self.assertEqual(db["files"][original]["size"], 3)
        self.assertEqual(
            db["files"][original]["url"],
            "https://example.invalid/repo/main/games/pc6001/demo/original/Demo%20One.p6t",
        )
        self.assertEqual(db["files"][original]["tags"], ["pc6001", "original", "type-in"])
        self.assertEqual(db["files"][original]["path"], "pext")

        expected_folders = {
            "games",
            "games/PC6001",
            "games/PC6001/_Type-Ins",
            "games/PC6001/_Type-Ins/Original",
            "games/PC6001/_Type-Ins/MiSTer Edition",
        }
        self.assertEqual(set(db["folders"]), expected_folders)

        # Every download URL must map to a real file in the repository, not to
        # the SD-card path used as the database key.
        base = SYSTEMS["base_files_url"]
        for entry in db["files"].values():
            self.assertTrue(entry["url"].startswith(base))
            self.assertNotIn(" ", entry["url"])
            repo_path = unquote(entry["url"][len(base):])
            self.assertTrue((self.root / repo_path).is_file(), repo_path)

    def test_size_mismatch_is_rejected(self) -> None:
        self.write_manifest(
            variants={"original": {"file": "Demo One.p6t", "size": 99}}
        )
        with self.assertRaises(build_db.CatalogError):
            build_db.build_database(self.root)

    def test_sha256_mismatch_is_rejected(self) -> None:
        self.write_manifest(
            variants={"original": {"file": "Demo One.p6t", "sha256": "0" * 64}}
        )
        with self.assertRaises(build_db.CatalogError):
            build_db.build_database(self.root)

    def test_extension_must_match_system(self) -> None:
        self.write_manifest(variants={"original": {"file": "Demo One.t88"}})
        with self.assertRaises(build_db.CatalogError):
            build_db.build_database(self.root)

    def test_invalid_filenames_are_rejected(self) -> None:
        for bad in (
            " Demo.p6t",
            "Demo.p6t ",
            "Demo  One.p6t",
            "Demo .p6t",
            "sub/Demo.p6t",
            "Demo\\One.p6t",
        ):
            with self.subTest(bad=bad):
                self.write_manifest(variants={"original": {"file": bad}})
                with self.assertRaises(build_db.CatalogError):
                    build_db.build_database(self.root)

    def test_id_must_match_directory(self) -> None:
        self.write_manifest(id="something-else")
        with self.assertRaises(build_db.CatalogError):
            build_db.build_database(self.root)

    def test_unknown_edition_is_rejected(self) -> None:
        self.write_manifest(variants={"beta": {"file": "Demo.p6t"}})
        with self.assertRaises(build_db.CatalogError):
            build_db.build_database(self.root)

    def test_bugfixed_edition_shares_original_folder_and_allows_parentheses(self) -> None:
        systems = {
            **SYSTEMS,
            "editions": {
                "original": "Original",
                "bugfixed": {"mister_folder": "Original", "repo_folder": "original"},
                "mister": "MiSTer Edition",
            },
        }
        (self.root / "systems.json").write_text(json.dumps(systems), encoding="utf-8")
        (self.game_dir / "original" / "Demo One (Bugfixed).p6t").write_bytes(b"abcf")
        self.write_manifest(
            variants={
                "original": {"file": "Demo One.p6t", "size": 3},
                "bugfixed": {"file": "Demo One (Bugfixed).p6t", "size": 4},
                "mister": {"file": "Demo One.p6t", "size": 4},
            }
        )

        db = build_db.build_database(self.root, timestamp=1234)
        bugfixed = "games/PC6001/_Type-Ins/Original/Demo One (Bugfixed).p6t"
        self.assertIn(bugfixed, db["files"])
        self.assertEqual(
            db["files"][bugfixed]["url"],
            "https://example.invalid/repo/main/games/pc6001/demo/original/Demo%20One%20%28Bugfixed%29.p6t",
        )
        self.assertEqual(db["files"][bugfixed]["tags"], ["pc6001", "bugfixed", "type-in"])
        self.assertEqual(
            set(db["folders"]),
            {
                "games",
                "games/PC6001",
                "games/PC6001/_Type-Ins",
                "games/PC6001/_Type-Ins/Original",
                "games/PC6001/_Type-Ins/MiSTer Edition",
            },
        )
        base = SYSTEMS["base_files_url"]
        repo_path = unquote(db["files"][bugfixed]["url"][len(base):])
        self.assertTrue((self.root / repo_path).is_file(), repo_path)

    def test_duplicate_sd_path_across_shared_edition_folder_is_rejected(self) -> None:
        systems = {
            **SYSTEMS,
            "editions": {
                "original": "Original",
                "bugfixed": {"mister_folder": "Original", "repo_folder": "original"},
                "mister": "MiSTer Edition",
            },
        }
        (self.root / "systems.json").write_text(json.dumps(systems), encoding="utf-8")
        self.write_manifest(
            variants={
                "original": {"file": "Demo One.p6t", "size": 3},
                "bugfixed": {"file": "Demo One.p6t", "size": 3},
            }
        )
        with self.assertRaises(build_db.CatalogError):
            build_db.build_database(self.root)

    def test_write_database_creates_valid_json_and_zip(self) -> None:
        import zipfile

        db = build_db.build_database(self.root, timestamp=1)
        out_dir = self.root / "dist"
        db_path, zip_path = build_db.write_database(db, out_dir)
        self.assertTrue(db_path.is_file())
        self.assertTrue(zip_path.is_file())
        with zipfile.ZipFile(zip_path) as archive:
            self.assertEqual(archive.namelist(), ["db.json"])
            self.assertEqual(json.loads(archive.read("db.json")), json.loads(db_path.read_text()))


if __name__ == "__main__":
    unittest.main()
