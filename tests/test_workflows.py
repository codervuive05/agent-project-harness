import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from project_harness.cli import doctor, install, load, main, route
from project_harness.context import context
from project_harness.tasks import apply_task, record, template, render, MODES
from project_harness.selection import select_candidates
from project_harness.catalog import discover


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.spec = template("scan", "Build an image upload flow; do not train a model")
        self.spec.update(mode="new", acceptance=["Upload failure is visible", "No training dependency"],
                         constraints=["Preserve brand"], unknowns=["Model provider"],
                         modules=["engineering", "design", "ai", "verification"])

    def skill(self, location, name="ui-ux-pro-max", body="Read only relevant research."):
        path = self.root / location / name / "SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_text(f"---\nname: {name}\ndescription: UI research\n---\n{body}", encoding="utf-8")
        return path.parent.parent

    def test_compact_contract_preserves_obligations_in_every_mode(self):
        self.spec.update(assumptions=['Synthetic roster only'], unknowns=['Storage quota failure'])
        for mode in MODES:
            with self.subTest(mode=mode):
                self.spec['mode'] = mode
                text = render(self.spec).decode('utf-8')
                for value in [self.spec['request'], self.spec['objective'],
                              *self.spec['acceptance'], *self.spec['constraints'],
                              *self.spec['assumptions'], *self.spec['unknowns']]:
                    self.assertIn(value, text)
                self.assertEqual(text.count(self.spec['request']), 1)
                if mode in ('audit', 'discussion'):
                    self.assertIn('do not implement', text)

    def test_update_migrates_active_prompt_and_keeps_recipe_selective(self):
        from project_harness.storage import apply
        apply_task(self.root, self.spec, [])
        state = load(self.root)
        task_path = '.harness/tasks/scan.md'
        # A managed prompt from an older generator, not a user customization.
        apply(self.root, state, {task_path: b'# Legacy prompt\n'}, {})
        contract = (self.root / '.harness/tasks/scan.json').read_bytes()
        project = (self.root / '.harness/project.md').read_bytes()
        install(self.root)
        self.assertEqual((self.root / task_path).read_bytes(), render(self.spec))
        self.assertEqual((self.root / '.harness/tasks/scan.json').read_bytes(), contract)
        self.assertEqual((self.root / '.harness/project.md').read_bytes(), project)
        self.assertTrue((self.root / '.harness/workflow.md').is_file())
        keys = [x['key'] for x in context(self.root, 'compact', 200000)['files']]
        self.assertNotIn('.harness/workflow.md', keys)
        self.assertTrue(doctor(self.root)['ok'])
        # Editing a task must block update before any other managed write.
        (self.root / task_path).write_text('User customization', encoding='utf-8')
        router_before = (self.root / '.harness/router.md').read_bytes()
        with self.assertRaises(ValueError):
            install(self.root, ['game'])
        self.assertEqual((self.root / '.harness/router.md').read_bytes(), router_before)
        self.assertFalse((self.root / '.harness/game.md').exists())

    def test_apply_adds_needed_capabilities_and_preserves_decisions(self):
        library = self.skill("library")
        self.spec["skills"] = [{"name": "ui-ux-pro-max", "role": "lead", "reason": "Upload interaction research"}]
        apply_task(self.root, self.spec, [library])
        record(self.root, "decision", "brand", "Use existing blue palette", "User brief")
        first = (self.root / ".harness/decisions.md").read_bytes()
        self.spec.update(id="restart", modules=["game", "verification"], skills=[], request="Fix restart", objective="Reset score")
        apply_task(self.root, self.spec, [library])
        self.assertTrue((self.root / ".harness/game.md").exists())
        self.assertEqual((self.root / ".harness/decisions.md").read_bytes(), first)
        response = context(self.root, "fresh", 200000)
        self.assertNotIn("skill:ui-ux-pro-max", [x["key"] for x in response["files"]])
        self.assertNotIn(".harness/ai.md", [x["key"] for x in response["files"]])
        self.assertTrue(doctor(self.root)["ok"])

    def test_missing_skill_and_multiple_leads_write_no_manifest(self):
        self.spec["skills"] = [{"name": "missing", "role": "lead", "reason": "needed"}]
        with self.assertRaises(ValueError):
            apply_task(self.root, self.spec, [])
        self.assertFalse((self.root / ".harness/manifest.json").exists())
        self.spec["skills"].append({"name": "another", "role": "lead", "reason": "needed"})
        with self.assertRaises(ValueError):
            apply_task(self.root, self.spec, [])

    def test_project_skill_precedes_global(self):
        project = self.skill(".agents/skills", body="Project rules")
        global_root = self.skill("global", body="Global rules")
        self.spec["skills"] = [{"name": "ui-ux-pro-max", "role": "lead", "reason": "test"}]
        apply_task(self.root, self.spec, [project, global_root])
        bound = json.loads((self.root / ".harness/local/bindings.json").read_text())
        self.assertIn(".agents", bound["ui-ux-pro-max"]["path"])

    def test_missing_suite_links_and_explicit_only(self):
        library = self.skill("library", "design-suite", "Read ../absent/SKILL.md")
        candidates = select_candidates(discover([library]), ["ui"], "new")
        self.assertTrue(candidates[0]["problems"])
        self.spec["skills"] = [{"name": "design-suite", "role": "lead", "reason": "test"}]
        with self.assertRaises(ValueError):
            apply_task(self.root, self.spec, [library])
        self.skill("library", "hallmark")
        self.assertFalse(any(x["name"] == "hallmark" for x in select_candidates(discover([library]), ["marketing"], "refine")))

    def test_context_acknowledgement_change_and_fresh_chat(self):
        apply_task(self.root, self.spec, [])
        first = context(self.root, "chat-a", 200000)
        unacked = context(self.root, "chat-a", 200000)
        self.assertEqual(first["content_bytes_emitted"], unacked["content_bytes_emitted"])
        second = context(self.root, "chat-a", 200000, [x["receipt"] for x in first["files"]])
        self.assertEqual(second["content_bytes_emitted"], 0)
        (self.root / ".harness/project.md").write_text("New confirmed constraint")
        changed = context(self.root, "chat-a", 200000)
        self.assertEqual([x["key"] for x in changed["files"]], [".harness/project.md"])
        fresh = context(self.root, "chat-b", 200000)
        self.assertGreater(len(fresh["files"]), 1)
        reset = context(self.root, "chat-a", 200000, reset=True)
        self.assertEqual(len(reset["files"]), len(fresh["files"]))

    def test_budget_defers_required_content_without_marking_read(self):
        apply_task(self.root, self.spec, [])
        small = context(self.root, "chat", 256)
        self.assertTrue(small["deferred"])
        large = context(self.root, "chat", 200000)
        self.assertFalse(large["unchanged_acknowledged"])
        with self.assertRaises(ValueError):
            context(self.root, "chat", 200000, ["forged@" + "a" * 64])

    def test_records_dedupe_and_preserve_confirmed_decision(self):
        apply_task(self.root, self.spec, [])
        record(self.root, "decision", "stack", "Python", "project config")
        self.assertFalse(record(self.root, "decision", "stack", "Python", "project config")["changed"])
        with self.assertRaises(ValueError):
            record(self.root, "decision", "stack", "Java", "agent guess")
        record(self.root, "progress", "next", "Implement", "plan")
        record(self.root, "progress", "next", "Verify", "implementation")
        data = json.loads((self.root / ".harness/records.json").read_text())
        self.assertEqual(len(data["items"]), 2)
        # Upgrade a previously generated view that included transient entries.
        from project_harness.storage import apply
        path = ".harness/decisions.md"
        apply(self.root, load(self.root), {path: b"Legacy context: Verify"}, {})
        install(self.root)
        decisions = next(x["text"] for x in context(self.root, "review", 200000)["files"] if x["key"] == path)
        self.assertIn("Python", decisions)
        self.assertNotIn("Verify", decisions)
        self.assertEqual(json.loads((self.root / ".harness/records.json").read_text()), data)

    def test_read_only_audit_keeps_verification(self):
        install(self.root, ["engineering", "verification", "game"])
        result = route(self.root, "Kiểm tra luồng ghép 3 cặp, không sửa code")
        self.assertEqual(result["mode_hint"], "audit")
        self.assertEqual(result["suggested_reads"], [".harness/verification.md"])

    def test_checks_work_from_subproject_and_preflight_bad_cwd(self):
        from project_harness.checks import run_checks
        child = self.root / "mobile app"
        child.mkdir()
        command = {"name": "marker", "cwd": child.name,
                   "argv": [sys.executable, "-c", "from pathlib import Path; Path('proof').touch()"]}
        check = {"id": "nested", "checks": [command]}
        marker = child / "proof"
        for cwd in ("../outside", str(child), "missing", None):
            with self.subTest(cwd=cwd), self.assertRaises(ValueError):
                run_checks(self.root, {**check, "checks": [command, {**command, "name": "bad", "cwd": cwd}]}, True)
            self.assertFalse(marker.exists())
        run_checks(self.root, check, False)
        self.assertFalse(marker.exists())
        result = run_checks(self.root, check, True)
        self.assertTrue(marker.is_file())
        self.assertEqual(result["results"][0]["cwd"], child.name)
        self.assertTrue(result["passed"])

    def test_bad_acceptance_and_context_paths_rejected(self):
        self.spec["acceptance"] = []
        with self.assertRaises(ValueError):
            apply_task(self.root, self.spec, [])
        self.spec["acceptance"] = ["Test passes"]
        for path in ("../outside", ".env", ".aws/credentials"):
            self.spec["read_files"] = [path]
            with self.assertRaises(ValueError):
                apply_task(self.root, self.spec, [])

    def test_tool_observations_do_not_carry_into_another_chat(self):
        from project_harness.tools import observe
        self.spec["tools"] = [{"name": "browser", "kind": "mcp", "reason": "input test"}]
        apply_task(self.root, self.spec, [])
        observe(self.root, "browser", "chat-a", "available", "Actual page opened")
        self.assertEqual(context(self.root, "chat-a", 200000)["tool_observations"][0]["status"], "available")
        self.assertEqual(context(self.root, "chat-b", 200000)["tool_observations"][0]["status"], "unverified")

    def test_user_only_skill_needs_real_explicit_invocation_flag(self):
        library = self.skill("library", "manual")
        path = library / "manual/SKILL.md"
        path.write_text("---\nname: manual\ndescription: manual\ndisable-model-invocation: true\n---\nManual workflow")
        self.spec["skills"] = [{"name": "manual", "reason": "explicit request", "role": "lead"}]
        with self.assertRaises(ValueError):
            apply_task(self.root, self.spec, [library])
        self.spec["skills"][0]["explicit_invocation"] = True
        apply_task(self.root, self.spec, [library])
        saved = json.loads((self.root / ".harness/tasks/scan.json").read_text())
        apply_task(self.root, saved, [library])

    def test_task_paths_not_copied_to_portable_contract(self):
        library = self.skill("library")
        self.spec["skills"] = [{"name": "ui-ux-pro-max", "reason": "research", "role": "lead", "path": str(library / "ui-ux-pro-max/SKILL.md")}]
        apply_task(self.root, self.spec, [])
        portable = (self.root / ".harness/tasks/scan.json").read_text()
        self.assertNotIn("path", json.loads(portable)["skills"][0])

    def test_incomplete_plan_does_not_masquerade_as_done(self):
        plan = template("incomplete", "Build app")
        with self.assertRaises(ValueError):
            apply_task(self.root, plan, [])

    def test_real_cli_subprocess_and_command_regression(self):
        launcher = Path(__file__).resolve().parents[1] / "harness.py"
        plan = self.root / "plan.json"
        plan.write_text(json.dumps(self.spec), encoding="utf-8")
        def call(*args):
            return subprocess.run([sys.executable, str(launcher), "--project", str(self.root), *args], capture_output=True, text=True)
        self.assertEqual(call("apply-task", str(plan)).returncode, 0)
        # An actual broken program, a failing command, a fix, and independent verification.
        program = self.root / "game.py"
        program.write_text("def restart(state):\n    return {'score': state['score'], 'phase': 'playing'}\n")
        check = self.root / "checks.json"
        check.write_text(json.dumps({"id": "restart", "checks": [{"name": "restart-resets", "argv": [sys.executable, "-c", "from game import restart; assert restart({'score': 3}) == {'score': 0, 'phase': 'playing'}"]}]}))
        self.assertEqual(call("check", str(check)).returncode, 0)
        self.assertEqual(call("check", str(check), "--execute").returncode, 1)
        program.write_text("def restart(state):\n    return {'score': 0, 'phase': 'playing'}\n")
        # Avoid same-size timestamp pyc reuse during fast fixture edits.
        checks = json.loads(check.read_text())
        checks["checks"][0]["argv"].insert(1, "-B")
        checks["checks"][0]["argv"][3] = "exec(open('game.py').read()); assert restart({'score': 3}) == {'score': 0, 'phase': 'playing'}"
        check.write_text(json.dumps(checks))
        self.assertEqual(call("check", str(check), "--execute").returncode, 0)
        self.assertEqual(call("context", "--session", "next-chat").returncode, 0)
        self.assertEqual(call("doctor").returncode, 0)


if __name__ == "__main__":
    unittest.main()
