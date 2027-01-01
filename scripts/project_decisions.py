"""Append the history of a design question and reconcile explicit dependencies."""

import hashlib
import json
from datetime import date
from graphlib import CycleError, TopologicalSorter

from project_evidence import check_references, dependencies, field, last_field, references, topic_path
from project_store import SKILL, line, require, slug

KINDS = ("decision", "decision-update", "review")
PHASES = ("discovery", "definition", "exploration", "convergence", "execution", "evaluation")
IMPLEMENTATION = ("not-started", "in-progress", "partial", "implemented")
EVALUATIONS = ("pending", "supported", "contradicted", "inconclusive")
CLOSED = ("retired", "superseded")
LINKS = {"related_tasks": "tasks", "related_changes": "changes", "depends_on": "decisions"}
LISTS = ("constraints", "assumptions", "tensions", "alternatives", "criteria", "consequences", "artifacts")
COMMON = ("phase", "notes", "next", "related_tasks", "related_changes", "library", "library_notes", "artifacts")
INQUIRY = ("context", "intent", "constraints", "assumptions", "tensions", "alternatives",
           "criteria", "recommendation")
CHOICE = ("choice", "who", "why", "consequences", "expected_outcome", "revisit", "implementation", "replaces")
PROGRESS = ("implementation", "expected_outcome", "observed_outcome", "observed_in", "evaluation", "learning")
ORDER = ("title", "tags", "question", "phase", "context", "intent", "constraints", "assumptions", "tensions",
         "alternatives", "criteria", "recommendation", "choice", "who", "why", "evidence", "revisit",
         "based_on", "release_evidence", "replaces", "consequences", "expected_outcome", "implementation", "artifacts",
         "observed_outcome", "observed_in", "evaluation", "learning", "notes", "next", "related_tasks", "related_changes",
         "depends_on", "library", "library_revisions", "library_notes")


def check_library(ids):
    """Check new citations only. Historical decisions survive changes of installation."""
    from library_index import directory
    from library_search import lookup, read_index

    library = directory(SKILL)
    entries = read_index(library)
    versions = {}
    for key in ids:
        item = lookup(library, entries, key)
        text = (library / item["path"]).read_text(encoding="utf-8")
        versions[key] = hashlib.sha256(text.encode("utf-8")).hexdigest()
    return versions


def saved_citations(text):
    raw = last_field(text, "library revisions")
    saved = json.loads(raw) if raw else {}
    require(isinstance(saved, dict), "Invalid Library revisions.")
    return saved


def citation_status(text):
    saved = saved_citations(text)
    results = {}
    for key in related(text, "library"):
        try:
            current = check_library([key])[key]
        except (OSError, ValueError):
            results[key] = "unavailable"
        else:
            results[key] = ("unversioned" if key not in saved else
                            "unchanged" if current == saved[key] else "changed")
    return results


def validate_decision(record):
    kind, key = line(record["kind"]), slug(record.get("id"))
    data = {"kind": kind, "id": key}
    allowed = set(COMMON)
    if kind == "decision":
        status = record.get("status", "active")
        require(status in ("open", "active"), "A decision starts open or records an authorized choice.")
        allowed.update(INQUIRY)
        allowed.update(("status", "title", "question", "evidence", "based_on", "depends_on"))
        data["status"] = status
        if status == "active":
            allowed.update(CHOICE)
            legacy = {"title", "evidence", "revisit"} <= record.keys() and "question" not in record
            require("who" in record and "why" in record and ("choice" in record or legacy),
                    "A choice needs the selected direction, who chose it and why.")
    elif kind == "review":
        status = record.get("status")
        require(status in ("active", "retired", "needs-review") and {"who", "why"} <= record.keys(),
                "A review needs active, retired or needs-review, plus who and why.")
        allowed.update(("status", "who", "why"))
        if status == "active":
            allowed.update(("based_on", "depends_on", "revisit", "release_evidence"))
    else:
        allowed.update(INQUIRY)
        allowed.update(PROGRESS)
    extra = record.keys() - allowed - {"kind", "id"}
    require(not extra, f"Unexpected {kind} fields {sorted(extra)}.")
    require(record.keys() - {"kind", "id", "status"}, "Supply a decision update.")
    for name in ORDER:
        if name not in record:
            continue
        value = record[name]
        if name in ("based_on", "observed_in", "release_evidence"):
            references(value)
            require(value or (name == "based_on" and record.get("release_evidence")),
                    "Only a review releasing evidence can clear its basis.")
        elif name in LINKS or name == "library":
            require(isinstance(value, list), f"{name} needs a list of IDs.")
            value = [slug(item) for item in value]
            require(len(value) == len(set(value)), f"Duplicate ID in {name}.")
            if name == "depends_on":
                require(key not in value, "A decision cannot depend on itself.")
            if name == "library":
                data["library_revisions"] = check_library(value) if value else {}
        elif name == "library_notes":
            require(isinstance(value, dict) and value and value.keys() <= set(data.get("library", [])),
                    "Key library_notes by IDs supplied in library in this update.")
            value = {entry: line(value[entry]) for entry in data["library"] if entry in value}
        elif name in LISTS:
            require(isinstance(value, list) and value, f"{name} needs a nonempty list of descriptions.")
            value = [line(item) for item in value]
        else:
            value = line(value)
        data[name] = value
    if "release_evidence" in data:
        require("based_on" in data, "Supply the remaining evidence, even if empty.")
    if "evaluation" in data:
        require(data["evaluation"] in EVALUATIONS, f"Choose an evaluation from {EVALUATIONS}.")
    if "observed_in" in data:
        require("observed_outcome" in data, "Explain what the observations showed.")
    if "phase" in data:
        require(data["phase"] in PHASES, f"Choose a design phase from {PHASES}.")
    if "implementation" in data:
        require(data["implementation"] in IMPLEMENTATION, f"Choose implementation from {IMPLEMENTATION}.")
    if "replaces" in data:
        require(slug(data["replaces"]) != key, "A decision cannot replace itself.")
    if kind == "review":
        data["status"] = status
    return data


