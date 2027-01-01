"""Read the Library's flat YAML front matter and enforce the Editorial Taxonomy."""

import json
import re
from datetime import date

# Reading order in the Library directory. Each key is also a front matter type.
FOLDERS = {
    "discipline": "disciplines", "author": "authors", "work": "works",
    "concept": "concepts", "theory": "theories", "framework": "frameworks",
    "method": "methods", "tension": "tensions", "pattern": "patterns",
    "example": "examples", "research": "research", "insight": "insights",
    "case-study": "case-studies", "personal-note": "personal-notes", "source": "sources",
}
FORMATS = {"book", "article", "paper", "talk", "interview"}
ACCESS = {"full", "partial", "excerpt", "publisher-description", "related-work", "secondary-source"}
TARGETS = {FOLDERS[t]: t for t in ("author", "discipline", "concept", "source", "work",
                                   "theory", "framework", "method", "pattern", "example")}
TARGETS["related_tensions"] = "tension"
# Required and optional fields, in addition to common identity, review and discovery fields.
FIELDS = {
    "discipline": ("", "sources"),
    "author": ("", "disciplines sources"),
    "source": ("citation source_access", "source_url edition_consulted locator"),
    "work": ("format authors concepts source_access edition_consulted",
             "disciplines sources source_url related_tensions"),
    "concept": ("disciplines", "sources related_tensions"),
    "theory": ("authors sources", "works concepts disciplines"),
    "framework": ("authors sources", "works concepts disciplines theories methods"),
    "method": ("sources", "authors works concepts disciplines theories methods"),
    "insight": ("", "concepts works sources related_tensions"),
    "research": ("sources", "works concepts disciplines methods"),
    "tension": ("sources", "works concepts disciplines theories frameworks methods"),
    "pattern": ("", "concepts disciplines sources related_tensions"),
    "example": ("", "concepts patterns sources"),
    "case-study": ("", "concepts patterns examples sources frameworks methods"),
    "personal-note": ("date", "concepts works sources"),
}
DISCOVERY_LISTS = ("aliases", "questions", "applies_when", "limitations")
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
KEY = re.compile(r"([a-z_]+):(?:[ \t]+(.*))?")
QUOTED = re.compile(r"\"(?:[^\"\\]|\\.)*\"|'(?:[^']|'')*'")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def scalar(raw):
    """The editorial format uses one-line strings, true/false and null."""
    raw = raw.strip()
    require(raw, "expected a value")
    if raw[0] in "\"'":
        require(QUOTED.fullmatch(raw), "invalid quoted value")
        return json.loads(raw) if raw[0] == '"' else raw[1:-1].replace("''", "'")
    require(raw[0] not in "[]{}&*!|>@`%#" and ": " not in raw and " #" not in raw
            and not raw.startswith("- "),
            "quote this value or use a flat list")
    return {"true": True, "false": False, "null": None}.get(raw, raw)


def inline_list(raw):
    require(raw.endswith("]"), "unterminated list")
    rest, items = raw[1:-1].strip(), []
    while rest:
        quoted = QUOTED.match(rest)
        if quoted:
            value, rest = quoted[0], rest[quoted.end():].lstrip()
        else:
            value = rest.split(",", 1)[0]
            require(not any(c in value for c in "[]{}"), "expected a flat list")
            rest = rest[len(value):]
        items.append(scalar(value))
        require(not rest or rest.startswith(","), "expected a comma between items")
        rest = rest[1:].lstrip()
    return items


def front_matter(text):
    """Parse the documented YAML subset without a runtime or build dependency."""
    lines = text.splitlines()
    require(lines and lines[0] == "---", "missing YAML front matter")
    data, current, indent = {}, None, None
    for number, line in enumerate(lines[1:], 2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        try:
            if line.lstrip().startswith("- "):
                require(current is not None, "unexpected list item")
                width = len(line) - len(line.lstrip())
                require(indent is None or indent == width, "inconsistent list indentation")
                indent = width
                data[current].append(scalar(line.lstrip()[2:]))
                continue
            require(current is None or data[current], f"expected list items or [] for {current}")
            if line == "---":
                return data, "\n".join(lines[number:])
            match = KEY.fullmatch(line.rstrip())
            require(match, "expected a top-level key and a single-line value or list")
            key, value = match.groups()
            require(key not in data, f"duplicate key {key}")
            current, indent = None, None
            if not value:
                current = key
                data[key] = []
            else:
                data[key] = inline_list(value) if value.startswith("[") else scalar(value)
        except ValueError as error:
            raise ValueError(f"line {number}: {error}") from error
    raise ValueError("unterminated YAML front matter")


def discovery_requirements(kind):
    if kind in ("source", "author", "personal-note"):
        return ()
    if kind in ("discipline", "work", "example"):
        return ("questions",)
    if kind == "concept":
        return ("questions", "applies_when")
    return ("questions", "applies_when", "limitations")


def is_text(value):
    return isinstance(value, str) and value.strip() and value.splitlines() == [value] and "\0" not in value


def entry_folder(data):
    kind = data.get("type")
    require(isinstance(kind, str) and kind in FOLDERS, "unknown entry type")
    folder = FOLDERS[kind]
    if kind == "work":
        fmt = data.get("format")
        require(isinstance(fmt, str) and fmt in FORMATS, "unknown work format")
        folder += f"/{fmt}s"
    return folder


def validate(data, path):
    """Validate one entry before resolving its relationships. Return draft omissions."""
    kind, key = data.get("type"), data.get("id")
    folder = entry_folder(data)
    require(isinstance(key, str) and ID.fullmatch(key), "invalid entry ID")
    require(path.name == key + ".md", f"filename must match id {key}")
    require(path.parent.as_posix() == folder, f"{kind} belongs in {folder}/")

    required, optional = (set(names.split()) for names in FIELDS[kind])
    required.update(("id", "type", "name" if kind == "author" else "title", "review_status", "human_reviewed"))
    status = data.get("review_status")
    require(status in ("draft", "reviewed") and data.get("human_reviewed") is (status == "reviewed"),
            "review_status and human_reviewed must agree")
    if status == "reviewed":
        required.update(("reviewed_by", "reviewed_on"))
    missing = required - data.keys()
    require(not missing, f"missing required fields {sorted(missing)}")
    unknown = data.keys() - required - optional - set(DISCOVERY_LISTS) - {"summary"}
    require(not unknown, f"unsupported fields for {kind}: {sorted(unknown)}")

    for field, value in data.items():
        if field == "human_reviewed" or (field == "edition_consulted" and value is None):
            continue
        if field in TARGETS or field in DISCOVERY_LISTS:
            require(isinstance(value, list) and all(is_text(s) for s in value),
                    f"{field} must be a list of strings")
            require(len(set(s.casefold() for s in value)) == len(value), f"duplicate item in {field}")
            if field in TARGETS:
                require(field not in required or value, f"missing IDs in {field}")
                require(all(ID.fullmatch(s) for s in value), f"invalid ID in {field}")
            if field == "questions":
                require(all(q.endswith("?") for q in value), "discovery questions must end with ?")
        else:
            require(is_text(value), f"expected text in {field}")
            if field in ("date", "reviewed_on"):
                require(date.fromisoformat(value).isoformat() == value, f"invalid date in {field}")
            if field == "source_access":
                require(value in ACCESS, "invalid source_access")

    gaps = [name for name in discovery_requirements(kind) if not data.get(name)]
    require(status == "draft" or not gaps, f"reviewed entry lacks discovery metadata {gaps}")
    return gaps
