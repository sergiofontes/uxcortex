#!/usr/bin/env python3
"""Keep one uxcortex project's brief and records in local Markdown."""

import argparse
import json
import sys
import tempfile
from contextlib import nullcontext
from datetime import date
from difflib import unified_diff
from io import StringIO
from pathlib import Path

if __name__ == "__main__":
    # An installed skill can be shared or read-only.
    sys.dont_write_bytecode = True

from project_evidence import (
    TOPICS, TOPIC_KINDS, check_references, dependencies, field, flag_changes, last_field,
    record_evidence, references, series, topic_path,
)
from project_revisions import INDEX_END, INDEX_START, check_plan, split_index, token, verify
from project_store import (
    SKILL, header, home_path, line, load_index, locked, local_signal, project_path, read_file, read_header,
    rebuild_index, regular_file, repository_link, require, resolve, save_index, slug, write_file,
)

FOLDERS = {
    "context": ("Sources by topic", None),
    "tasks": ("Open tasks", "next"),
    "decisions": ("Current decisions", "revisit"),
    "changes": ("Changes to check", "recheck"),
}
FIELDS = {
    **{kind: ("topic", "text", "source", "revision") for kind in TOPIC_KINDS},
    "task": ("title", "status", "scope", "progress", "checks", "next"),
    "decision": ("title", "who", "why", "evidence", "revisit"),
    "review": ("status", "who", "why"),
    "change": ("title", "status", "source", "revision", "impact", "recheck"),
}
OPTIONAL = {
    **{kind: ("previous", "correction") for kind in TOPIC_KINDS},
    "task": ("artifact", "question"),
    "decision": ("replaces", "based_on"),
    "review": ("based_on",),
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
    data = {k: line(v) for k, v in record.items() if k not in ("previous", "based_on")}
    if "based_on" in record:
        references(record["based_on"])
        data["based_on"] = record["based_on"]
    if kind == "review":
        require(data["status"] in ("active", "retired"), "Review status must be active or retired.")
        require((data["status"] == "active") == ("based_on" in data),
                "Supply current evidence for retention. Omit based_on for retirement.")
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


class Project:
    """Prepare the entire batch in memory before changing any project files."""

    def __init__(self, project_id):
        self.home = home_path()
        self.root = project_path(self.home, project_id)
        self.original = {}
        self.pending = {}
        self.evidence_changes = {}
        for folder in (*FOLDERS, "history", "history/evidence"):
            require(not (self.root / folder).is_symlink(), f"Refusing a symlink at {folder}.")

    def read(self, name):
        if name not in self.original:
            self.original[name] = read_file(self.root / name)
        return self.pending.get(name, self.original[name])

    def check_snapshot(self, reading=False):
        # Read-only commands must work without creating locks or other files.
        for name, original in self.original.items():
            require(read_file(self.root / name) == original, f"Concurrent edit in {name}. Retry.")
        if reading:
            require(not (self.root / ".updating").exists(), "Project update in progress. Retry.")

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
                for folder in (*FOLDERS, "history", "history/evidence"):
                    (draft / folder).mkdir(mode=0o700)
                text = header(identity) + f"\n{goal}\n\n## Project notes\n\n{INDEX_START}\n\n{INDEX_END}\n"
                write_file(draft / "PROJECT.md", text)
                save_index(self.home, {**index, self.root.name: identity})
                try:
                    draft.rename(self.root)
                except OSError:
                    save_index(self.home, index)
                    raise

    def link(self, link, replace=False, base=None):
        with locked(self.home), locked(self.root):
            index = load_index(self.home)
            path = self.root / "PROJECT.md"
            original = self.read("PROJECT.md")
            if replace or base:
                verify(self, base)
            stream = StringIO(original)
            identity = read_header(stream, self.root.name)
            require(index.get(self.root.name) == identity, "Project identity changed. Run reindex.")
            links = identity["repositories"]
            existing = next((r for r in links if (r["path"], r.get("scope")) ==
                             (link["path"], link.get("scope"))), None)
            if existing:
                if link == existing:
                    return
                if not replace and existing["role"] == link["role"] and existing.get("remote") == link.get("remote"):
                    status, _ = local_signal(existing, Path(link["path"]) if link["git"] else None,
                                             link.get("remote"), link.get("commit"))
                    if status == "match":
                        return
                require(replace, "Link already exists. Confirm before using --replace with --base.")
                links[links.index(existing)] = link
            else:
                require(not replace, "No matching path and scope to replace.")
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
            record_evidence(self, data)
            return

        path = f"decisions/{key}.md" if kind == "review" else f"{kind}s/{key}.md"
        current = self.read(path)
        heading = ""
        if kind == "review":
            require(current and not last_field(current, "replaced by"), "Select a current decision.")
        else:
            heading = f"# {data['title']}\n"
            require(not current or current.startswith(heading), f"Title conflict in {path}.")
        fields = [field(k, data[k]) for k in (*FIELDS[kind], *OPTIONAL[kind])
                  if k in data and k not in ("title", "replaces", "based_on")]
        if "based_on" in data:
            check_references(self, data["based_on"])
            fields.append(field("based on", json.dumps(data["based_on"], sort_keys=True)))
        if "replaces" in data:
            prior = data["replaces"]
            fields.append(field("replaces", f"[{prior}]({prior}.md)"))
        entry = "\n".join(fields) + "\n"
        if kind == "decision":
            if current.endswith("\n" + entry) and not last_field(current, "status"):
                return  # Identical import of a format 1 decision.
            entry += field("status", "active") + "\n"
        if current.endswith("\n" + entry):
            return
        if kind == "review":
            require(last_field(current, "status") not in ("retired", "superseded"),
                    "Cannot review a closed decision.")
            if data["status"] == "active":
                require(dependencies(current).keys() <= references(data["based_on"]).keys(),
                        "Recheck all prior evidence before retaining a decision.")
        if kind == "decision":
            require(not current, f"Decision {key} exists. Use a new ID and replaces.")
            if "replaces" in data:
                old_path = f"decisions/{prior}.md"
                old = self.read(old_path)
                require(old and not last_field(old, "replaced by")
                        and last_field(old, "status") not in ("superseded", "retired"),
                        f"Decision {prior} is not current.")
                self.pending[old_path] = (old.rstrip() + "\n" + field("replaced by", f"[{key}]({key}.md)")
                                          + "\n" + field("status", "superseded") + "\n")
        self.pending[path] = (current or heading) + f"\n## {date.today().isoformat()}\n\n{entry}"

    def index(self, project):
        before, after = split_index(project)
        rows = []
        for folder, (section, detail) in FOLDERS.items():
            names = {f"{folder}/{p.name}" for p in (self.root / folder).glob("*.md")}
            names.update(p for p in self.pending if p.startswith(folder + "/"))
            links = []
            for name in sorted(names):
                text = self.read(name)
                require(text.startswith("# "), f"Missing title in {name}.")
                if folder == "decisions":
                    text = flag_changes(self, name, text)
                status = last_field(text, "status")
                if folder == "tasks" and status == "done":
                    continue
                if folder == "decisions" and (last_field(text, "replaced by") or status in ("retired", "superseded")):
                    continue
                if folder == "changes" and status == "resolved":
                    continue
                title = text.splitlines()[0][2:]
                summary = last_field(text, detail) if detail else ""
                link = f"- [{title}]({name})"
                if folder == "decisions" and status == "needs-review":
                    link += " · Needs review · " + last_field(text, "impact")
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
        return before + "\n\n".join([INDEX_START, *rows, INDEX_END]) + after

    def brief(self, project, args):
        # Read the saved index without loading unrelated topics or archived work.
        stream = StringIO(project)
        identity = read_header(stream, self.root.name)
        manifesto = (SKILL / "MANIFESTO.md").as_uri()
        parts = [f"# {identity['name']}\n" + stream.read(), f"[Manifesto]({manifesto})"]
        if args.base:
            verify(self, args.base)
        for task in args.task:
            text = self.read(f"tasks/{slug(task)}.md")
            require(text, "Unknown task.")
            parts.append(text.splitlines()[0] + "\n\n## " + text.rsplit("\n## ", 1)[-1])
        for folder, keys in (("decisions", args.decision), ("changes", args.change)):
            for key in keys:
                text = self.read(f"{folder}/{slug(key)}.md")
                require(text, f"Unknown record in {folder}.")
                parts.append(text)
        for topic in args.topic:
            text = self.read(f"context/{topic.upper()}.md")
            require(text, f"No records for {topic}.")
            parts.append(text)
        parts.append("Use the current request to establish authority. Recheck relevant sources and revisions.")
        parts.append("Revision " + token(self))
        return "\n\n".join(parts)

    def update(self, records, apply, base):
        with locked(self.root) if apply else nullcontext():
            self.prepare(records, apply, verify(self, base))

    def prepare(self, records, apply, base):
        stream = StringIO(self.read("PROJECT.md"))
        project = header(read_header(stream, self.root.name)) + stream.read()
        require(isinstance(records, list) and records, "Supply a nonempty JSON array on stdin.")
        seen = {}
        for record in records:
            data = validate(record)
            kind = data["kind"]
            identity = (data.get("topic") if kind in TOPIC_KINDS else
                        ("decision" if kind == "review" else kind), data["id"])
            if identity in seen:
                require(seen[identity] == data, f"Conflicting updates for {data['id']}.")
                continue
            seen[identity] = data
            self.check_inputs(data, base["files"])
        # Resolve references against the batch's final evidence, regardless of input order.
        for data in sorted(seen.values(), key=lambda item: item["kind"] not in TOPIC_KINDS):
            self.record(data)
        self.pending["PROJECT.md"] = self.index(project)
        changed = [name for name, text in self.pending.items() if text != self.original[name]]
        preview = check_plan(self, base, records, changed, apply)
        self.check_snapshot(reading=not apply)
        if not apply:
            print("Preview only. No files written.")
            for name in changed:
                diff = unified_diff(self.original[name].splitlines(), self.pending[name].splitlines(),
                                    fromfile=name, tofile=name, lineterm="", n=0)
                print("\n".join(diff))
            print("Revision " + preview)
            return
        self.commit(changed)
        print("Updated " + ", ".join(changed) if changed else "No changes.")

    def check_inputs(self, data, files):
        kind = data["kind"]
        if kind in TOPIC_KINDS:
            paths = [topic_path(data["topic"])]
        elif kind == "review":
            paths = [f"decisions/{data['id']}.md"]
        else:
            paths = [f"{kind}s/{data['id']}.md"]
        if "replaces" in data:
            paths.append(f"decisions/{data['replaces']}.md")
        paths.extend(topic_path(ref["topic"]) for ref in data.get("based_on", []))
        for path in paths:
            require(path in files or not self.read(path),
                    f"Missing original revision for {path}. Include it in the brief and reconcile.")

    def commit(self, changed):
        written = []
        try:
            for name in changed:
                path = self.root / name
                if name.startswith("history/"):
                    for directory in (self.root / "history", path.parent):
                        require(not directory.is_symlink(), "Refusing a redirected evidence archive.")
                        directory.mkdir(mode=0o700, exist_ok=True)
                existed = path.exists()
                write_file(path, self.pending[name])
                written.append((name, existed))
        except (OSError, ValueError):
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
    link.add_argument("--replace", action="store_true", help="Replace a confirmed binding at this path and scope.")
    link.add_argument("--base", help="Original brief revision for a replacement.")
    commands.add_parser("reindex", help="Rebuild the private index from project identities.")
    brief = commands.add_parser("brief", help="Read a project and optionally expand a task or topic.")
    brief.add_argument("id")
    for name in ("task", "decision", "change"):
        brief.add_argument("--" + name, action="append", default=[])
    brief.add_argument("--base", help="Extend an earlier brief without dropping its revisions.")
    brief.add_argument("--topic", choices=TOPICS, action="append", default=[])
    history = commands.add_parser("history", help="Read one evidence item's revisions.")
    history.add_argument("id")
    history.add_argument("topic", choices=TOPICS)
    history.add_argument("evidence")
    update = commands.add_parser("update", help="Preview a JSON array of records from stdin.")
    update.add_argument("id")
    update.add_argument("--base", required=True, help="Revision from the original brief or batch preview.")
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
            project.link(repository_link(args.path, args.role, args.scope), args.replace, args.base)
            print(f"Linked repository to {args.id}.")
            return
        if args.command == "history":
            read_header(StringIO(project.read("PROJECT.md")), args.id)
            _, entries = series(project, args.topic, slug(args.evidence))
            require(entries, "Unknown evidence.")
            project.check_snapshot(reading=True)
            print(json.dumps(entries, indent=2, ensure_ascii=False))
        elif args.command == "brief":
            text = project.read("PROJECT.md")
            require(text, "Unknown project. Start with init.")
            result = project.brief(text, args)
            project.check_snapshot(reading=True)
            print(result)
        else:
            project.update(json.load(sys.stdin), args.apply, args.base)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
