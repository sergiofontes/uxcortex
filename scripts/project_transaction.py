"""Undo an incomplete local batch without overwriting independent edits."""

import json
import re

from project_store import read_file, regular_file, require, write_file

JOURNAL = ".transaction.json"
RECORD = re.compile(r"PROJECT\.md|(?:decisions|tasks|changes)/[a-z0-9-]+\.md|context/[A-Z]+\.md"
                    r"|history/evidence/[a-z]+--[a-z0-9-]+\.json")


def ready(root):
    require(not regular_file(root / JOURNAL), "Interrupted batch. Run recover for this project.")


def recover(root):
    """Run under the project writer lock. A second interruption is safe to retry."""
    journal = root / JOURNAL
    if not regular_file(journal):
        return False
    batch = json.loads(read_file(journal))
    require(isinstance(batch, dict) and batch, "Invalid project journal.")
    undo = []
    for name, pair in batch.items():
        require(RECORD.fullmatch(name) and isinstance(pair, list) and len(pair) == 2
                and (pair[0] is None or isinstance(pair[0], str)) and isinstance(pair[1], str),
                "Invalid project journal entry.")
        path = root / name
        before, after = pair
        actual = read_file(path) if regular_file(path) else None
        require(actual in (before, after), f"Independent edit in {name}. Inspect before recovering.")
        if actual != before:
            undo.append((path, before))
    for path, before in reversed(undo):
        if before is None:
            path.unlink()
        else:
            write_file(path, before)
    journal.unlink()
    return True


def commit(project, changed, write):
    if not changed:
        return
    root = project.root
    ready(root)
    batch = {}
    for name in changed:
        require(RECORD.fullmatch(name), "Invalid project record path.")
        path = root / name
        if name.startswith("history/"):
            for directory in (root / "history", path.parent):
                require(not directory.is_symlink(), "Refusing a redirected evidence archive.")
                directory.mkdir(mode=0o700, exist_ok=True)
        before = project.original[name] if regular_file(path) else None
        batch[name] = [before, project.pending[name]]
    journal = root / JOURNAL
    write_file(journal, json.dumps(batch, ensure_ascii=False))
    try:
        for name, (before, after) in batch.items():
            path = root / name
            actual = read_file(path) if regular_file(path) else None
            require(actual == before, f"Concurrent edit in {name}.")
            write(path, after)
        journal.unlink()
    except BaseException:
        recover(root)
        raise
