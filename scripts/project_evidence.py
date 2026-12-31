"""Keep current topic summaries separate from the history behind each decision."""

import json
import re
from datetime import date

from project_store import line, require, slug

TOPICS = ("business", "audience", "design", "engineering", "research")
TOPIC_KINDS = {
    "fact": "Verified fact",
    "report": "Report",
    "observation": "Observation",
    "hypothesis": "Hypothesis",
    "constraint": "Constraint",
}
SOURCE_FIELDS = ("text", "source", "revision")


def field(name, value):
    return f"- **{name.capitalize()}** {value}"


def last_field(text, name):
    prefix = field(name, "")
    return next((s[len(prefix):] for s in reversed(text.splitlines()) if s.startswith(prefix)), "")


def topic_path(topic):
    require(topic in TOPICS, "Invalid evidence topic.")
    return f"context/{topic.upper()}.md"


def history_path(topic, key):
    require(topic in TOPICS, "Invalid evidence topic.")
    return f"history/evidence/{topic}--{slug(key)}.json"


def block(key, entry, *, labelled=True, numbered=True):
    kind = entry["kind"]
    label = field("kind", TOPIC_KINDS[kind]) + "\n" if labelled else ""
    number = field("evidence revision", entry["evidence_revision"]) + "\n" if numbered else ""
    return (f"<!-- {kind} {key} -->\n### {key}\n\n{entry['text']}\n\n{label}"
            f"{field('source', entry['source'])}\n{field('revision', entry['revision'])}\n"
            f"{number}<!-- end {kind} {key} -->")


def series(project, topic, key):
    """Validate the current block against its archive. Read unnumbered v1 blocks lazily."""
    text = project.read(topic_path(topic))
    raw = project.read(history_path(topic, key))
    starts = re.findall(rf"^<!-- ([a-z]+) {key} -->$", text, re.M)
    ends = re.findall(rf"^<!-- end ([a-z]+) {key} -->$", text, re.M)
    if not starts and not ends:
        require(not raw and f"### {key}" not in text.splitlines(), f"Missing or occupied evidence ID {key}.")
        return "", []
    require(starts == ends and len(starts) == 1 and starts[0] in TOPIC_KINDS, f"Damaged markers for {key}.")
    kind = starts[0]
    start, end = f"<!-- {kind} {key} -->", f"<!-- end {kind} {key} -->"
    old = text[text.index(start):text.index(end) + len(end)]
    numbered = bool(last_field(old, "evidence revision"))
    if raw:
        entries = json.loads(raw)
        require(isinstance(entries, list) and entries, f"Invalid history for {key}.")
        for n, entry in enumerate(entries, 1):
            require(isinstance(entry, dict) and entry.get("kind") == kind
                    and entry.get("evidence_revision") == n, f"Invalid evidence revision for {key}.")
            for name in SOURCE_FIELDS:
                line(entry.get(name))
        require(numbered or len(entries) == 1, f"Missing revision for {key}.")
    else:
        rows = old.splitlines()
        require(not numbered and len(rows) >= 8, f"Missing history or damaged record for {key}.")
        entries = [dict(kind=kind, evidence_revision=1, recorded_on=None, text=line(rows[3]),
                        source=line(last_field(old, "source")), revision=line(last_field(old, "revision")))]
    expected = block(key, entries[-1], labelled=kind != "fact" or bool(last_field(old, "kind")),
                     numbered=numbered)
    require(old == expected, f"Conflict on {key}. Compare the local record with its history.")
    return old, entries


def archive(project, topic, key, entries):
    project.pending[history_path(topic, key)] = json.dumps(entries, ensure_ascii=False, indent=2) + "\n"


def record_evidence(project, data):
    topic, key = data["topic"], data["id"]
    old, entries = series(project, topic, key)
    previous = data.get("previous")
    if entries:
        latest = entries[-1]
        require(latest["kind"] == data["kind"], f"Keep the original evidence kind for {key}.")
        if all(latest[k] == data[k] for k in SOURCE_FIELDS):
            return
        require(previous and all(previous[k] == latest[k] for k in SOURCE_FIELDS)
                and previous["source"] == data["source"], f"Conflict on {key}. Check the last import.")
        require(previous["revision"] != data["revision"] or "correction" in data,
                "Explain the correction when the source revision has not changed.")
    else:
        require(not previous and "correction" not in data, f"No previous evidence for {key}.")
    entry = {k: v for k, v in data.items() if k not in ("previous", "topic", "id")}
    entry.update(evidence_revision=len(entries) + 1, recorded_on=date.today().isoformat())
    entries.append(entry)
    archive(project, topic, key, entries)
    path = topic_path(topic)
    current = project.read(path) or f"# {topic.capitalize()}\n"
    new = block(key, entry)
    project.pending[path] = current.replace(old, new, 1) if old else current.rstrip() + "\n\n" + new + "\n"
    project.evidence_changes[topic, key] = len(entries)


def references(refs):
    require(isinstance(refs, list) and refs, "Supply a list of evidence references in based_on.")
    result = {}
    for ref in refs:
        require(isinstance(ref, dict) and set(ref) == {"topic", "id", "revision"}
                and ref["topic"] in TOPICS and type(ref["revision"]) is int and ref["revision"] > 0,
                "Each evidence reference needs a topic, ID and positive internal revision.")
        key = (ref["topic"], slug(ref["id"]))
        require(key not in result, "Duplicate evidence reference.")
        result[key] = ref["revision"]
    return result


def dependencies(text):
    raw = last_field(text, "based on")
    return references(json.loads(raw)) if raw else {}


def check_references(project, refs):
    for (topic, key), revision in references(refs).items():
        _, entries = series(project, topic, key)
        require(len(entries) == revision, f"Missing or outdated evidence {topic}/{key} r{revision}.")
        # Preserve the baseline even when a decision first cites a legacy topic.
        if not project.read(history_path(topic, key)):
            archive(project, topic, key, entries)


def flag_changes(project, path, text):
    if not project.evidence_changes or last_field(text, "status") in ("superseded", "retired"):
        return text
    if last_field(text, "replaced by"):
        return text
    reasons = []
    for (topic, key), prior in dependencies(text).items():
        latest = project.evidence_changes.get((topic, key))
        if latest and latest != prior:
            reasons.append(f"{topic}/{key} r{prior} → r{latest}")
    if reasons:
        text = (text.rstrip() + f"\n\n## {date.today().isoformat()}\n\n"
                + field("status", "needs-review") + "\n" + field("impact", ", ".join(reasons)) + "\n")
        project.pending[path] = text
    return text
