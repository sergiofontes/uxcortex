"""Build both Library views from the same validated set of editorial entries."""

import json
import os
import subprocess
import tempfile
from collections import Counter
from contextlib import contextmanager
from pathlib import Path

from library_markdown import anchors, check_links, describe, footer, prose, render
from library_metadata import DISCOVERY_LISTS, FOLDERS, FORMATS, TARGETS, front_matter, require, validate

FORMAT_VERSION = 1


def directory(root):
    library = root / "library"
    require(library.is_dir() and not library.is_symlink(), "expected a local library/ directory")
    home = Path(os.environ.get("UXCORTEX_HOME", "~/.uxcortex")).expanduser().resolve()
    require(not home.is_relative_to(library) and not library.is_relative_to(home),
            "keep private project memory outside the Library")
    return library


def entry_paths(library):
    """Git determines membership in a checkout. Limit archives to editorial folders."""
    root = library.parent
    if (root / ".git").exists():
        listing = subprocess.check_output(["git", "ls-files", "--cached", "-z", "--", "library"],
                                          cwd=root, text=True, encoding="utf-8")
        paths = [Path(name).relative_to("library") for name in listing.split("\0") if name]
    else:
        paths = []
        folders = [d for d in FOLDERS.values() if d != "works"]
        folders.extend(f"works/{fmt}s" for fmt in FORMATS)
        for folder in folders:
            parent = library / folder
            require(not parent.parent.is_symlink() and not parent.is_symlink(), f"refusing symlink at {folder}")
            paths.extend(p.relative_to(library) for p in parent.glob("*.md"))
    for path in sorted(paths, key=lambda p: p.as_posix()):
        if path.suffix != ".md" or path.name == "README.md" or any(p.startswith(".") for p in path.parts):
            continue
        require(path.parts[0] in FOLDERS.values(), f"unknown Library directory for {path}")
        target = library
        for part in path.parts:
            target /= part
            require(not target.is_symlink(), f"refusing symlink at {path}")
        if target.exists():
            require(target.is_file() and target.stat().st_nlink == 1, f"expected a regular file at {path}")
            yield path


def entry(path, text):
    data, body = front_matter(text)
    gaps = validate(data, path)
    key, kind = data.pop("id"), data["type"]
    if kind == "author":
        data["title"] = data["name"]
    data["path"] = path.as_posix()
    body = prose(body)
    intro, question = describe(body, kind)
    data.setdefault("summary", intro)
    data["guiding_question"] = question
    if not data["summary"]:
        gaps.append("summary")
    if not question and kind != "source":
        gaps.append("guiding_question")
    require(data["review_status"] == "draft" or not gaps, f"incomplete reviewed entry: {gaps}")
    for name in DISCOVERY_LISTS:
        data.setdefault(name, [])
    require(question not in data["questions"], "keep the guiding question in the body only")
    data["relationships"] = {name: data.pop(name) for name in TARGETS if name in data}
    data["backlinks"] = {}
    require(body.rstrip().endswith(footer(path)), f"end the entry with {footer(path)}")
    return key, data, body, gaps


def connect(entries):
    """Invert each declared edge once. Retain the declaring field and the original list order."""
    for origin in sorted(entries):
        item = entries[origin]
        for field, ids in item["relationships"].items():
            for key in ids:
                location = f"{item['path']}: {field} refers to {key}"
                require(key in entries, f"{location}, which is missing")
                require(entries[key]["type"] == TARGETS[field], f"{location}, expected {TARGETS[field]}")
                require(key != origin, f"{location}, a self-reference")
                entries[key]["backlinks"].setdefault(field, []).append(origin)


@contextmanager
def writer(library):
    """Serialize generation without locking or modifying a read-only installation."""
    lock = library / ".indexing"
    lock.mkdir()
    try:
        yield
    finally:
        lock.rmdir()


def build(library):
    entries, documents, gaps = {}, {}, Counter()
    incomplete = 0
    for path in entry_paths(library):
        try:
            text = (library / path).read_text(encoding="utf-8")
            key, data, body, missing = entry(path, text)
            if key in entries:
                raise ValueError(f"duplicate ID {key}, also in {entries[key]['path']}")
        except ValueError as error:
            raise ValueError(f"{path}: {error}") from error
        entries[key] = data
        documents[path.as_posix()] = body
        if missing:
            gaps.update(missing)
            incomplete += 1
    require(entries, "no Library entries found")
    connect(entries)
    markdown = render(entries)
    documents["README.md"] = markdown
    extra = {"index.json": set()}
    # Only approved shared documents outside library/ may be targets of Library links.
    for name in ("MANIFESTO.md", "ARCHITECTURE.md", "README.md", "editorial/source-policy.md",
                 "editorial/guidelines.md", "editorial/linking-policy.md", "editorial/review-policy.md",
                 "editorial/taxonomy.md"):
        target = library.parent / name
        if not target.parent.is_symlink() and not target.is_symlink() and target.is_file():
            extra["../" + name] = anchors(prose(target.read_text(encoding="utf-8")))
    check_links(documents, extra)
    index = json.dumps({"format_version": FORMAT_VERSION, "entries": entries},
                       ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    message = f"{len(entries)} entries"
    if gaps:
        summary = ", ".join(f"{field} ({n})" for field, n in sorted(gaps.items()))
        message += f". {incomplete} drafts have discovery gaps: {summary}"
    return {"index.json": index.encode(), "README.md": markdown.encode()}, message


def publish(library, outputs, check):
    """Prepare both files before replacement and restore earlier files on a failed write."""
    previous = {}
    for name, content in outputs.items():
        path = library / name
        require(not path.is_symlink(), f"refusing symlink at {name}")
        if path.exists():
            require(path.is_file() and path.stat().st_nlink == 1, f"expected a regular file at {name}")
            old = path.read_bytes()
        else:
            old = None
        if old != content:
            previous[name] = old
    if not previous:
        return
    if check:
        raise ValueError(f"stale Library files: {', '.join(previous)}. Run python3 scripts/library.py index")
    with tempfile.TemporaryDirectory(dir=library, prefix=".build-") as tmp:
        staging = Path(tmp)
        for name, old in previous.items():
            (staging / name).write_bytes(outputs[name])
            if old is not None:
                (staging / (name + ".old")).write_bytes(old)
        written = []
        try:
            for name in previous:
                os.replace(staging / name, library / name)
                written.append(name)
        except OSError:
            for name in reversed(written):
                if previous[name] is None:
                    (library / name).unlink()
                else:
                    os.replace(staging / (name + ".old"), library / name)
            raise
