#!/usr/bin/env python3
"""Keep one uxcortex project's brief and records in local Markdown."""

import argparse
import json
import sys
import tempfile
from datetime import date
from difflib import unified_diff
from io import StringIO
from pathlib import Path

if __name__ == "__main__":
    # An installed skill can be shared or read-only.
    sys.dont_write_bytecode = True

from project_store import (
    SKILL, header, home_path, line, load_index, locked, project_path, read_file, read_header,
    rebuild_index, regular_file, repository_link, require, resolve, save_index, slug, write_file,
)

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


class Project:
    """Prepare the entire batch in memory before changing any project files."""

    def __init__(self, project_id):
        self.home = home_path()
        self.root = project_path(self.home, project_id)
        self.original = {}
        self.pending = {}
        for folder in FOLDERS:
            require(not (self.root / folder).is_symlink(), f"Refusing a symlink at {folder}.")

    def read(self, name):
        if name not in self.original:
            self.original[name] = read_file(self.root / name)
        return self.pending.get(name, self.original[name])

    def initialize(self, name, goal, aliases):
        identity = {"id": self.root.name, "name": name, "aliases": [line(a) for a in aliases],
                    "repositories": []}
        self.home.mkdir(mode=0o700, parents=True, exist_ok=True)
        with locked(self.home):
            index = load_index(self.home)
            require(not self.root.exists() and self.root.name not in index,
                    "Project already exists. Use brief to resume it.")
            config = self.home / "config.json"
            if not regular_file(config):
                write_file(config, "{}\n")
            self.root.parent.mkdir(mode=0o700, exist_ok=True)
            with tempfile.TemporaryDirectory(dir=self.root.parent, prefix=".new-") as staging:
                draft = Path(staging) / self.root.name
                draft.mkdir(mode=0o700)
                for folder in FOLDERS:
                    (draft / folder).mkdir(mode=0o700)
                text = header(identity) + f"\n{goal}\n\n## Project notes\n\n{INDEX_START}\n\n{INDEX_END}\n"
                write_file(draft / "PROJECT.md", text)
                save_index(self.home, {**index, self.root.name: identity})
                try:
                    draft.rename(self.root)
                except OSError:
                    save_index(self.home, index)
                    raise

    def link(self, link):
        with locked(self.home), locked(self.root):
            index = load_index(self.home)
            path = self.root / "PROJECT.md"
            original = read_file(path)
            stream = StringIO(original)
            identity = read_header(stream, self.root.name)
            require(index.get(self.root.name) == identity, "Project identity changed. Run reindex.")
            links = identity["repositories"]
            if link in links:
                return
            require(not any((r["path"], r.get("scope")) == (link["path"], link.get("scope"))
                            for r in links), "Repository link changed. Check PROJECT.md and reindex.")
            links.append(link)
            index[self.root.name] = identity
            updated = header(identity) + stream.read()
            require(read_file(path) == original, "Concurrent edit in PROJECT.md. Retry.")
            write_file(path, updated)
            try:
                save_index(self.home, index)
            except (OSError, UnicodeError):
                if read_file(path) == updated:
                    write_file(path, original)
                raise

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
        stream = StringIO(project)
        identity = read_header(stream, self.root.name)
        manifesto = (SKILL / "MANIFESTO.md").as_uri()
        parts = [f"# {identity['name']}\n" + stream.read(), f"[Design Manifesto]({manifesto})"]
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
        read_header(StringIO(project), self.root.name)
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
        with locked(self.root):
            # Two previews can be based on different versions of the same files.
            for name, original in self.original.items():
                require(read_file(self.root / name) == original, f"Concurrent edit in {name}. Retry.")
            self.commit(changed)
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
    init.add_argument("--alias", action="append", default=[])
    find = commands.add_parser("resolve", help="Match a name or working directory without reading briefs.")
    find.add_argument("project", nargs="?")
    find.add_argument("--path", default=".")
    link = commands.add_parser("link", help="Associate a project with a local directory or Git repository.")
    link.add_argument("id")
    link.add_argument("path", nargs="?", default=".")
    link.add_argument("--role", required=True)
    link.add_argument("--scope")
    commands.add_parser("reindex", help="Rebuild the private index from project identities.")
    brief = commands.add_parser("brief", help="Read a project and optionally expand a task or topic.")
    brief.add_argument("id")
    brief.add_argument("--task")
    brief.add_argument("--topic", choices=TOPICS, action="append", default=[])
    update = commands.add_parser("update", help="Preview a JSON array of records from stdin.")
    update.add_argument("id")
    update.add_argument("--apply", action="store_true", help="Write the authorized records.")
    args = parser.parse_args()
    try:
        if args.command == "resolve":
            print(json.dumps(resolve(home_path(), args.project, args.path), ensure_ascii=False))
            return
        if args.command == "reindex":
            rebuild_index(home_path())
            print("Rebuilt the private project index.")
            return
        project = Project(args.id)
        if args.command == "init":
            project.initialize(line(args.name or args.id), line(args.goal), args.alias)
            print(f"Created {project.root / 'PROJECT.md'}")
            return
        if args.command == "link":
            require(project.root.is_dir(), "Unknown project. Start with init.")
            project.link(repository_link(args.path, args.role, args.scope))
            print(f"Linked repository to {args.id}.")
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
