"""Check the internal workflows shipped through the single uxcortex entry point."""

import re
import unittest
from pathlib import Path


REFERENCES = Path(__file__).resolve().parents[1] / "references"


def first_table(text):
    """Read the first simple Markdown table, preserving escaped pipes in cells."""
    rows = []
    for line in text.splitlines():
        if line.startswith("|"):
            cells = re.split(r"(?<!\\)\|", line.strip().strip("|"))
            rows.append([cell.strip() for cell in cells])
        elif rows:
            break
    return rows[2:]


class SkillContractTest(unittest.TestCase):
    def test_catalog_covers_each_workflow_and_resolves_its_routes(self):
        workflows = set(REFERENCES.rglob("workflow.md"))
        self.assertTrue(workflows)
        routed = set()
        for task, link, result in first_table((REFERENCES / "catalog.md").read_text()):
            with self.subTest(task=task):
                self.assertTrue(task and result)
                match = re.fullmatch(r"\[.+?\]\(([a-z0-9]+(?:-[a-z0-9]+)*/workflow\.md)"
                                     r"(?:#([\w-]+))?\)", link)
                self.assertIsNotNone(match, link)
                workflow = REFERENCES / match[1]
                self.assertIn(workflow, workflows)
                routed.add(workflow)
                if match[2]:
                    headings = re.findall(r"^#{1,6} (.+)$", workflow.read_text(), re.MULTILINE)
                    anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                    self.assertIn(match[2], anchors)
        self.assertEqual(routed, workflows)
        self.assertEqual(list(REFERENCES.rglob("SKILL.md")), [])

    def test_workflows_fill_the_shared_contract_once_per_field(self):
        fields = first_table((REFERENCES / "skill-contract.md").read_text())
        schema = dict(fields)
        self.assertTrue(schema)
        self.assertEqual(len(schema), len(fields))
        for workflow in REFERENCES.glob("*/workflow.md"):
            with self.subTest(skill=workflow.parent.name):
                rows = first_table(workflow.read_text())
                self.assertCountEqual([key for key, _ in rows], schema.keys())
                for key, value in rows:
                    self.assertTrue(value, key)
                    self.assertNotEqual(value, schema[key], key)
