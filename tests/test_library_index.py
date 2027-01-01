"""Exercise both Library views, editorial boundaries and publication failures."""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
try:
    import library_index
finally:
    sys.path.pop(0)


class LibraryIndexTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.root = self.base / "uxcortex"
        self.library = self.root / "library"
        self.home = self.base / "private"
        self.env = dict(os.environ, HOME=str(self.base), USERPROFILE=str(self.base),
                        UXCORTEX_HOME=str(self.home))
        (self.root / "scripts").mkdir(parents=True)
        for path in (ROOT / "scripts").glob("library*.py"):
            shutil.copyfile(path, self.root / "scripts" / path.name)
        self.discipline = self.write("disciplines/forms", "discipline")
        self.concept = self.write("concepts/labels", "concept", "disciplines: [forms]")

    def write(self, path, kind, fields="", body="An introduction.", review=False):
        source = self.library / (path + ".md")
        source.parent.mkdir(parents=True, exist_ok=True)
        status = ("review_status: reviewed\nhuman_reviewed: true\nreviewed_by: Sam\nreviewed_on: 2026-11-26"
                  if review else "review_status: draft\nhuman_reviewed: false")
        link = "../" * path.count("/") + "README.md#" + source.stem
        name = "name" if kind == "author" else "title"
        source.write_text(f"---\nid: {source.stem}\ntype: {kind}\n{name}: {source.stem.title()}\n"
                          f"{fields}\n{status}\n---\n\n# Example\n\n{body}\n\n"
                          f"[See related entries]({link})\n", encoding="utf-8")
        return source

    def run_index(self, *args, fail=False, root=None):
        command = [sys.executable, str((root or self.root) / "scripts/library.py"), "index", *args]
        result = subprocess.run(command, cwd=self.base, capture_output=True, env=self.env, text=True)
        self.assertEqual(result.returncode, 2 if fail else 0, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stderr if fail else result.stdout

    def entries(self):
        data = json.loads((self.library / "index.json").read_text(encoding="utf-8"))
        self.assertEqual(data["format_version"], 1)
        return data["entries"]

    def snapshot(self):
        return {p.relative_to(self.root): (p.read_bytes(), p.stat().st_mtime_ns)
                for p in self.root.rglob("*") if p.is_file()}

    def test_shipped_indexes_are_current(self):
        self.run_index("--check", root=ROOT)

    def test_graph_has_only_declared_edges_and_preserves_editorial_fields(self):
        for name in ("zoe", "alex"):
            self.write("authors/" + name, "author")
        self.write("sources/guide-2020", "source",
                   'citation: "Guide: 2020"\nsource_access: partial\nlocator: p. 6')
        self.write("works/books/guide", "work",
                   "format: book\nauthors: [zoe, alex]\nconcepts: [labels]\nsource_access: partial\n"
                   "edition_consulted: null\nsources: [guide-2020]")
        pattern = self.write("patterns/action", "pattern", """concepts:
  - labels
aliases: ["Submit, then wait", 'Writer''s action']
questions:
  - Can I undo it?
applies_when: [Undo is costly.]
limitations: [A pause interrupts work.]""",
                             "<!-- Skip this. -->\n\nA **clear** [action](../disciplines/forms.md)\n"
                             "helps.\n\n### 01. Conditions\n\n> Who sees it?", review=True)
        self.write("insights/change", "insight", 'summary: "A shorter description."',
                   "A long paragraph.\n\n### 01. Origin\n\n> Why?\n\n### 05. Review question\n\n> What changed?")
        original = pattern.read_bytes()
        self.assertIn("drafts have discovery gaps", self.run_index())
        data = self.entries()
        self.assertEqual(data["forms"]["backlinks"], {"disciplines": ["labels"]})
        self.assertEqual(data["labels"]["backlinks"], {"concepts": ["action", "guide"]})
        self.assertEqual(data["guide"]["relationships"]["authors"], ["zoe", "alex"])
        self.assertIsNone(data["guide"]["edition_consulted"])
        self.assertEqual(data["zoe"]["name"], "Zoe")
        self.assertEqual(data["guide-2020"]["locator"], "p. 6")
        self.assertIsNone(data["guide-2020"]["guiding_question"])
        self.assertEqual(data["action"]["summary"], "A clear action helps.")
        self.assertEqual(data["action"]["guiding_question"], "Who sees it?")
        self.assertEqual(data["action"]["questions"], ["Can I undo it?"])
        self.assertEqual(data["action"]["aliases"], ["Submit, then wait", "Writer's action"])
        self.assertEqual(data["action"]["reviewed_by"], "Sam")
        self.assertEqual(data["change"]["summary"], "A shorter description.")
        self.assertEqual(data["change"]["guiding_question"], "What changed?")
        self.assertEqual(pattern.read_bytes(), original)
        self.assertEqual(data["guide"]["path"], "works/books/guide.md")
        page = (self.library / "README.md").read_text()
        self.assertIn('[Guide](works/books/guide.md) by [Zoe]', page)
        self.assertIn('[Action](patterns/action.md)', page.split('<a id="labels">')[1].split('<a id=')[0])

    def test_read_only_check_updates_and_removal(self):
        before = self.snapshot()
        self.assertIn("stale", self.run_index("--check", fail=True))
        self.assertEqual(self.snapshot(), before)
        self.run_index()
        current = self.snapshot()
        self.run_index("--check")
        self.run_index()
        self.assertEqual(self.snapshot(), current)
        self.write("concepts/labels", "concept", "disciplines: [forms]", "Changed.")
        stale = self.snapshot()
        self.assertIn("README.md", self.run_index("--check", fail=True))
        self.assertEqual(self.snapshot(), stale)
        self.run_index()
        self.assertEqual(self.entries()["labels"]["summary"], "Changed.")
        self.concept.unlink()
        self.run_index()
        self.assertEqual(set(self.entries()), {"forms"})
        self.assertEqual(self.entries()["forms"]["backlinks"], {})
        self.assertNotIn("labels", (self.library / "README.md").read_text())

    def test_invalid_entries_preserve_the_previous_pair(self):
        self.run_index()
        for fields, message in [
            ("concepts: [absent]", "missing"), ("concepts: [forms]", "expected concept"),
            ("concepts: [labels, labels]", "duplicate item"), ("authors: [labels]", "unsupported"),
            ("id: copy", "duplicate key"), ("questions: text", "list of strings"),
            ("concepts: [labels", "unterminated list"), ("backlinks: []", "unsupported"),
            ("aliases:", "expected list items"),
        ]:
            with self.subTest(fields=fields):
                self.write("patterns/action", "pattern", fields)
                before = self.snapshot()
                self.assertIn(message, self.run_index(fail=True))
                self.assertEqual(self.snapshot(), before)
        self.write("patterns/action", "pattern", review=True)
        self.assertIn("discovery", self.run_index(fail=True))
        self.write("patterns/action", "pattern", body="[Link](../concepts/labels.md#missing)")
        self.assertIn("missing anchor", self.run_index(fail=True))
        self.write("patterns/action", "pattern", body="[Link](../concepts/gone.md)")
        self.assertIn("broken link", self.run_index(fail=True))

    def test_stable_identifiers_and_footer(self):
        duplicate = self.write("patterns/labels", "pattern")
        self.assertIn("duplicate ID", self.run_index(fail=True))
        duplicate.unlink()
        original = self.concept.read_text()
        self.concept.write_text(original.replace("id: labels", "id: changed"))
        self.assertIn("filename", self.run_index(fail=True))
        self.concept.write_text(original.replace("#labels", "#forms"))
        self.assertIn("README.md#labels", self.run_index(fail=True))
        self.concept.write_text(original.replace("title: Labels", "title: New title"))
        self.run_index()
        self.assertIn('<a id="labels">', (self.library / "README.md").read_text())

    def test_git_membership_and_private_files(self):
        subprocess.run(["git", "init", "-q"], cwd=self.root, env=self.env, check=True)
        subprocess.run(["git", "add", "--", "library"], cwd=self.root, env=self.env, check=True)
        self.write("patterns/private", "pattern", body="Not for distribution")
        self.home.mkdir()
        (self.home / "private.md").write_text("Local records")
        self.run_index()
        self.assertEqual(set(self.entries()), {"forms", "labels"})
        self.assertNotIn("private", (self.library / "README.md").read_text())
        self.assertEqual(list(self.home.iterdir()), [self.home / "private.md"])
        misplaced = self.write("concpets/typo", "concept", "disciplines: [forms]")
        subprocess.run(["git", "add", "--", str(misplaced)], cwd=self.root, env=self.env, check=True)
        self.assertIn("unknown Library directory", self.run_index("--check", fail=True))

    def test_refuse_symlinks_and_overlapping_memory(self):
        outside = self.base / "outside.md"
        outside.write_text("Keep this unchanged.")
        self.concept.unlink()
        self.concept.symlink_to(outside)
        self.assertIn("symlink", self.run_index(fail=True))
        self.concept.unlink()
        (self.library / "README.md").symlink_to(outside)
        self.assertIn("symlink", self.run_index(fail=True))
        self.assertEqual(outside.read_text(), "Keep this unchanged.")
        self.env["UXCORTEX_HOME"] = str(self.library / "disciplines")
        self.assertIn("private", self.run_index(fail=True))

    def test_failed_second_replacement_restores_both_outputs(self):
        self.run_index()
        previous = {p.name: p.read_bytes() for p in (self.library / "README.md", self.library / "index.json")}
        replace = os.replace

        def fail_second(source, target):
            if target.name == "README.md":
                raise OSError("simulated failure")
            replace(source, target)

        with patch.object(os, "replace", side_effect=fail_second), self.assertRaises(OSError):
            library_index.publish(self.library, {name: b"new" for name in previous}, check=False)
        self.assertEqual(previous, {name: (self.library / name).read_bytes() for name in previous})
