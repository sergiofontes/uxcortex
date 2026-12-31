#!/usr/bin/env python3
"""Keep one uxcortex project's brief and records in local Markdown."""

import argparse
import json
import os
import re
import sys
import tempfile
from datetime import date
from difflib import unified_diff
from pathlib import Path

PROJECTS = Path(__file__).resolve().parents[3] / "projects"
TOPICS = ("business", "audience", "design", "engineering", "research")
TOPIC_KINDS = {
    "fact": "Verified fact",
    "report": "Report",
    "observation": "Observation",
    "hypothesis": "Hypothesis",
    "constraint": "Constraint",
}
FOLDERS = {
    "context": ("Sources by topic", None),
    "tasks": ("Open tasks", "next"),
    "decisions": ("Current decisions", "revisit"),
    "changes": ("Changes to check", "recheck"),
}
INDEX_START = "<!-- Generated index. Keep project notes outside this section. -->"
INDEX_END = "<!-- End of index -->"
FIELDS = {
    **{kind: ("topic", "text", "source", "revision") for kind in TOPIC_KINDS},
    "task": ("title", "status", "scope", "progress", "checks", "next"),
    "decision": ("title", "who", "why", "evidence", "revisit"),
    "change": ("title", "status", "source", "revision", "impact", "recheck"),
}
OPTIONAL = {
    **{kind: ("previous",) for kind in TOPIC_KINDS},
    "task": ("artifact", "question"),
    "decision": ("replaces",),
    "change": (),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def slug(value):
    require(isinstance(value, str) and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value),
            "Use lowercase letters, digits and single hyphens for IDs.")
    return value


def line(value):
    require(isinstance(value, str) and value.strip() and value.splitlines() == [value]
            and "\x00" not in value and "<!--" not in value,
            "Expected one nonempty line of text without HTML comments.")
    return value.strip()


def validate(record):
    require(isinstance(record, dict), "Expected an object per record.")
    kind = line(record.get("kind"))
    require(kind in FIELDS, "Unknown record kind. Choose from " + ", ".join(FIELDS) + ".")
    slug(record.get("id"))
    missing = set(FIELDS[kind]) - record.keys()
    extra = record.keys() - {"kind", "id", *FIELDS[kind], *OPTIONAL[kind]}
    require(not missing and not extra, f"{kind} fields missing {sorted(missing)}, unexpected {sorted(extra)}")
    data = {k: line(v) for k, v in record.items() if k != "previous"}
    if kind in TOPIC_KINDS:
        require(data["topic"] in TOPICS, f"Choose a topic from {TOPICS}.")
        if "previous" in record:
            prev = record["previous"]
            require(isinstance(prev, dict) and set(prev) == {"text", "source", "revision"},
                    "previous needs the last imported text, source and revision.")
            data["previous"] = {k: line(v) for k, v in prev.items()}
    if kind == "task":
        require(data["status"] in ("active", "waiting", "done"), "Invalid task status.")
    if kind == "change":
        require(data["status"] in ("open", "resolved"), "Invalid change status.")
    if "replaces" in data:
        require(slug(data["replaces"]) != data["id"], "A decision cannot replace itself.")
    return data


def field(name, value):
    return f"- **{name.capitalize()}** {value}"


def last_field(text, name):
    prefix = field(name, "")
    return next((s[len(prefix):] for s in reversed(text.splitlines()) if s.startswith(prefix)), "")


def topic_block(kind, key, data, *, legacy=False):
    label = "" if legacy else field("kind", TOPIC_KINDS[kind]) + "\n"
    return (f"<!-- {kind} {key} -->\n### {key}\n\n{data['text']}\n\n{label}"
            f"{field('source', data['source'])}\n{field('revision', data['revision'])}\n"
            f"<!-- end {kind} {key} -->")


