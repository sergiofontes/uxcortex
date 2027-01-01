"""Exercise the decision lifecycle through the same preview and apply protocol as agents."""

import subprocess
import sys

from test_project_context import ProjectFixture


class DecisionFixture(ProjectFixture):
    def setUp(self):
        super().setUp()
        self.question = dict(kind="decision", id="date", status="open", question="How should we show validity?")
        self.choice = dict(kind="decision", id="date", status="active", choice="Display the entry date",
                           who="Designer", why="The ticket covers one day.")
        self.review = dict(kind="review", id="date", status="needs-review", who="Designer",
                           why="Reconsider the entry policy.")
        self.progress = dict(kind="decision-update", id="date", implementation="partial",
                             phase="execution", artifacts=["Web checkout, release 4"])
        self.path = self.project / "decisions/date.md"

    def brief(self, *args):
        return self.cli("brief", "sample", *args)

    def install_library(self):
        library = self.checkout / "library"
        for folder, key, fields in [
            ("sources", "guide", "type: source\ncitation: Test guide\nsource_access: full"),
            ("methods", "usability-testing", "type: method\nsources: [guide]"),
        ]:
            (library / folder).mkdir(parents=True)
            (library / folder / f"{key}.md").write_text(
                f"---\nid: {key}\ntitle: {key}\n{fields}\nreview_status: draft\nhuman_reviewed: false\n---\n"
                f"# {key}\n\nExample.\n\n[See related entries](../README.md#{key})\n")
        subprocess.run([sys.executable, str(self.script.with_name("library.py")), "index"],
                       cwd=self.cwd, check=True, capture_output=True)
        return library