def state(text):
    if last_field(text, "replaced by"):
        return "superseded"
    # Unlabelled decisions in format 1 already represent choices.
    return last_field(text, "status") or "active"


def decision_path(key):
    return f"decisions/{slug(key)}.md"


def related(text, name):
    raw = last_field(text, name.replace("_", " "))
    if not raw:
        return []
    ids = json.loads(raw)
    require(isinstance(ids, list), f"Invalid {name} in decision history.")
    return [slug(key) for key in ids]


def input_paths(project, data):
    path = decision_path(data["id"])
    paths = [path]
    if "replaces" in data:
        paths.append(decision_path(data["replaces"]))
    for name, folder in LINKS.items():
        paths.extend(f"{folder}/{key}.md" for key in data.get(name, []))
    for name in ("based_on", "observed_in"):
        paths.extend(topic_path(ref["topic"]) for ref in data.get(name, []))
    if data.get("status") == "active":
        current = project.read(path)
        if "depends_on" not in data:
            paths.extend(decision_path(key) for key in related(current, "depends_on"))
        paths.extend(topic_path(topic) for topic, _ in dependencies(current))
    return paths


def describe(name, value):
    label = name.replace("_", " ")
    if name == "library_notes":
        return field(label, "").rstrip() + "".join(f"\n  - `{key}` — {note}" for key, note in value.items())
    if name in LISTS:
        return field(label, "").rstrip() + "".join(f"\n  - {item}" for item in value)
    if name == "replaces":
        value = f"[{value}]({value}.md)"
    if isinstance(value, (list, dict)):
        value = json.dumps(value, ensure_ascii=False, sort_keys=True)
    return field(label, value)


def append(text, lines):
    return text.rstrip() + f"\n\n## {date.today().isoformat()}\n\n" + "\n".join(lines) + "\n"


def summary(path, text):
    """Expose the live question or choice without including the whole deliberation."""
    status = state(text)
    title = text.splitlines()[0][2:]
    question = last_field(text, "question")
    choice = last_field(text, "choice")
    parts = [f"[{question or title}]({path})", status.replace("-", " ").capitalize()]
    if choice and choice != (question or title):
        parts.append(choice)
    if status == "needs-review":
        # Only show reasons raised since the most recent confirmation.
        pending = text.rsplit(field("status", "active") + "\n", 1)[-1]
        for event in pending.split("\n## "):
            if last_field(event, "status") == status:
                parts.append(last_field(event, "impact") or last_field(event, "why"))
    if status == "open":
        impact = last_field(text.rsplit("- **Based on** ", 1)[-1], "impact")
        if impact:
            parts.append("Recheck — " + impact)
    for label in ("phase", "implementation", "evaluation", "revisit"):
        value = last_field(text, label)
        if value:
            parts.append(f"{label.capitalize()} — {value}")
    if last_field(text, "evaluation") == "needs-recheck":
        parts.append("Recheck result — " + last_field(text, "result impact"))
    action = last_field(text.rsplit("\n## ", 1)[-1], "next")
    if action:
        parts.append("Next — " + action)
    for name, folder in LINKS.items():
        ids = related(text, name)
        if ids:
            links = ", ".join(f"[{key}]({folder}/{key}.md)" for key in ids)
            parts.append(name.replace("_", " ").capitalize() + " — " + links)
    citations = related(text, "library")
    if citations:
        parts.append("Library — " + ", ".join(citations))
    return "- " + " · ".join(parts)


