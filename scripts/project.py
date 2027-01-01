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

import project_decisions as decisions
import project_transaction as transaction
import project_inspection as inspection
from project_evidence import TOPICS, TOPIC_KINDS, field, last_field, record_evidence, series, topic_path
from project_revisions import INDEX_END, INDEX_START, check_plan, split_index, token, verify
from project_store import (
    SKILL, check_location, header, home_path, line, load_index, locked, local_signal, project_path, read_file, read_header,
    rebuild_index, regular_file, repository_link, require, resolve, save_index, slug, write_file,
)

FOLDERS = {
    "context": ("Sources by topic", None),
    "tasks": ("Open tasks", "next"),
    "decisions": ("Current decisions", None),
    "changes": ("Changes to check", "recheck"),
}
FIELDS = {
    **{kind: ("topic", "text", "source", "revision") for kind in TOPIC_KINDS},
    "task": ("title", "status", "scope", "progress", "checks", "next"),
    "change": ("title", "status", "source", "revision", "impact", "recheck"),
}
OPTIONAL = {
    **{kind: ("previous", "correction") for kind in TOPIC_KINDS},
    "task": ("artifact", "question"),
    "change": (),
}


def validate(record):
    require(isinstance(record, dict), "Expected an object per record.")
    if "tags" in record:
        data = validate({k: v for k, v in record.items() if k != "tags"})
        data["tags"] = inspection.tags(record["tags"])
        return data
    kind = line(record.get("kind"))
    if kind in decisions.KINDS:
        return decisions.validate_decision(record)
    require(kind in FIELDS, "Unknown record kind. Choose from " + ", ".join((*FIELDS, *decisions.KINDS)) + ".")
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

    def identity(self, stream, writing=False):
        identity = read_header(stream, self.root.name)
        require(load_index(self.home).get(self.root.name) == identity,
                "Project identity changed. Run reindex.")
        check_location(self.home, identity["repositories"])
        if writing:
            require(not identity.get("archived"), "Restore the archived project before editing.")
        return identity

    def check_snapshot(self, reading=False):
        # Read-only commands must work without creating locks or other files.
        for name, original in self.original.items():
            require(read_file(self.root / name) == original, f"Concurrent edit in {name}. Retry.")
        if reading:
            transaction.ready(self.root)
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
                (draft / ".writer").touch(mode=0o600)
                draft.rename(self.root)
                save_index(self.home, {**index, self.root.name: identity})

    def manage(self, args):
        """Write the canonical header first. Index drift always stops automatic resumption."""
        with locked(self.home), locked(self.root):
            transaction.ready(self.root)
            index = load_index(self.home)
            path = self.root / "PROJECT.md"
            original = self.read("PROJECT.md")
            command = args.command
            if command != "link" or args.replace or args.base:
                verify(self, args.base)
            stream = StringIO(original)
            identity = self.identity(stream, writing=command != "restore")
            body = stream.read()
            links = identity["repositories"]
            if command == "link":
                link = repository_link(args.path, args.role, args.scope)
                check_location(self.home, [link])
                self.bind(links, link, args.replace)
            elif command == "unlink":
                target = str(Path(args.path).expanduser().resolve())
                scope = Path(args.scope).as_posix() if args.scope else None
                old = [r for r in links if (r["path"], r.get("scope")) == (target, scope)]
                require(len(old) == 1, "Specify the exact stored root and scope to unlink.")
                links.remove(old[0])
            elif command == "edit":
                require(args.name or args.alias or args.clear_aliases or args.goal, "Specify a change.")
                if args.name is not None:
                    identity["name"] = line(args.name)
                if args.alias or args.clear_aliases:
                    identity["aliases"] = [line(alias) for alias in args.alias or []]
                if args.goal is not None:
                    goal, separator, rest = body.lstrip("\n").partition("\n")
                    require(goal and not goal.startswith(("#", "<!--")) and separator,
                            "Cannot identify the original goal. Check PROJECT.md.")
                    body = "\n" + line(args.goal) + "\n" + rest
            elif command == "archive":
                identity["archived"] = True
            else:
                require(identity.pop("archived", False), "This project is already active.")
            index[self.root.name] = identity
            updated = header(identity) + body
            require(read_file(path) == original, "Concurrent edit in PROJECT.md. Retry.")
            write_file(path, updated)
            try:
                save_index(self.home, index)
            except (OSError, ValueError):
                if read_file(path) == updated:
                    write_file(path, original)
                raise

    @staticmethod
    def bind(links, link, replace):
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

    def record(self, data):
        kind, key = data["kind"], data["id"]
        if kind in TOPIC_KINDS:
            record_evidence(self, data)
            return

        if kind in decisions.KINDS:
            decisions.record_decision(self, data)
            return
        path = f"{kind}s/{key}.md"
        current = self.read(path)
        heading = f"# {data['title']}\n"
        require(not current or current.startswith(heading), f"Title conflict in {path}.")
        fields = [field(k, data[k]) for k in (*FIELDS[kind], *OPTIONAL[kind], "tags") if k in data and k != "title"]
        entry = "\n".join(fields) + "\n"
        if not current.endswith("\n" + entry):
            self.pending[path] = (current or heading) + f"\n## {date.today().isoformat()}\n\n{entry}"

    def index(self, project):
        before, after = split_index(project)
        rows = []
        for folder, (section, detail) in FOLDERS.items():
            names = {f"{folder}/{p.name}" for p in (self.root / folder).glob("*.md")}
            names.update(p for p in self.pending if p.startswith(folder + "/"))
            links = []
            questions = []
            for name in sorted(names):
                text = self.read(name)
                require(text.startswith("# "), f"Missing title in {name}.")
                if folder == "decisions":
                    status = decisions.state(text)
                    if status not in decisions.CLOSED:
                        target = questions if status == "open" else links
                        target.append(decisions.summary(name, text))
                    continue
                status = last_field(text, "status")
                if folder == "tasks" and status == "done":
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
            if questions:
                rows.append("## Open design questions\n\n" + "\n".join(questions))
            if links:
                rows.append(f"## {section}\n\n" + "\n".join(links))
        return before + "\n\n".join([INDEX_START, *rows, INDEX_END]) + after

    def brief(self, project, args):
        # Read the saved index without loading unrelated topics or archived work.
        stream = StringIO(project)
        identity = self.identity(stream)
        manifesto = (SKILL / "MANIFESTO.md").as_uri()
        body = stream.read()
        if args.focus:
            before, after = split_index(body)
            body = before.rstrip() + "\n" + after
        if identity.get("archived"):
            body = "\nArchived (read only)\n" + body
        if args.bindings:
            body += "\n" + json.dumps(identity, ensure_ascii=False)
        parts = [f"# {identity['name']}\n" + body, f"[Manifesto]({manifesto})"]
        if args.base:
            verify(self, args.base)
        for task in args.task:
            text = self.read(f"tasks/{slug(task)}.md")
            require(text, "Unknown task.")
            parts.append(text.splitlines()[0] + "\n\n## " + text.rsplit("\n## ", 1)[-1])
        require(not args.check_library or args.decision, "Select a decision to compare Library citations.")
        for folder, keys in (("decisions", args.decision), ("changes", args.change)):
            for key in keys:
                text = self.read(f"{folder}/{slug(key)}.md")
                require(text, f"Unknown record in {folder}.")
                parts.append(text)
                if folder == "decisions" and args.check_library:
                    parts.append("Library comparison " + json.dumps(decisions.citation_status(text)))
        for locator in args.evidence:
            topic, _, key = locator.partition("/")
            block, entries = series(self, topic, slug(key))
            require(entries, "Unknown evidence.")
            parts.append(block)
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
        transaction.ready(self.root)
        project = header(self.identity(stream, writing=True)) + stream.read()
        require(isinstance(records, list) and records, "Supply a nonempty JSON array on stdin.")
        seen = {}
        for record in records:
            data = validate(record)
            kind = data["kind"]
            group = "decision" if kind in decisions.KINDS else data.get("topic", kind)
            identity = (group, data["id"])
            if identity in seen:
                require(seen[identity] == data, f"Conflicting updates for {data['id']}.")
                continue
            seen[identity] = data
            self.check_inputs(data, base["files"])
        # Resolve links against the final batch regardless of input order.
        choices = {key: data for (group, key), data in seen.items() if group == "decision"}
        for (group, _), data in seen.items():
            if group != "decision":
                self.record(data)
        for data in choices.values():
            require(data.get("replaces") not in choices, "Cannot update and replace the same decision together.")
            self.record(data)
        if choices or self.evidence_changes:
            decisions.reconcile(self, choices)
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
        transaction.commit(self, changed, write_file)
        print("Updated " + ", ".join(changed) if changed else "No changes.")

    def check_inputs(self, data, files):
        kind = data["kind"]
        if kind in TOPIC_KINDS:
            paths = [topic_path(data["topic"])]
        elif kind in decisions.KINDS:
            paths = decisions.input_paths(self, data)
        else:
            paths = [f"{kind}s/{data['id']}.md"]
        for path in paths:
            require(path in files or not self.read(path),
                    f"Missing original revision for {path}. Include it in the brief and reconcile.")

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
    for action in ("edit", "archive", "restore", "unlink"):
        manage = commands.add_parser(action, help=f"{action.capitalize()} a project or binding.")
        manage.add_argument("id")
        manage.add_argument("--base", required=True)
        if action == "edit":
            manage.add_argument("--name")
            manage.add_argument("--goal")
            aliases = manage.add_mutually_exclusive_group()
            aliases.add_argument("--alias", action="append")
            aliases.add_argument("--clear-aliases", action="store_true")
        if action == "unlink":
            manage.add_argument("path")
            manage.add_argument("--scope")
    recover = commands.add_parser("recover", help="Undo an interrupted batch.")
    recover.add_argument("id")
    commands.add_parser("reindex", help="Rebuild the private index from project identities.")
    brief = commands.add_parser("brief", help="Read a project and optionally expand a task or topic.")
    brief.add_argument("id")
    brief.add_argument("--focus", action="store_true", help="Omit the global summary.")
    brief.add_argument("--bindings", action="store_true", help="Show this project's identity and links.")
    brief.add_argument("--check-library", action="store_true", help="Compare selected decision citations.")
    brief.add_argument("--evidence", action="append", default=[], help="Read just one topic/id item.")
    inspection.add_search(commands)
    check = commands.add_parser("check", help="Check a project without modifying it.")
    check.add_argument("id")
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
        require(project.root.is_dir(), "Unknown project. Start with init.")
        if args.command == "recover":
            with locked(project.root):
                print("Restored previous records." if transaction.recover(project.root) else "No pending batch.")
            return
        transaction.ready(project.root)
        if args.command in ("link", "unlink", "edit", "archive", "restore"):
            project.manage(args)
            print(f"Updated project {args.id}.")
            return
        if args.command in ("check", "search"):
            body = project.read("PROJECT.md")
            project.identity(StringIO(body))
            result = inspection.check(project, body) if args.command == "check" else inspection.search(project, args)
            project.check_snapshot(reading=True)
            print(result)
        elif args.command == "history":
            project.identity(StringIO(project.read("PROJECT.md")))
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