class DecisionTest(DecisionFixture):
    def test_question_to_implementation_and_evaluation_keeps_history(self):
        self.install_library()
        self.save(dict(self.question, phase="discovery", intent="Avoid invalid bookings",
                       context="Families plan ahead.", constraints=["Small screens"],
                       assumptions=["Guests know their date"], next="Inspect the policy.",
                       related_tasks=["pick"]), self.task)
        start = self.path.read_text()
        self.assertIn("## Open design questions", self.brief())
        self.assertNotIn("## Current decisions", self.brief())
        self.assertIn("Inspect the policy.", self.brief())
        explore = dict(kind="decision", id="date", status="open", phase="exploration",
                       question="Which dates matter before payment?", tensions=["Speed versus certainty"],
                       alternatives=["Show one date", "Show a date range"], criteria=["Correct predictions"],
                       recommendation="Compare both versions", library=["usability-testing"])
        self.save(explore)
        self.save(explore)
        self.assertEqual(self.path.read_text().count("Compare both versions"), 1)
        self.assertNotIn("**Choice**", self.path.read_text())
        self.assertIn("Which dates matter", self.brief())
        self.save(dict(self.choice, phase="convergence", expected_outcome="Guests know the valid day.",
                       consequences=["Larger date label"], implementation="not-started",
                       revisit="Validity changes."))
        self.save(self.progress)
        self.assertIn("Implementation — partial", self.brief())
        self.save(dict(self.progress, implementation="implemented", artifacts=["Web and app v5"]))
        self.save(dict(kind="decision-update", id="date", phase="evaluation",
                       observed_outcome="Four visitors identified the day.", observed_in=[self.evidence_ref()]),
                  self.fact)
        summary = self.brief()
        self.assertNotIn("## Open design questions", summary)
        for value in ("Active", "Phase — evaluation", "Implementation — implemented", self.choice["choice"],
                      "tasks/pick.md", "Validity changes."):
            self.assertIn(value, summary)
        self.assertNotIn("Compare both versions", summary)
        detail = self.brief("--decision", "date")
        for value in (start, "Show a date range", "Compare both versions", "usability-testing",
                      "Guests know the valid day.", "Four visitors", "Web checkout", "Web and app"):
            self.assertIn(value, detail)
        self.save(self.review)
        self.save(dict(kind="decision-update", id="date", phase="exploration",
                       alternatives=["Show both dates"], recommendation="Test a date range."))
        reviewing = self.brief()
        for value in ("Needs review", self.review["why"], "Implementation — implemented",
                      "Phase — exploration", self.choice["choice"]):
            self.assertIn(value, reviewing)
        self.assertIn("Test a date range.", self.brief("--decision", "date"))
        self.save(dict(self.review, status="active", why="The entry policy stays unchanged."))
        self.assertNotIn("Needs review", self.brief())
        self.assertIn("Four visitors", self.path.read_text())

    def test_library_contribution_stays_local_and_history_survives_a_missing_entry(self):
        library = self.install_library()
        index = library / "index.json"
        before = index.read_bytes()
        note = "Verification inspired a check of the guest's predicted visit date."
        item = dict(self.choice, library=["usability-testing"], library_notes={"usability-testing": note},
                    based_on=[self.evidence_ref()])
        preview = self.preview(self.base_revision(), self.fact, item)
        self.assertIn(note, preview)
        self.assertFalse(self.path.exists())
        self.apply(preview, self.fact, item)
        self.save(self.progress)
        self.assertIn("Library — usability-testing", self.brief())
        self.assertNotIn(note, self.brief())
        detail = self.brief("--decision", "date")
        self.assertIn(f"`usability-testing` — {note}", detail)
        self.assertIn("**Based on**", detail)
        self.assertEqual(index.read_bytes(), before)
        (library / "methods/usability-testing.md").unlink()
        self.assertIn(note, self.brief("--decision", "date"))
        self.save(dict(self.progress, library=["usability-testing"]), error=True)
        index.unlink()
        self.save(dict(self.progress, library=[]))
        self.assertNotIn("Library —", self.brief())
        self.assertIn(note, self.brief("--decision", "date"))

    def test_library_notes_and_ids_are_checked_before_saving(self):
        library = self.install_library()
        (library / "methods/unpublished.md").write_text("# Unpublished")
        before = self.snapshot()
        for bad in [
            {"library": ["unpublished"]}, {"library": ["guide", "guide"]},
            {"library_notes": {"guide": "Missing ID"}},
            {"library": ["guide"], "library_notes": {"usability-testing": "Wrong ID"}},
            {"library": ["guide"], "library_notes": {"guide": ""}},
            {"library": ["guide"], "library_notes": {"guide": "Two\nlines"}},
            {"library": ["guide"], "library_notes": ["No mapping"]},
        ]:
            with self.subTest(bad=bad):
                self.save(dict(self.question, **bad), error=True)
        self.assertEqual(before, self.snapshot())

    def test_questions_in_one_task_can_change_phase_independently(self):
        self.save(self.task, dict(self.choice, phase="execution", implementation="implemented",
                                  related_tasks=["pick"]),
                  dict(self.question, id="flexible", question="When is a flexible ticket valid?",
                       phase="definition", related_tasks=["pick"]))
        flexible = self.project / "decisions/flexible.md"
        previous = flexible.read_bytes()
        self.save(dict(kind="decision-update", id="date", phase="evaluation",
                       next="Explore a different date format."))
        self.assertEqual(flexible.read_bytes(), previous)
        brief = self.brief()
        date = next(line for line in brief.splitlines() if "decisions/date.md" in line)
        for value in ("Active", "Phase — evaluation", "Implementation — implemented", "tasks/pick.md"):
            self.assertIn(value, date)
        other = next(line for line in brief.splitlines() if "decisions/flexible.md" in line)
        for value in ("Open", "Phase — definition", "tasks/pick.md"):
            self.assertIn(value, other)

    def test_retire_unanswered_question_without_a_choice(self):
        self.save(self.question)
        self.save(dict(self.review, status="retired", why="The product no longer sells tickets."))
        self.assertNotIn("decisions/date.md", self.brief())
        self.assertNotIn("**Choice**", self.path.read_text())
        before = self.snapshot()
        for invalid in (self.question, self.choice, self.progress, self.review):
            self.save(invalid, error=True)
        self.assertEqual(before, self.snapshot())

    def test_choice_is_authorized_explicitly_and_cannot_be_rewritten(self):
        self.save(self.question)
        before = self.snapshot()
        for invalid in (self.progress, dict(self.review, status="active"), self.review,
                        dict(self.question, choice="Implicit"), dict(self.choice, who=""),
                        dict(self.choice, phase="unknown"), dict(self.choice, implementation="shipped"),
                        dict(self.question, alternatives="Anything"), dict(self.question, library=["invalid-id"])):
            self.save(invalid, error=True)
        self.assertEqual(before, self.snapshot())
        self.save(self.choice)
        self.save(dict(self.choice, choice="Other direction"), error=True)
        self.save(self.question, error=True)
        self.save(dict(self.progress, choice="Other direction"), error=True)
        self.assertNotIn("Other direction", self.path.read_text())

    def test_evidence_changes_keep_questions_open_until_premises_are_rechecked(self):
        self.save(dict(self.question, based_on=[self.evidence_ref()]), self.fact)
        self.save(self.revised_fact())
        summary = self.brief()
        self.assertIn("Open", summary)
        self.assertIn("Recheck — business/days r1 → r2", summary)
        self.assertNotIn("Needs review", summary)
        self.save(self.choice, error=True)
        self.save(dict(self.choice, based_on=[self.evidence_ref()]), error=True)
        self.save(dict(self.choice, based_on=[self.evidence_ref(2)]))
        self.assertNotIn("Recheck —", self.brief())
        self.assertIn("Active", self.brief())

    def test_dependencies_propagate_review_without_changing_implementation(self):
        downstream = dict(self.choice, id="summary", depends_on=["date"], implementation="implemented")
        self.save(dict(self.choice, id="alert", depends_on=["summary"]), downstream,
                  dict(self.choice, based_on=[self.evidence_ref()]), self.fact)
        self.save(self.revised_fact())
        self.assertEqual(self.brief().count("Needs review"), 3)
        self.assertIn("Implementation — implemented", self.brief())
        retain = dict(self.review, status="active", id="summary", why="Still needed.")
        self.save(retain, error=True)
        self.save(dict(self.review, status="active", based_on=[self.evidence_ref(2)]), retain)
        self.assertEqual(self.brief().count("Needs review"), 1)
        self.save(dict(retain, id="alert"))
        self.assertNotIn("Needs review", self.brief())
        self.save(dict(self.choice, id="range", choice="Show start and end", replaces="date"))
        self.assertEqual(self.brief().count("Needs review"), 2)
        self.assertIn("date (superseded)", self.brief())
        self.save(retain, error=True)
        self.save(dict(retain, depends_on=["range"]))
        self.assertIn("[range](decisions/range.md)", self.brief())
        self.assertIn('["date"]', self.brief("--decision", "summary"))

    def test_decision_graph_rejects_cycles_and_dangling_links(self):
        before = self.snapshot()
        for bad in ({"kind": "decision"}, dict(self.question, depends_on=["missing"]),
                    dict(self.question, depends_on=["date"]),
                    dict(self.question, related_tasks=["missing"]), dict(self.question, related_changes=["missing"]),
                    dict(self.question, depends_on=["../outside"]), dict(self.question, depends_on=["x", "x"])):
            self.save(bad, error=True)
        self.assertIn("cycle", self.save(dict(self.question, depends_on=["b"]),
                                        dict(self.question, id="b", depends_on=["date"]), error=True))
        self.assertEqual(before, self.snapshot())
        self.save(self.question)
        self.save(dict(self.choice, id="b", depends_on=["date"]), error=True)
        self.save(dict(self.choice, id="b", depends_on=["date"]), self.choice)
        self.save(dict(self.review, status="active", depends_on=["b"]), error=True)

    def test_prior_impact_is_not_the_reason_for_a_later_review(self):
        self.save(dict(self.choice, based_on=[self.evidence_ref()]), self.fact)
        self.save(self.revised_fact())
        self.save(dict(self.review, status="active", based_on=[self.evidence_ref(2)]))
        self.save(self.review)
        summary = self.brief()
        self.assertNotIn("r1 → r2", summary)
        self.assertIn(self.review["why"], summary)
        self.assertIn("r1 → r2", self.brief("--decision", "date"))

    def test_retiring_a_prerequisite_and_relinking_an_existing_choice(self):
        another = dict(self.choice, id="another", depends_on=["date"])
        self.save(self.choice, another)
        self.save(dict(self.review, status="retired"))
        self.assertIn("date (retired)", self.brief())
        self.save(dict(self.review, id="another", status="active", depends_on=[]))
        self.assertNotIn("Needs review", self.brief())
        self.assertNotIn("Depends on", self.brief())
        self.assertIn('["date"]', self.brief("--decision", "another"))

    def test_task_and_change_links_are_checked_in_the_original_read_set(self):
        self.save(self.task)
        choice = dict(self.choice, related_tasks=["pick"], related_changes=["terms"])
        change = dict(kind="change", id="terms", title="Terms", status="open", source="Guide",
                      revision="2", impact="Validity", recheck="Policy")
        self.preview(self.base_revision(), choice, change, error=True)
        base = self.base_revision("--task", "pick")
        preview = self.preview(base, choice, change)
        self.save(dict(self.task, progress="New findings."))
        self.apply(preview, choice, change, error=True)
        self.assertFalse(self.path.exists())
        self.save(choice, change)
        self.assertIn("Related tasks — [pick](tasks/pick.md)", self.brief())
        self.assertIn("Related changes — [terms](changes/terms.md)", self.brief())

    def test_format_two_reads_as_active_and_upgrades_on_authorized_update(self):
        project = self.project / "PROJECT.md"
        project.write_text(project.read_text().replace('"format_version": 4', '"format_version": 2'))
        previous = ("# Show a date\n\n## 2026-01-01\n\n- **Who** Designer\n- **Why** Set expectations\n"
                    "- **Evidence** Guide v1\n- **Revisit** Flexible dates\n- **Status** active\n")
        self.path.write_text(previous)
        before = self.snapshot()
        preview = self.preview(self.base_revision("--decision", "date"), self.progress)
        self.assertEqual(self.snapshot(), before)
        self.apply(preview, self.progress)
        self.assertIn('"format_version": 4', project.read_text())
        self.assertTrue(self.path.read_text().startswith(previous))
        self.assertIn("Implementation — partial", self.brief())
