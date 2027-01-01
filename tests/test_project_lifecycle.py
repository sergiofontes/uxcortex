"""Recovery, evaluation, provenance and selective resumption in private synthetic homes."""

import json
import os
import shutil
import subprocess
import sys

from test_decisions import DecisionFixture


class LifecycleTest(DecisionFixture):
    def crash(self):
        self.save(self.fact, dict(self.choice, based_on=[self.evidence_ref()]))
        data = self.revised_fact()
        preview = self.preview(self.base_revision("--topic", "business"), data)
        code = """
import json, os, sys
sys.path.insert(0, sys.argv[1])
import project
save = project.write_file
def interrupt(path, text):
    save(path, text)
    if path.name == "BUSINESS.md":
        os._exit(17)
project.write_file = interrupt
project.Project("sample").update([json.loads(sys.argv[2])], True, sys.argv[3])
"""
        run = subprocess.run([sys.executable, "-B", "-c", code, str(self.script.parent),
                              json.dumps(data), self.revision(preview)], cwd=self.cwd)
        self.assertEqual(run.returncode, 17)

    def test_hard_stop_then_recovery_and_retry(self):
        self.crash()
        self.assertIn("recover", self.cli("brief", "sample", error=True))
        self.assertIn("recover", self.cli("check", "sample", error=True))
        self.assertIn("Restored", self.cli("recover", "sample"))
        self.assertIn("No pending", self.cli("recover", "sample"))
        self.assertIn("One day.", self.brief("--topic", "business"))
        self.cli("check", "sample")
        self.save(self.revised_fact())
        self.assertIn("Needs review", self.brief())
        self.cli("check", "sample")

    def test_recovery_refuses_divergent_content(self):
        self.crash()
        (self.project / "context/BUSINESS.md").write_text("Independent edit")
        before = self.snapshot()
        self.cli("recover", "sample", error=True)
        self.assertEqual(before, self.snapshot())

    def test_check_detects_missed_review_archive_and_summary_drift(self):
        self.save(self.fact, dict(self.choice, based_on=[self.evidence_ref()]))
        old = self.path.read_text()
        summary = self.project / "PROJECT.md"
        old_summary = summary.read_text()
        self.save(self.revised_fact())
        self.path.write_text(old)
        self.assertIn("summary", self.cli("check", "sample", error=True))
        summary.write_text(old_summary)
        self.assertIn("Stale based on", self.cli("check", "sample", error=True))
        (self.project / "history/evidence/business--days.json").unlink()
        self.assertIn("history", self.cli("check", "sample", error=True))

    def test_private_memory_and_product_must_be_separate(self):
        subprocess.run(["git", "init", "-q"], cwd=self.cwd, check=True)
        os.environ["UXCORTEX_HOME"] = str(self.cwd / "memory")
        self.cli("init", "demo", "--goal", "Private", error=True)
        self.assertFalse((self.cwd / "memory").exists())
        os.environ["UXCORTEX_HOME"] = str(self.home)
        self.cli("link", "sample", str(self.base), "--role", "repo", error=True)
        preview = self.preview(self.base_revision(), self.task)
        subprocess.run(["git", "init", "-q"], cwd=self.home, check=True)
        self.apply(preview, self.task, error=True)
        self.assertFalse((self.project / "tasks/pick.md").exists())

    def test_stale_link_never_opens_a_brief(self):
        self.cli("link", "sample", "--role", "web")
        header = self.project / "PROJECT.md"
        prefix, block, rest = header.read_text().split("```")
        data = json.loads(block.removeprefix("json"))
        data["repositories"] = []
        header.write_text(prefix + "```json\n" + json.dumps(data, indent=2) + "\n```" + rest)
        for command in (("resolve",), ("brief", "sample")):
            self.assertIn("reindex", self.cli(*command, error=True))
        self.cli("reindex")
        self.assertEqual(self.resolve()["status"], "unmatched")

    def test_edit_unlink_archive_restore_with_intervening_changes(self):
        self.save(self.task)
        old = self.base_revision()
        self.cli("link", "sample", "--role", "storefront")
        self.assertIn("storefront", self.brief("--bindings"))
        self.cli("edit", "sample", "--name", "Stale", "--base", old, error=True)
        self.cli("edit", "sample", "--name", "Passes", "--goal", "Allow entry.",
                 "--alias", "venue", "--base", self.base_revision())
        self.cli("unlink", "sample", str(self.cwd), "--base", self.base_revision())
        self.assertEqual(self.resolve()["status"], "unmatched")
        self.assertEqual(self.resolve("venue")["matches"][0]["name"], "Passes")
        self.cli("archive", "sample", "--base", self.base_revision())
        self.cli("reindex")
        self.assertEqual(self.resolve("venue")["status"], "unmatched")
        self.assertIn("Archived", self.brief())
        self.save(self.fact, error=True)
        self.cli("restore", "sample", "--base", self.base_revision())
        self.assertEqual(self.resolve("venue")["status"], "match")
        self.assertIn("Allow entry.", self.brief())
        self.assertIn(self.task["progress"], self.brief("--task", "pick"))

    def test_outcome_correction_is_not_a_change_of_choice(self):
        expected = dict(self.choice, expected_outcome="At least four correct.")
        study = dict(self.fact, kind="observation", text="Five correct.")
        observation = dict(kind="decision-update", id="date", observed_outcome=study["text"],
                           observed_in=[self.evidence_ref()], evaluation="supported",
                           learning="The tested guests understood the date.")
        self.save(expected, study)
        self.save(observation)
        self.assertIn("Evaluation — supported", self.brief())
        change = dict(study, revision="v2", text="One correct.",
                      previous={k: study[k] for k in ("text", "revision", "source")})
        self.save(change)
        brief = self.brief()
        self.assertIn("Evaluation — needs-recheck", brief)
        self.assertIn("Active", brief)
        self.assertNotIn("Needs review", brief)
        self.cli("check", "sample")
        self.save(dict(kind="decision-update", id="date", evaluation="pending"), error=True)
        self.save(dict(observation, evaluation="contradicted", observed_outcome="One correct."), error=True)
        self.save(dict(observation, observed_outcome="One correct.", observed_in=[self.evidence_ref(2)],
                       evaluation="contradicted", learning="The prediction failed in this sample."))
        self.assertIn("Evaluation — contradicted", self.brief())
        self.assertIn("Five correct.", self.brief("--decision", "date"))
        self.assertNotIn("needs-recheck", self.brief())
        self.cli("check", "sample")

    def test_release_requires_matching_reference_and_preserves_history(self):
        self.save(self.fact, dict(self.choice, based_on=[self.evidence_ref()]))
        new = dict(self.fact, id="terms", source="Published terms")
        review = dict(self.review, status="active", why="The published terms now replace the guide.",
                      based_on=[dict(self.evidence_ref(), id="terms")])
        self.save(review, new, error=True)
        self.save(dict(review, release_evidence=[self.evidence_ref(2)]), new, error=True)
        self.save(dict(review, release_evidence=[self.evidence_ref()]), new)
        self.save(self.revised_fact())
        self.assertIn("Active", self.brief())
        self.assertIn("**Release evidence**", self.path.read_text())
        self.cli("check", "sample")

    def test_material_citation_changes_between_installations_and_before_apply(self):
        library = self.install_library()
        entry = library / "methods/usability-testing.md"
        record = dict(self.choice, library=["usability-testing"])
        preview = self.preview(self.base_revision(), record)
        old = entry.read_text()
        entry.write_text(old.replace("Example.", "Correction."))
        self.assertIn("stale preview", self.apply(preview, record, error=True))
        self.save(record)
        options = ("--decision", "date", "--check-library")
        self.assertIn('"unchanged"', self.brief(*options))
        second = self.base / "other"
        shutil.copytree(self.checkout, second)
        self.script = second / "scripts/project.py"
        (second / "library/methods/usability-testing.md").write_text(old)
        before = self.snapshot()
        self.assertIn('"changed"', self.brief(*options))
        (second / "library/index.json").unlink()
        self.assertIn('"unavailable"', self.brief(*options))
        self.assertEqual(before, self.snapshot())

    def test_search_and_focused_resume_across_installations(self):
        labels = ["feature:dates", "flow:checkout", "audience:guests", "platform:web"]
        self.save(dict(self.task, tags=labels), dict(self.fact, tags=labels),
                  dict(self.fact, id="extra", text="Unrelated account."),
                  dict(self.choice, related_tasks=["pick"], tags=labels, artifacts=["Web component v1"]))
        second = self.base / "agent"
        shutil.copytree(self.checkout, second)
        self.script = second / "scripts/project.py"
        def search(*args):
            return json.loads(self.cli("search", "sample", *args))
        result = search("--feature", "dates", "--platform", "web", "--flow", "checkout",
                        "--audience", "guests", "--limit", "2")
        self.assertEqual(result["total"], 3)
        self.assertEqual(len(result["matches"]), 2)
        self.assertEqual(search("--feature", "dates", "--offset", "2")["matches"][0]["kind"], "task")
        self.assertEqual(search("--artifact", "component")["total"], 1)
        self.assertEqual(search("--artifact", "Sketch", "--kind", "decision")["total"], 1)
        self.assertEqual(search("day", "--kind", "evidence")["total"], 1)
        self.assertEqual(search("--older-than", "1")["total"], 0)
        brief = self.brief("--focus", "--evidence", "business/days")
        self.assertIn("One day.", brief)
        self.assertNotIn("Unrelated account.", brief)
        self.assertNotIn(self.task["title"], brief)
        self.save(self.revised_fact())
        self.preview(self.revision(brief), self.revised_fact(), error=True)
        self.assertEqual(search("--kind", "evidence", "--audience", "guests")["total"], 1)
        self.cli("check", "sample")

    def test_carrying_forward_a_citation_does_not_rewrite_its_edition(self):
        library = self.install_library()
        self.save(dict(self.choice, library=["usability-testing"]))
        entry = library / "methods/usability-testing.md"
        entry.write_text(entry.read_text().replace("Example.", "Revised."))
        update = dict(self.progress, library=["usability-testing", "guide"])
        self.save(update)
        options = ("--decision", "date", "--check-library")
        self.assertIn('"usability-testing": "changed"', self.brief(*options))
        self.save(dict(update, library_notes={"usability-testing": "Reassessed against revised passage."}))
        self.assertIn('"usability-testing": "unchanged"', self.brief(*options))

    def test_older_project_and_citations_upgrade_only_after_an_authorized_write(self):
        self.install_library()
        self.save(dict(self.choice, library=["usability-testing"]))
        path = self.project / "PROJECT.md"
        path.write_text(path.read_text().replace('"format_version": 4', '"format_version": 3'))
        self.path.write_text("".join(row for row in self.path.read_text().splitlines(keepends=True)
                                     if not row.startswith("- **Library revisions**")))
        before = self.snapshot()
        self.assertIn('"unversioned"', self.brief("--decision", "date", "--check-library"))
        self.assertEqual(before, self.snapshot())
        self.save(self.progress)
        self.assertIn('"format_version": 4', path.read_text())

    def test_one_source_can_invalidate_both_the_premise_and_the_observation(self):
        self.save(self.fact, dict(self.choice, based_on=[self.evidence_ref()], expected_outcome="One day."))
        self.save(dict(self.progress, observed_outcome="One day.", observed_in=[self.evidence_ref()]))
        self.save(self.revised_fact())
        self.assertIn("Needs review", self.brief())
        self.assertIn("Evaluation — needs-recheck", self.brief())
        self.save(dict(self.review, status="active", based_on=[self.evidence_ref(2)]))
        self.assertIn("Evaluation — needs-recheck", self.brief())
        self.assertIn("Active", self.brief())
        self.cli("check", "sample")
