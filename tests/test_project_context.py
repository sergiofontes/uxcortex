"""Exercise the project CLI in a fresh checkout with synthetic records only."""

import importlib.util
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
CLI = Path("scripts/project.py")


class ProjectContextTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.base = Path(directory.name).resolve()
        self.checkout = self.base / "uxcortex"
        self.user = self.base / "user"
        self.home = self.base / "private memory"
        self.cwd = self.base / "product"
        self.cwd.mkdir()
        self.user.mkdir()
        environment = patch.dict(os.environ, {"HOME": str(self.user), "USERPROFILE": str(self.user),
                                              "UXCORTEX_HOME": str(self.home)})
        environment.start()
        self.addCleanup(environment.stop)
        self.script = self.checkout / CLI
        shutil.copytree(ROOT / "scripts", self.script.parent)
        shutil.copyfile(ROOT / "MANIFESTO.md", self.checkout / "MANIFESTO.md")
        self.project = self.home / "projects" / "sample"
        self.cli("init", "sample", "--goal", "Choose a date.")
        self.fact = dict(kind="fact", topic="business", id="days", text="One day.",
                         source="Ticket guide", revision="v1")
        self.task = dict(kind="task", id="pick", title="Choose dates", status="active",
                         scope="Compare only", progress="Sketched two options.",
                         artifact="Sketch 1", checks="Reviewed order", next="Check the labels.")
        self.decision = dict(kind="decision", id="date", title="Show a date", who="Designer",
                             why="Set expectations", evidence="Guide v1", revisit="Flexible dates")

    def cli(self, *args, data=None, error=False):
        result = subprocess.run([sys.executable, "-B", str(self.script), *args], cwd=self.cwd,
                                input=json.dumps(data) if data is not None else "",
                                text=True, capture_output=True)
        if error:
            self.assertEqual(result.returncode, 2, result)
            self.assertNotIn("Traceback", result.stderr)
            return result.stderr
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def save(self, *records, error=False):
        return self.cli("update", "sample", "--apply", data=records, error=error)

    def snapshot(self):
        return {p.relative_to(self.project): p.read_bytes() for p in self.project.rglob("*") if p.is_file()}

    def resolve(self, *args):
        return json.loads(self.cli("resolve", *args))

    def test_default_home_is_lazy_and_shared_across_installations(self):
        del os.environ["UXCORTEX_HOME"]
        home = self.user / ".uxcortex"
        self.assertEqual(self.resolve("sample"), {"status": "unmatched", "matches": []})
        self.cli("brief", "sample", error=True)
        self.cli("update", "sample", data=[self.fact], error=True)
        self.assertFalse(home.exists())
        self.cli("init", "shared", "--goal", "Continue in a different agent.")
        self.cli("update", "shared", "--apply", data=[self.task])
        self.assertTrue((home / "projects/shared/PROJECT.md").is_file())
        self.assertEqual(json.loads((home / "config.json").read_text()), {})
        second = self.base / "another agent" / "uxcortex"
        shutil.copytree(self.checkout, second)
        self.script = second / CLI
        self.cwd = self.user
        brief = self.cli("brief", "shared", "--task", "pick")
        self.assertIn(self.task["next"], brief)
        self.assertIn((second / "MANIFESTO.md").as_uri(), brief)
        self.assertNotIn(str(self.checkout), brief)
        self.assertFalse((second / "projects").exists())
        self.assertFalse((self.checkout / "projects").exists())

    def test_index_has_only_identity_and_lookup_does_not_read_briefs(self):
        config = self.home / "config.json"
        config.write_text('{"language": "pt"}')
        self.cli("init", "museum", "--name", "Museu de Arte", "--alias", "Exposições",
                 "--alias", "Gallery", "--goal", "Confidential brief.")
        self.save(self.task, self.fact)
        self.assertEqual(config.read_text(), '{"language": "pt"}')
        index = self.home / "index.json"
        expected = json.loads(index.read_text())
        self.assertEqual(expected["museum"], {"name": "Museu de Arte", "id": "museum",
                                              "aliases": ["Exposições", "Gallery"], "repositories": []})
        self.assertNotIn(self.fact["text"], index.read_text())
        self.assertNotIn(self.task["next"], index.read_text())
        index.unlink()
        self.assertIn("reindex", self.cli("resolve", "sample", error=True))
        self.cli("reindex")
        self.assertEqual(json.loads(index.read_text()), expected)
        (self.home / "projects/museum/PROJECT.md").rename(self.base / "stored.md")
        for query in ("MUSEUM", "Museu de Arte", "exposições", "gallery"):
            self.assertEqual(self.resolve(query),
                             {"status": "match", "matches": [{"id": "museum", "name": "Museu de Arte"}]})
        self.assertEqual(self.resolve(), {"status": "unmatched", "matches": []})
        original = index.read_bytes()
        self.cli("reindex", error=True)
        self.assertEqual(original, index.read_bytes())

    def test_conflicting_signals_and_ambiguous_names_require_a_choice(self):
        for project in ("alpha", "beta"):
            self.cli("init", project, "--alias", "Tickets", "--goal", "Private")
        self.assertEqual(self.resolve("tickets")["status"], "ambiguous")
        self.cli("link", "sample", "--role", "web")
        self.assertEqual(self.resolve("unknown")["status"], "conflict")
        conflict = self.resolve("alpha")
        self.assertEqual(conflict["status"], "conflict")
        self.assertEqual({p["id"] for p in conflict["matches"]}, {"alpha", "sample"})
        self.cli("link", "beta", "--role", "web")
        self.assertEqual(self.resolve()["status"], "ambiguous")
        self.assertEqual(list(self.cwd.iterdir()), [])

    def test_monorepo_and_multiple_repositories(self):
        subprocess.run(["git", "init", "-q"], cwd=self.cwd, check=True)
        nested = self.cwd / "apps/store/src"
        nested.mkdir(parents=True)
        sibling = self.cwd / "apps/storefront"
        sibling.mkdir()
        self.cli("init", "store", "--goal", "Store only.")
        self.cli("link", "sample", "--role", "platform")
        self.cli("link", "store", str(nested), "--role", "web", "--scope", "apps/store")
        self.cli("link", "store", "--role", "web", "--scope", "apps/store")
        other = self.base / "mobile"
        other.mkdir()
        self.cli("link", "store", str(other), "--role", "iOS")
        links = json.loads((self.home / "index.json").read_text())["store"]["repositories"]
        self.assertEqual(len(links), 2)
        for path, expected in ((nested, "store"), (sibling, "sample"), (other, "store")):
            result = self.resolve("--path", str(path))
            self.assertEqual(result, {"status": "match", "matches": [{"id": expected, "name": expected}]})
        (self.cwd / "outside").symlink_to(other, target_is_directory=True)
        for scope in ("../mobile", str(nested), "outside"):
            self.cli("link", "sample", "--role", "web", "--scope", scope, error=True)

    def test_remote_match_is_provisional_and_credential_free(self):
        second = self.base / "copy"
        second.mkdir()
        for folder, remote in ((self.cwd, "https://secret:password@Example.org/org/site.git?token=secret#fragment"),
                               (second, "git@example.org:org/site.git")):
            subprocess.run(["git", "init", "-q"], cwd=folder, check=True)
            subprocess.run(["git", "remote", "add", "origin", remote], cwd=folder, check=True)
        self.cli("link", "sample", "--role", "app")
        for path in (self.project / "PROJECT.md", self.home / "index.json"):
            content = path.read_text()
            self.assertIn('"remote": "example.org/org/site"', content)
            for value in ("password", "secret", "token=", "fragment"):
                self.assertNotIn(value, content)
        self.assertEqual(self.resolve("--path", str(second))["status"], "candidate")
        self.cli("link", "sample", str(second), "--role", "app")
        self.assertEqual(self.resolve("--path", str(second))["status"], "match")
        subprocess.run(["git", "remote", "set-url", "origin", "git@example.org:org/other.git"],
                       cwd=second, check=True)
        self.assertEqual(self.resolve("--path", str(second))["status"], "conflict")

    def test_unsafe_home_and_redirected_index(self):
        index = self.home / "index.json"
        outside = self.base / "index"
        index.rename(outside)
        index.symlink_to(outside)
        before = outside.read_bytes()
        self.cli("reindex", error=True)
        self.cli("init", "unsafe", "--goal", "No", error=True)
        self.assertEqual(outside.read_bytes(), before)
        redirected = self.base / "redirect"
        redirected.symlink_to(self.home, target_is_directory=True)
        for override in ("relative", str(self.checkout / "records"), str(redirected)):
            os.environ["UXCORTEX_HOME"] = override
            self.cli("init", "unsafe", "--goal", "No", error=True)
        self.assertFalse((self.cwd / "relative").exists())
        self.assertFalse((self.checkout / "records").exists())

    def test_conversation_and_local_only(self):
        self.assertIn((self.checkout / "MANIFESTO.md").as_uri(), self.cli("brief", "sample"))
        self.assertFalse((self.checkout / "projects").exists())
        self.assertEqual(list(self.cwd.iterdir()), [])
        for folder in ("context", "tasks", "decisions", "changes"):
            self.assertTrue((self.project / folder).is_dir())
        self.cli("init", "sample", "--goal", "Different", error=True)
        self.cli("init", "second", "--goal", "Something else.")
        self.assertNotIn("Something else", self.cli("brief", "sample"))
        shutil.copyfile(ROOT / ".gitignore", self.checkout / ".gitignore")
        subprocess.run(["git", "init", "-q"], cwd=self.checkout, check=True)
        subprocess.run(["git", "check-ignore", "-q", "projects/sample/PROJECT.md"],
                       cwd=self.checkout, check=True)

    def test_preview_and_scoped_resume(self):
        original = self.snapshot()
        preview = self.cli("update", "sample", data=[self.task, self.fact])
        self.assertIn("One day.", preview)
        self.assertEqual(original, self.snapshot())
        notes = self.project / "PROJECT.md"
        notes.write_text(notes.read_text().replace("## Project notes", "## Project notes\n\nKeep this."))
        other = dict(self.fact, topic="research", text="Participant summary.")
        self.save(self.task, self.fact, other)
        before = self.snapshot()
        summary = self.cli("brief", "sample", "--task", "pick", "--topic", "business")
        self.assertIn("Keep this.", summary)
        self.assertIn("tasks/pick.md", summary)
        self.assertIn("Sketch 1", summary)
        self.assertIn("One day.", summary)
        self.assertNotIn("Participant summary.", summary)
        self.save(self.task, self.fact, other)
        self.assertEqual(before, self.snapshot())

    def test_idea_can_pause_and_resume_with_a_question(self):
        report = dict(kind="report", topic="audience", id="friends", text="Friends lose track of expenses.",
                      source="Designer conversation", revision="First exchange")
        hypothesis = dict(kind="hypothesis", topic="research", id="categories",
                          text="Categories may be confusing.", source="Agent interpretation",
                          revision="First exchange")
        task = dict(kind="task", id="onboarding", title="Understand expenses", status="waiting",
                    scope="Understand current behavior", progress="Recorded the designer's account.",
                    checks="No study yet.", question="How do people review purchases?",
                    next="Ask about the last purchase.")
        original = self.snapshot()
        self.cli("update", "sample", data=[report, hypothesis, task])
        self.assertEqual(original, self.snapshot())
        self.save(report, hypothesis, task)
        index = self.cli("brief", "sample")
        self.assertIn(task["question"], index)
        self.assertNotIn(hypothesis["text"], index)
        self.assertFalse((self.project / "context/ENGINEERING.md").exists())
        brief = self.cli("brief", "sample", "--task", "onboarding", "--topic", "audience", "--topic", "research")
        for record in (report, hypothesis):
            self.assertIn(record["text"], brief)
            self.assertIn(record["kind"].capitalize(), brief)
            self.assertIn(record["source"], brief)
        answered = dict(task, status="active", progress="They compare receipts.", next="Check a receipt.")
        del answered["question"]
        follow_up = dict(report, id="receipts", text="Receipts are kept in a folder.", revision="Follow-up")
        self.save(follow_up, answered)
        resumed = self.cli("brief", "sample", "--task", "onboarding", "--topic", "audience")
        self.assertIn(follow_up["text"], resumed)
        self.assertNotIn(task["question"], resumed)
        self.assertIn(task["question"], (self.project / "tasks/onboarding.md").read_text())

    def test_existing_product_preserves_competing_accounts(self):
        report = dict(kind="report", topic="design", id="support", text="Price appears first.",
                      source="Support team", revision="November interview")
        observation = dict(kind="observation", topic="design", id="checkout",
                           text="Date appears first.", source="Checkout, individual tickets", revision="v3")
        constraint = dict(kind="constraint", topic="engineering", id="payment",
                          text="Payment requires a date.", source="Payment contract", revision="v2")
        self.save(report, observation, constraint, self.fact)
        brief = self.cli("brief", "sample", "--topic", "design", "--topic", "engineering", "--topic", "business")
        for record in (report, observation, constraint, self.fact):
            self.assertIn(record["text"], brief)
            self.assertIn(record["source"], brief)
            self.assertIn(record["revision"], brief)
        self.assertFalse(any((self.project / "decisions").iterdir()))
        before = self.snapshot()
        self.save(dict(report, kind="fact"), error=True)
        self.assertEqual(before, self.snapshot())
        previous = {key: observation[key] for key in ("text", "source", "revision")}
        revised = dict(observation, text="Date and price appear together.", revision="v4", previous=previous)
        self.save(revised)
        self.save(revised)
        updated = self.cli("brief", "sample", "--topic", "design")
        self.assertIn(report["text"], updated)
        self.assertEqual(updated.count(revised["text"]), 1)
        self.assertNotIn(observation["text"], updated)

    def test_existing_unlabelled_fact_can_be_imported_again(self):
        topic = self.project / "context/BUSINESS.md"
        original = ("# Business\n\n<!-- fact days -->\n### days\n\nOne day.\n\n"
                    "- **Source** Ticket guide\n- **Revision** v1\n<!-- end fact days -->\n")
        topic.write_text(original)
        self.save(self.fact)
        self.assertEqual(topic.read_text(), original)
        previous = {key: self.fact[key] for key in ("text", "source", "revision")}
        self.save(dict(self.fact, text="Two days.", revision="v2", previous=previous))
        self.assertIn("Two days.", topic.read_text())

    def test_import_revision_and_local_conflict(self):
        self.save(self.fact)
        previous = {k: self.fact[k] for k in ("text", "source", "revision")}
        new = dict(self.fact, text="A whole week.", revision="v2", previous=previous)
        self.save(dict(new, revision="v1"), error=True)
        self.save(dict(new, source="Another guide"), error=True)
        self.save(new)
        self.save(new)
        topic = self.project / "context/BUSINESS.md"
        self.assertEqual(topic.read_text().count("A whole week."), 1)
        self.assertNotIn("One day.", topic.read_text())
        self.save(self.fact, error=True)
        topic.write_text(topic.read_text().replace("A whole week.", "Local exception."))
        before = self.snapshot()
        next_rev = dict(new, revision="v3", previous=dict(previous, text=new["text"], revision="v2"))
        self.save(self.task, next_rev, error=True)
        self.assertEqual(before, self.snapshot())

    def test_batch_duplicates_and_topic_boundaries(self):
        topics = ("audience", "business", "design", "engineering", "research")
        facts = [dict(self.fact, topic=topic, text=f"Summary for {topic}.") for topic in topics]
        self.save(*facts, facts[0])
        audience = self.project / "context/AUDIENCE.md"
        self.assertEqual(audience.read_text().count("Summary for audience."), 1)
        summary = self.cli("brief", "sample", "--topic", "business", "--topic", "engineering")
        for topic in topics:
            self.assertIn(f"context/{topic.upper()}.md", summary)
            self.assertEqual(f"Summary for {topic}." in summary, topic in ("business", "engineering"))
        self.save(self.task, dict(self.task, next="Different"), error=True)
        self.assertFalse((self.project / "tasks/pick.md").exists())

    def test_interrupted_update_restores_replaced_decision(self):
        self.save(self.decision)
        before = self.snapshot()
        spec = importlib.util.spec_from_file_location("local_project", self.script)
        helper = importlib.util.module_from_spec(spec)
        with patch.object(sys, "path", [str(self.script.parent), *sys.path]):
            spec.loader.exec_module(helper)
        project = helper.Project("sample")
        replacement = dict(self.decision, title="Show a range", id="range", replaces="date")
        real_write = helper.write_file

        def fail_index_write(path, text):
            if path.name == "PROJECT.md":
                raise OSError("Cannot write index")
            real_write(path, text)

        with patch.object(helper, "write_file", fail_index_write):
            with self.assertRaises(OSError):
                project.update(project.read("PROJECT.md"), [replacement], apply=True)
        self.assertEqual(before, self.snapshot())
        self.assertFalse((self.project / ".updating").exists())

    def test_supersession_is_linked_and_preserves_history(self):
        self.save(self.decision)
        replacement = dict(self.decision, title="Show a range", id="range", replaces="date")
        self.save(replacement)
        self.save(replacement)
        brief = self.cli("brief", "sample")
        self.assertNotIn("decisions/date.md", brief)
        self.assertIn("decisions/range.md", brief)
        old = (self.project / "decisions/date.md").read_text()
        self.assertIn("Set expectations", old)
        self.assertIn("(range.md)", old)
        self.assertIn("(date.md)", (self.project / "decisions/range.md").read_text())
        self.save(dict(replacement, id="other"), error=True)
        self.save(dict(replacement, replaces="range"), error=True)
        self.save(dict(self.decision, why="Overwrite history"), error=True)

    def test_handoff_and_closing_work(self):
        change = dict(kind="change", id="rate", title="New pricing", status="open",
                      source="Price list", revision="v2", impact="New fee", recheck="Verify total")
        self.save(self.task, change)
        self.assertIn("Verify total", self.cli("brief", "sample"))
        self.save(dict(self.task, status="waiting", progress="Checked labels.", next="Designer chooses."))
        self.assertIn("Waiting", self.cli("brief", "sample"))
        summary = self.cli("brief", "sample", "--task", "pick")
        self.assertIn("Designer chooses.", summary)
        self.assertNotIn("Sketched two options.", summary)
        self.assertIn("Sketched two options.", (self.project / "tasks/pick.md").read_text())
        self.save(dict(self.task, status="done"), dict(change, status="resolved", recheck="Total verified"))
        summary = self.cli("brief", "sample")
        self.assertNotIn("tasks/pick.md", summary)
        self.assertNotIn("changes/rate.md", summary)
        self.assertIn("Total verified", (self.project / "changes/rate.md").read_text())

    def test_invalid_batch_cannot_write(self):
        before = self.snapshot()
        for invalid in (dict(self.fact, id="../../escape"), dict(self.fact, topic="../escape"),
                        dict(self.task, status="unknown"), dict(self.fact, revision=""),
                        dict(self.task, title="Bad\n# title"), dict(self.task, typo="a"), {}):
            self.save(self.decision, invalid, error=True)
        self.cli("init", "../other", "--goal", "No", error=True)
        self.cli("brief", "sample", "--task", "../other", error=True)
        self.assertEqual(before, self.snapshot())

    def test_refuse_redirected_files_and_directories(self):
        outside = self.checkout / "original.md"
        outside.write_text("Private")
        (self.project / "context/BUSINESS.md").symlink_to(outside)
        self.save(self.fact, error=True)
        self.assertNotIn("Private", self.cli("brief", "sample"))
        self.cli("brief", "sample", "--topic", "business", error=True)
        self.assertEqual(outside.read_text(), "Private")
        (self.project.parent / "alias").symlink_to(self.project, target_is_directory=True)
        self.cli("brief", "alias", error=True)


if __name__ == "__main__":
    unittest.main()