def update_topic(text, data):
    kind, key = data["kind"], data["id"]
    start, end = f"<!-- {kind} {key} -->", f"<!-- end {kind} {key} -->"
    new = topic_block(kind, key, data)
    if start not in text and end not in text:
        require("previous" not in data and f"### {key}" not in text.splitlines(),
                f"Missing record or occupied topic ID {key}. Check its kind and source.")
        return text.rstrip() + "\n\n" + new + "\n"
    require(text.count(start) == text.count(end) == 1 and text.index(start) < text.index(end),
            f"Damaged markers for {key}.")
    old = text[text.index(start):text.index(end) + len(end)]
    # Older fact blocks have no kind label. Leave them untouched on a repeat import.
    legacy = kind == "fact" and not last_field(old, "kind")
    if old == topic_block(kind, key, data, legacy=legacy):
        return text
    previous = data.get("previous")
    require(previous and old == topic_block(kind, key, previous, legacy=legacy),
            f"Conflict on {key}. Compare the local record with the last imported version.")
    require(previous["source"] == data["source"] and previous["revision"] != data["revision"],
            f"Conflict on {key}. Expected the same source and a distinct revision.")
    return text.replace(old, new, 1)


def read_file(path):
    require(not path.is_symlink(), f"Refusing a symlink at {path.name}.")
    if not path.exists():
        return ""
    require(path.is_file() and path.stat().st_nlink == 1, f"Expected a regular file at {path.name}.")
    return path.read_text(encoding="utf-8")


def write_file(path, text):
    tmp = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False)
    try:
        with tmp:
            tmp.write(text)
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


