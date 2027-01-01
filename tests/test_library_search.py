"""Exercise discovery with real Library questions and isolated read-only installations."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class LibrarySearchTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.base = Path(directory.name).resolve()
        self.home = self.base / "private"
        self.product = self.base / "product"
        self.product.mkdir()
        self.script = ROOT / "scripts/library.py"
        self.env = dict(os.environ, HOME=str(self.base), USERPROFILE=str(self.base),
                        UXCORTEX_HOME=str(self.home), PATH="")

    def cli(self, *args, fail=False):
        result = subprocess.run([sys.executable, "-B", str(self.script), *args], capture_output=True,
                                text=True, env=self.env, cwd=self.product)
        self.assertEqual(result.returncode, 2 if fail else 0, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        if fail:
            self.assertEqual(result.stdout, "")
            return result.stderr
        return json.loads(result.stdout)

    def test_candidates_for_design_questions(self):
        # The agent reformulates the need in English. Evaluate retrieval separately from judgment.
        cases = [
            ("support requests proposed solution", "support-request-analysis"),
            ("every team hit its target", "goal-alignment"),
            ("individual ideas group influence", "8-up"),
            ("Should writers confirm before publishing a post?", "speed-or-deliberation"),
            ("return to editing without losing a draft", "review-before-commitment"),
            ("pageviews visitors lost", "metric-interpretation"),
            ("complete a task without help", "usability-testing"),
            ("interruptions tools relationships", "four-ds-of-design-ethnography"),
            ("undo recovery reversible confirmation", "review-before-commitment"),
        ]
        for prompt, target in cases:
            with self.subTest(prompt=prompt):
                hits = self.cli("search", prompt)
                self.assertLessEqual(len(hits), 3)
                self.assertIn(target, {entry["id"] for entry in hits})
                for entry in hits:
                    self.assertTrue(entry["matched_fields"])
                    self.assertTrue((ROOT / "library" / entry["path"]).is_file())
                    self.assertNotIn("backlinks", entry)

    def test_exact_alias_id_and_limits(self):
        for query in ("Split TESTING!", "A/B Testing", "ab-testing"):
            result, = self.cli("search", query, "--limit", "1")
            self.assertEqual(result["id"], "ab-testing")
        result = self.cli("search", "reversible private edit", "--type", "pattern")[0]
        self.assertIn("limitations", result["matched_fields"])
        self.assertIn("review_status", result)
        self.assertEqual(self.cli("search", "quasar spectroscopy"), [])
        self.assertEqual(self.cli("search", "split testing", "--type", "author"), [])
        result, = self.cli("search", "--type", "method", "--limit", "1")
        self.assertEqual(result["type"], "method")
        for args in [("search",), ("search", "  "), ("search", "test", "--limit", "0"),
                     ("search", "test", "--type", "unknown"), ("show", "missing"),
                     ("search", "--related", "../private")]:
            with self.subTest(args=args):
                self.cli(*args, fail=True)

    def test_follow_named_edges_in_both_directions(self):
        result, = self.cli("search", "--related", "speed-or-deliberation", "--type", "pattern")
        self.assertEqual(result["id"], "review-before-commitment")
        self.assertEqual(result["via"], ["backlinks.related_tensions"])
        result, = self.cli("search", "speed", "--related", result["id"],
                           "--type", "tension", "--type", "method")
        self.assertEqual(result["id"], "speed-or-deliberation")
        self.assertEqual(result["via"], ["relationships.related_tensions"])
        self.assertEqual(self.cli("search", "--related", "speed-or-deliberation", "--type", "author"), [])
        source, = self.cli("search", "--related", result["id"], "--type", "source")
        self.assertIn("source_access", source)

    def install(self):
        checkout = self.base / "skill folder"
        self.script = checkout / "scripts/library.py"
        self.script.parent.mkdir(parents=True)
        for path in (ROOT / "scripts").glob("library*.py"):
            shutil.copyfile(path, self.script.parent / path.name)
        library = checkout / "library"
        library.mkdir()
        index = library / "index.json"
        shutil.copyfile(ROOT / "library/index.json", index)
        return index

    def test_selective_read_without_git_project_memory_or_rebuild(self):
        index = self.install()
        key = "speed-or-deliberation"
        record = json.loads(index.read_text())["entries"][key]
        path = index.parent / record["path"]
        path.parent.mkdir()
        shutil.copyfile(ROOT / "library" / record["path"], path)
        (self.product / "library").mkdir()
        (self.product / "library/index.json").write_text("unrelated")

        def snapshot():
            return {p: (p.read_bytes(), p.stat().st_mtime_ns) for p in self.base.rglob("*") if p.is_file()}

        before = snapshot()
        self.assertEqual(self.cli("show", key), {"id": key, **record})
        args = ("search", "confirmation", "--type", "tension")
        self.assertEqual(self.cli(*args), self.cli(*args))
        self.assertEqual(snapshot(), before)
        self.assertFalse(self.home.exists())

    def test_refuse_missing_malformed_or_unsafe_index_and_targets(self):
        index = self.install()
        data = json.loads(index.read_text())
        key = "ab-testing"
        self.assertIn("Missing", self.cli("show", key, fail=True))
        outside = self.base / "outside"
        outside.write_text("Keep separate")
        item = data["entries"][key]
        item["human_reviewed"] = not item["human_reviewed"]
        index.write_text(json.dumps(data))
        self.assertIn("review", self.cli("show", key, fail=True))
        item["human_reviewed"] = not item["human_reviewed"]
        index.write_text(json.dumps(data))
        target = index.parent / data["entries"][key]["path"]
        target.parent.mkdir()
        target.symlink_to(outside)
        self.assertIn("symlink", self.cli("show", key, fail=True))
        data["entries"][key]["path"] = "../outside"
        for value in (data, {"format_version": 2}, {"format_version": 1, "entries": {}}):
            index.write_text(json.dumps(value))
            self.cli("search", "test", fail=True)
        index.write_text("broken JSON")
        self.cli("search", "test", fail=True)
        index.unlink()
        self.cli("show", key, fail=True)
        index.symlink_to(outside)
        self.cli("show", key, fail=True)
        self.assertEqual(outside.read_text(), "Keep separate")
