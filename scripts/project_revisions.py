"""Stateless per-file revisions for a brief and the batch previewed from it."""

import hashlib
import json
import re

from project_store import require

INDEX_START = "<!-- Generated index. Keep project notes outside this section. -->"
INDEX_END = "<!-- End of index -->"


def split_index(text):
    require(text.count(INDEX_START) == text.count(INDEX_END) == 1
            and text.index(INDEX_START) < text.index(INDEX_END), "Check PROJECT.md index markers.")
    return text.split(INDEX_START)[0], text.split(INDEX_END)[1]


def digest(value):
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def revision(name, content):
    # The index is derived. Independent tasks must be able to refresh it concurrently.
    return digest(split_index(content) if name == "PROJECT.md" else content)


def token(project):
    files = {path: revision(path, content) for path, content in project.original.items()
             if not path.startswith("history/")}
    return encode(project.root.name, files)


def encode(project_id, files, plan=None):
    value = {"project": project_id, "files": files}
    if plan:
        value["plan"] = plan
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def verify(project, base):
    require(base, "Expected --base from the original brief.")
    data = json.loads(base)
    require(isinstance(data, dict) and data.get("project") == project.root.name
            and isinstance(data.get("files"), dict) and "PROJECT.md" in data["files"],
            "Expected a revision for this project.")
    for name, expected in data["files"].items():
        require(name == "PROJECT.md" or re.fullmatch(
            r"(?:context/[A-Z]+|(?:tasks|changes|decisions)/[a-z0-9-]+)\.md", name),
            "Invalid revision path.")
        require(revision(name, project.read(name)) == expected,
                f"Conflict in {name}. Reopen the brief and reconcile changes.")
    return data


def check_plan(project, base, records, changed, apply):
    # Bind automatic effects (including history and dependent decisions) to the preview.
    # Exclude the derived index, rebuilt under the lock from the latest project files.
    affected = {path: [project.original[path], project.pending[path]]
                for path in changed if path != "PROJECT.md"}
    plan = digest([project.root.name, base["files"], records, affected])
    if apply or "plan" in base:
        require(base.get("plan") == plan, "Missing or stale preview. Reconcile and preview this batch again.")
    return encode(project.root.name, base["files"], plan)
