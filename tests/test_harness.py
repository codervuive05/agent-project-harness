import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from project_harness.catalog import discover, missing_skill_links
from project_harness.cli import bind_skill, doctor, inspect, install, load, main, route
from project_harness.storage import atomic, encode, safe_path


class HarnessTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def skill(self, folder="library", name="example"):
        path = self.root / folder / "SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_text(f"---\nname: {name}\ndescription: >-\n  Focused description\n  across lines.\n---\nPrivate body should not enter the catalog.\n", encoding="utf-8")
        return path

    def test_selective_defaults_and_file_detection(self):
        state = install(self.root)
        self.assertNotIn("design", state["modules"])
        self.assertFalse((self.root / ".harness/game.md").exists())
        (self.root / "package.json").write_text(json.dumps({"dependencies": {"react": "1", "phaser": "1"}}))
        found = inspect(self.root)
        self.assertIn("design", found["suggested_modules"])
        self.assertIn("game", found["suggested_modules"])
        self.assertNotIn("ai", found["suggested_modules"])

    def test_idempotent_preserves_user_docs_and_existing_agents(self):
        original = b"# User rules\r\nPreserve this byte for byte.\r\n"
        (self.root / "AGENTS.md").write_bytes(original)
        install(self.root)
        agent = (self.root / "AGENTS.md").read_bytes()
        self.assertTrue(agent.startswith(original))
        project = self.root / ".harness/project.md"
        project.write_text("My decisions", encoding="utf-8")
        install(self.root)
        self.assertEqual((self.root / "AGENTS.md").read_bytes(), agent)
        self.assertEqual(project.read_text(), "My decisions")
        self.assertTrue(doctor(self.root)["ok"])

    def test_add_and_route_dont_read_or_install_unrelated_modules(self):
        install(self.root)
        result = route(self.root, "sửa giao diện chẩn đoán bằng model")
        self.assertIn("design", result["missing_modules"])
        self.assertIn("ai", result["missing_modules"])
        self.assertFalse((self.root / ".harness/ai.md").exists())
        install(self.root, ["design"])
        self.assertIn(".harness/design.md", route(self.root, "sửa giao diện")["suggested_reads"])
        self.assertFalse((self.root / ".harness/ai.md").exists())

    def test_conflict_preflight_writes_nothing_else(self):
        install(self.root)
        before = (self.root / ".harness/manifest.json").read_bytes()
        (self.root / ".harness/engineering.md").write_text("User customization")
        with self.assertRaises(ValueError):
            install(self.root, ["game"])
        self.assertFalse((self.root / ".harness/game.md").exists())
        self.assertEqual((self.root / ".harness/manifest.json").read_bytes(), before)
        self.assertFalse(doctor(self.root)["ok"])

    def test_unmanaged_collision_is_preserved(self):
        path = self.root / ".harness/engineering.md"
        path.parent.mkdir()
        path.write_text("Existing custom file")
        with self.assertRaises(ValueError):
            install(self.root)
        self.assertEqual(path.read_text(), "Existing custom file")
        self.assertFalse((self.root / "AGENTS.md").exists())

    def test_managed_block_edit_and_malformed_markers(self):
        install(self.root)
        path = self.root / "AGENTS.md"
        path.write_text(path.read_text().replace("implementation", "custom implementation"))
        with self.assertRaises(ValueError):
            install(self.root)
        path.write_text("<!-- project-harness:end -->\n<!-- project-harness:start -->")
        with self.assertRaises(ValueError):
            install(self.root)

    def test_missing_file_can_be_restored(self):
        install(self.root)
        (self.root / ".harness/tools.md").unlink()
        self.assertFalse(doctor(self.root)["ok"])
        install(self.root)
        self.assertTrue(doctor(self.root)["ok"])

    def test_git_line_ending_conversion_is_not_a_conflict(self):
        install(self.root)
        for rel in load(self.root)["managed"]:
            path = self.root / rel
            path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
        self.assertTrue(doctor(self.root)["ok"])
        install(self.root, ["design"])
        self.assertTrue(doctor(self.root)["ok"])

    def test_catalog_metadata_and_duplicate_names(self):
        first = self.skill()
        self.skill("library2")
        catalog = discover([self.root])
        self.assertEqual(len(catalog), 2)
        self.assertEqual(catalog[0]["description"], "Focused description across lines.")
        self.assertNotIn("Private body", json.dumps(catalog))
        install(self.root)
        with self.assertRaises(ValueError):
            bind_skill(self.root, "example", "test", [self.root], None)
        bind_skill(self.root, "example", "test", [], str(first))
        manifest = (self.root / ".harness/manifest.json").read_text()
        self.assertNotIn(str(first), manifest)
        self.assertTrue(doctor(self.root)["ok"])
        first.write_text(first.read_text() + "Changed")
        self.assertFalse(doctor(self.root)["ok"])

    def test_missing_relative_dependency_is_reported(self):
        path = self.skill()
        path.write_text(path.read_text() + "Read ../missing/SKILL.md")
        self.assertEqual(missing_skill_links(path), ["../missing/SKILL.md"])

    def test_route_does_not_match_ui_inside_build(self):
        install(self.root)
        self.assertNotIn("design", route(self.root, "fix build failure")["missing_modules"])
        result = route(self.root, "chỉ giải thích, không sửa code")
        self.assertEqual(result["suggested_reads"], [])

    def test_future_schema_and_path_traversal_rejected(self):
        install(self.root)
        path = self.root / ".harness/manifest.json"
        atomic(path, encode({"schema": 99}))
        with self.assertRaises(ValueError):
            load(self.root)
        with self.assertRaises(ValueError):
            safe_path(self.root, "../escape")

    def test_lock_and_cli_exit_codes(self):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main(["--project", str(self.root), "init"]), 0)
            self.assertEqual(main(["--project", str(self.root), "doctor"]), 0)
            (self.root / ".harness/lock").write_text("other writer")
            self.assertEqual(main(["--project", str(self.root), "update"]), 2)
            self.assertEqual((self.root / ".harness/lock").read_text(), "other writer")


if __name__ == "__main__":
    unittest.main()
