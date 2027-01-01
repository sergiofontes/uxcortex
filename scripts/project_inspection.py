"""Read-only inspection and scoped discovery within one selected project."""

import json
import re
from datetime import date

import project_decisions as decisions
from project_evidence import TOPICS, dependencies, last_field, series, topic_path
from project_store import require, slug

FACETS = ("feature", "flow", "audience", "platform")


def tags(value):
    require(isinstance(value, list) and all(isinstance(item, str) for item in value),
            "Use a list of tags.")
    for item in value:
        group, _, key = item.partition(":")
        require(group in FACETS, f"Choose a tag prefix from {FACETS}.")
        slug(key)
    return json.dumps(sorted(set(value)), ensure_ascii=False)


def evidence_keys(project):
    keys = set()
    for topic in TOPICS:
        text = project.read(topic_path(topic))
        for key in re.findall(r"^<!-- (?:end )?[a-z]+ ([a-z0-9-]+) -->$", text, re.M):
            keys.add((topic, slug(key)))
    for path in (project.root / "history/evidence").glob("*.json"):
        topic, _, key = path.stem.partition("--")
        require(topic in TOPICS, "Invalid archive name.")
        keys.add((topic, slug(key)))
    return sorted(keys)


def check(project, body):
    """Validate derived summaries, archives and outstanding dependencies without writing."""
    require(project.index(body) == body, "Stale PROJECT.md summary. Review the records and refresh the index.")
    versions = {}
    for topic, key in evidence_keys(project):
        _, entries = series(project, topic, key)
        versions[topic, key] = len(entries)
    decisions.reconcile(project, {})  # validates graph order and missing decisions
    for path in (project.root / "decisions").glob("*.md"):
        text = project.read(decisions.decision_path(path.stem))
        status = decisions.state(text)
        require(status in (*decisions.CLOSED, "active", "needs-review", "open"),
                f"Invalid status in {path.name}.")
        for name, folder in decisions.LINKS.items():
            for target in decisions.related(text, name):
                other = project.read(f"{folder}/{target}.md")
                require(other, f"Missing {target} in {path.name}.")
                if name == "depends_on" and status == "active":
                    require(decisions.state(other) == "active", f"Review dependency {target} in {path.name}.")
        for label in ("based on", "observed in"):
            for key, version in dependencies(text, label).items():
                latest = versions.get(key, 0)
                require(version <= latest, f"Missing evidence for {path.name}.")
                if version == latest or status in decisions.CLOSED:
                    continue
                if label == "observed in":
                    flagged = last_field(text, "evaluation") == "needs-recheck"
                else:
                    flagged = status == "needs-review" or (status == "open" and
                              last_field(text.rsplit("- **Based on** ", 1)[-1], "impact"))
                require(flagged, f"Stale {label} reference in {path.name}. Review the evidence.")
    return "Project records and index verified."


def add_search(commands):
    parser = commands.add_parser("search", help="Find records in one selected project.")
    parser.add_argument("id")
    parser.add_argument("query", nargs="?", default="")
    parser.add_argument("--kind", choices=("task", "decision", "evidence", "change"))
    for group in FACETS:
        parser.add_argument("--" + group)
    parser.add_argument("--artifact", help="Part of an artifact locator, including linked tasks.")
    parser.add_argument("--older-than", type=int, help="Minimum age in days, including unknown dates.")
    parser.add_argument("--limit", type=int, default=10)
    parser.add_argument("--offset", type=int, default=0)


def artifacts(text):
    return re.findall(r"^- \*\*Artifact\*\* (.+)$", text, re.M) + [
        row[4:] for block in re.findall(r"^- \*\*Artifacts\*\*\n((?:  - .+\n?)+)", text, re.M)
        for row in block.splitlines()]


def candidates(project, kind):
    for folder in ("tasks", "decisions", "changes"):
        if kind and folder != kind + "s":
            continue
        for path in sorted((project.root / folder).glob("*.md")):
            key = slug(path.stem)
            text = project.read(f"{folder}/{key}.md")
            require(text.startswith("# "), f"Missing title in {path.name}.")
            dates = re.findall(r"^## (\d{4}-\d{2}-\d{2})$", text, re.M)
            status = decisions.state(text) if folder == "decisions" else last_field(text, "status")
            yield folder[:-1], key, text, text.splitlines()[0][2:], status, dates[-1] if dates else None
    if kind in (None, "evidence"):
        for topic, key in evidence_keys(project):
            text, entries = series(project, topic, key)
            latest = entries[-1]
            yield "evidence", f"{topic}/{key}", text, latest["text"], latest["kind"], latest["recorded_on"]


def search(project, args):
    require(1 <= args.limit <= 100 and args.offset >= 0, "Use a limit of 1–100 and a nonnegative offset.")
    require(args.older_than is None or args.older_than >= 0, "Use a nonnegative age.")
    wanted = {group + ":" + slug(getattr(args, group)) for group in FACETS if getattr(args, group)}
    terms = args.query.casefold().split()
    matches = []
    for kind, key, text, title, status, recorded in candidates(project, args.kind):
        labels = json.loads(last_field(text, "tags") or "[]")
        tags(labels)
        if not wanted.issubset(labels):
            continue
        if args.older_than is not None and recorded:
            if (date.today() - date.fromisoformat(recorded)).days < args.older_than:
                continue
        if args.artifact:
            locators = artifacts(text)
            if kind == "decision":
                for task in decisions.related(text, "related_tasks"):
                    locators.extend(artifacts(project.read(f"tasks/{task}.md")))
            if not any(args.artifact.casefold() in item.casefold() for item in locators):
                continue
        title_match = (key + " " + title).casefold()
        full = title_match + " " + text.casefold()
        if all(term in full for term in terms):
            score = sum(term in title_match for term in terms)
            result = dict(kind=kind, id=key, title=title[:180], status=status, tags=labels, recorded_on=recorded)
            matches.append((-score, kind, key, result))
    rows = sorted(matches)[args.offset:args.offset + args.limit]
    return json.dumps({"total": len(matches), "matches": [row[-1] for row in rows]}, ensure_ascii=False)