class Project:
    """Prepare the entire batch in memory before changing any project files."""

    def __init__(self, project_id):
        self.root = PROJECTS / slug(project_id)
        self.original = {}
        self.pending = {}
        for directory in (PROJECTS, self.root, *(self.root / d for d in FOLDERS)):
            require(not directory.is_symlink(), f"Refusing a symlink at {directory.name}.")

    def read(self, name):
        if name not in self.original:
            self.original[name] = read_file(self.root / name)
        return self.pending.get(name, self.original[name])

    def initialize(self, name, goal):
        require(not self.root.exists(), "Project already exists. Use brief to resume it.")
        self.root.mkdir(mode=0o700, parents=True)
        for folder in FOLDERS:
            (self.root / folder).mkdir()
        text = (f"# {name}\n\n{goal}\n\n[Design Manifesto](../../MANIFESTO.md)\n\n"
                f"## Project notes\n\n{INDEX_START}\n{INDEX_END}\n")
        write_file(self.root / "PROJECT.md", self.index(text))

    def record(self, data):
        kind, key = data["kind"], data["id"]
        if kind in TOPIC_KINDS:
            topic = data["topic"]
            path = f"context/{topic.upper()}.md"
            current = self.read(path) or f"# {topic.capitalize()}\n"
            self.pending[path] = update_topic(current, data)
            return

        path = f"{kind}s/{key}.md"
        current = self.read(path)
        heading = f"# {data['title']}\n"
        require(not current or current.startswith(heading), f"Title conflict in {path}.")
        fields = [field(k, data[k]) for k in (*FIELDS[kind], *OPTIONAL[kind])
                  if k in data and k not in ("title", "replaces")]
        if "replaces" in data:
            prior = data["replaces"]
            fields.append(field("replaces", f"[{prior}]({prior}.md)"))
        entry = "\n".join(fields) + "\n"
        if current.endswith("\n" + entry):
            return
        if kind == "decision":
            require(not current, f"Decision {key} exists. Use a new ID and replaces.")
            if "replaces" in data:
                old_path = f"decisions/{prior}.md"
                old = self.read(old_path)
                require(old and not last_field(old, "replaced by"), f"Decision {prior} is not current.")
                self.pending[old_path] = old.rstrip() + "\n" + field("replaced by", f"[{key}]({key}.md)") + "\n"
        self.pending[path] = (current or heading) + f"\n## {date.today().isoformat()}\n\n{entry}"

    def index(self, project):
        require(project.count(INDEX_START) == project.count(INDEX_END) == 1
                and project.index(INDEX_START) < project.index(INDEX_END), "Check PROJECT.md index markers.")
        rows = []
        for folder, (section, detail) in FOLDERS.items():
            names = {f"{folder}/{p.name}" for p in (self.root / folder).glob("*.md")}
            names.update(p for p in self.pending if p.startswith(folder + "/"))
            links = []
            for name in sorted(names):
                text = self.read(name)
                require(text.startswith("# "), f"Missing title in {name}.")
                status = last_field(text, "status")
                if folder == "tasks" and status == "done":
                    continue
                if folder == "decisions" and last_field(text, "replaced by"):
                    continue
                if folder == "changes" and status == "resolved":
                    continue
                title = text.splitlines()[0][2:]
                summary = last_field(text, detail) if detail else ""
                link = f"- [{title}]({name})"
                if folder == "tasks" and status:
                    link += f" · {status.capitalize()}"
                    question = last_field(text.rsplit("\n## ", 1)[-1], "question")
                    if question:
                        link += f" · {question}"
                if summary:
                    link += f" · {detail.capitalize()} — {summary}"
                links.append(link)
            if links:
                rows.append(f"## {section}\n\n" + "\n".join(links))
        before, after = project.split(INDEX_START)[0], project.split(INDEX_END)[1]
        return before + "\n\n".join([INDEX_START, *rows, INDEX_END]) + after

    def brief(self, project, task, topics):
        # Read the saved index without loading unrelated topics or archived work.
        parts = [project]
        if task:
            text = self.read(f"tasks/{slug(task)}.md")
            require(text, "Unknown task.")
            parts.append(text.splitlines()[0] + "\n\n## " + text.rsplit("\n## ", 1)[-1])
        for topic in topics:
            text = self.read(f"context/{topic.upper()}.md")
            require(text, f"No records for {topic}.")
            parts.append(text)
        parts.append("Use the current request to establish authority. Recheck relevant sources and revisions.")
        return "\n\n".join(parts)

    def update(self, project, records, apply):
        require(isinstance(records, list) and records, "Supply a nonempty JSON array on stdin.")
        seen = {}
        for record in records:
            data = validate(record)
            identity = (data["kind"], data.get("topic"), data["id"])
            if identity in seen:
                require(seen[identity] == data, f"Conflicting updates for {data['id']}.")
                continue
            seen[identity] = data
            self.record(data)
        self.pending["PROJECT.md"] = self.index(project)
        changed = [name for name, text in self.pending.items() if text != self.original[name]]
        if not changed:
            print("No changes.")
            return
        if not apply:
            print("Preview only. No files written.")
            for name in changed:
                diff = unified_diff(self.original[name].splitlines(), self.pending[name].splitlines(),
                                    fromfile=name, tofile=name, lineterm="", n=0)
                print("\n".join(diff))
            return
        lock = self.root / ".updating"
        lock.mkdir()
        try:
            # Two previews can be based on different versions of the same files.
            for name, original in self.original.items():
                require(read_file(self.root / name) == original, f"Concurrent edit in {name}. Retry.")
            self.commit(changed)
        finally:
            lock.rmdir()
        print("Updated " + ", ".join(changed))

    def commit(self, changed):
        written = []
        try:
            for name in changed:
                path = self.root / name
                existed = path.exists()
                write_file(path, self.pending[name])
                written.append((name, existed))
        except (OSError, UnicodeError):
            # Restore earlier records if a later write fails, including back-links.
            for name, existed in reversed(written):
                path = self.root / name
                if read_file(path) == self.pending[name]:
                    if existed:
                        write_file(path, self.original[name])
                    else:
                        path.unlink()
            raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    init = commands.add_parser("init", help="Create a local project from a conversation.")
    init.add_argument("id")
    init.add_argument("--name")
    init.add_argument("--goal", required=True)
    brief = commands.add_parser("brief", help="Read a project and optionally expand a task or topic.")
    brief.add_argument("id")
    brief.add_argument("--task")
    brief.add_argument("--topic", choices=TOPICS, action="append", default=[])
    update = commands.add_parser("update", help="Preview a JSON array of records from stdin.")
    update.add_argument("id")
    update.add_argument("--apply", action="store_true", help="Write the authorized records.")
    args = parser.parse_args()
    try:
        project = Project(args.id)
        if args.command == "init":
            project.initialize(line(args.name or args.id), line(args.goal))
            print(f"Created projects/{args.id}/PROJECT.md")
            return
        text = project.read("PROJECT.md")
        require(text, "Unknown project. Start with init.")
        if args.command == "brief":
            print(project.brief(text, args.task, args.topic))
        else:
            project.update(text, json.load(sys.stdin), args.apply)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