def record_decision(project, data):
    key, kind = data["id"], data["kind"]
    path = decision_path(key)
    current = project.read(path)
    before = state(current) if current else None
    status = data.get("status")
    title = data.get("title") or data.get("question") or data.get("choice")
    if not current:
        require(kind == "decision" and title, "Start a decision with a question or an authorized choice.")
        if status == "open":
            require("question" in data, "An open decision starts with a question.")
    elif "title" in data:
        require(current.startswith(f"# {title}\n"), "Keep the decision title stable. Reframe with question.")
    for name, folder in LINKS.items():
        if name != "depends_on":
            for target in data.get(name, []):
                require(project.read(f"{folder}/{target}.md"), f"Unknown record {folder}/{target}.")
    for name in ("based_on", "observed_in"):
        if name in data:
            check_references(project, data[name])

    if "library_revisions" in data:
        # Repeating the full ID list to cite another entry must not redate old citations.
        previous = saved_citations(current)
        for entry in related(current, "library"):
            if entry in data["library_revisions"] and entry not in data.get("library_notes", {}):
                if entry in previous:
                    data["library_revisions"][entry] = previous[entry]
                else:
                    data["library_revisions"].pop(entry)
    if "observed_outcome" in data:
        # An uncited observation must not inherit an older study's references.
        data.setdefault("observed_in", [])
    if "observed_outcome" in data or "expected_outcome" in data:
        data.setdefault("evaluation", "pending")
    if "evaluation" in data and last_field(current, "evaluation") == "needs-recheck":
        require(data.get("observed_in"), "Recheck corrected observations before updating the evaluation.")
    if data.get("evaluation") in ("supported", "contradicted", "inconclusive"):
        require(data.get("expected_outcome") or last_field(current, "expected outcome"),
                "Identify the expected outcome before evaluating it.")
        require(data.get("observed_outcome") and data.get("learning"),
                "Record the observation and explain what it means for the prediction.")
        if dependencies(current, "observed in"):
            require(data["observed_in"], "Cite current observations when re-evaluating a study.")
    lines = [describe(name, data[name]) for name in ORDER if name in data and name != "title"]
    if kind == "review":
        lines.insert(0, field("status", status))
    if kind == "decision":
        if not last_field(current, "status") and current.endswith("\n" + "\n".join(lines) + "\n"):
            return
        lines.append(field("status", status))
    if current.endswith("\n" + "\n".join(lines) + "\n"):
        return
    require(before not in CLOSED, "A retired or superseded decision is closed.")
    if kind == "decision":
        require(before in (None, "open"), "An existing choice requires a new ID and replaces.")
        if before == "open" and status == "active":
            require("choice" in data, "Name the chosen alternative when resolving an open question.")
    elif kind == "review":
        require(before != "open" or status == "retired", "An open question can be chosen or retired.")
    else:
        require(before in ("active", "needs-review"), "Record a choice before tracking implementation or outcomes.")
    if status == "active":
        prior_refs = dependencies(current)
        retained = references(data.get("based_on", []))
        released = references(data.get("release_evidence", []))
        removed = {key: version for key, version in prior_refs.items() if key not in retained}
        require(removed == released, "Recheck all prior evidence or explicitly release its prior revisions.")
    if "replaces" in data:
        prior = data["replaces"]
        old_path = decision_path(prior)
        old = project.read(old_path)
        require(old and state(old) in ("active", "needs-review"), f"Decision {prior} is not current.")
        project.pending[old_path] = append(old, [field("replaced by", f"[{key}]({key}.md)"),
                                                 field("status", "superseded")])
    project.pending[path] = append(current or f"# {title}", lines)


def reconcile(project, records):
    """Propagate changes in dependency order, including effects on unselected decisions."""
    keys = {p.stem for p in (project.root / "decisions").glob("*.md")}
    keys.update(records)
    texts = {key: project.read(decision_path(key)) for key in sorted(keys)}
    graph = {key: related(text, "depends_on") for key, text in texts.items() if state(text) not in CLOSED}
    try:
        order = list(TopologicalSorter(graph).static_order())
    except CycleError as error:
        raise ValueError("Decision dependencies form a cycle.") from error
    for key in order:
        require(key in texts, f"Unknown decision dependency {key}.")
        if key not in graph:
            continue
        text = texts[key]
        status = state(text)
        record = records.get(key, {})
        reasons = []
        for (topic, item), prior in dependencies(text).items():
            latest = project.evidence_changes.get((topic, item))
            if latest and latest != prior:
                reasons.append(f"{topic}/{item} r{prior} → r{latest}")
        results = []
        for (topic, item), prior in dependencies(text, "observed in").items():
            latest = project.evidence_changes.get((topic, item))
            if latest and latest != prior:
                results.append(f"{topic}/{item} r{prior} → r{latest}")
        if results:
            text = append(text, [field("evaluation", "needs-recheck"), field("result impact", ", ".join(results))])
            texts[key] = project.pending[decision_path(key)] = text
        for parent in graph[key]:
            parent_state = state(texts[parent])
            if parent_state == "active":
                continue
            if record.get("status") == "active":
                raise ValueError(f"Reassess dependency {parent} ({parent_state}) before confirming {key}.")
            if "depends_on" in record:
                require(parent_state not in CLOSED, f"Dependency {parent} is closed.")
            old = project.original[decision_path(parent)]
            if old and state(old) != parent_state:
                reasons.append(f"{parent} ({parent_state})")
        if reasons:
            # A changed premise can affect an investigation without creating a choice.
            new = "open" if status == "open" else "needs-review"
            texts[key] = append(text, [field("status", new), field("impact", ", ".join(reasons))])
            project.pending[decision_path(key)] = texts[key]
