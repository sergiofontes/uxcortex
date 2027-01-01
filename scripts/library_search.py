"""Read the bundled Library index locally and return a small set of leads."""

import json
import math
import re
import unicodedata
from collections import Counter

from library_index import FORMAT_VERSION
from library_metadata import DISCOVERY_LISTS, ID, TARGETS, entry_folder, require

# A name identifies an entry. A question or condition often reveals why it matters.
WEIGHTS = {"id": 4, "title": 4, "aliases": 4, "guiding_question": 3, "questions": 3,
           "applies_when": 2, "summary": 2, "limitations": 1, "citation": 1}
STOP = set("""a an and are as at be before by can could did do does for from had has have how i if in
into is it its might my of on or our should that the their they this to was we what when where which
who why will with would you your""".split())


def read_index(library):
    path = library / "index.json"
    require(not path.is_symlink() and path.is_file() and path.stat().st_nlink == 1,
            "Expected a local library/index.json. Use the Markdown directory if unavailable.")
    data = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(data, dict) and data.get("format_version") == FORMAT_VERSION,
            "Unsupported Library index version.")
    entries = data.get("entries")
    require(isinstance(entries, dict) and entries, "Expected entries in the Library index.")
    for key, item in entries.items():
        require(ID.fullmatch(key) and isinstance(item, dict) and item.get("id", key) == key,
                "Invalid Library entry in index.")
        require(item.get("path") == f"{entry_folder(item)}/{key}.md", f"Invalid Library path for {key}.")
        status = item.get("review_status")
        require(status in ("draft", "reviewed") and item.get("human_reviewed") is (status == "reviewed"),
                f"Inconsistent review fields for {key}.")
        require(all(isinstance(item.get(name), str) for name in ("title", "summary"))
                and all(item.get(name) is None or isinstance(item[name], str)
                        for name in ("guiding_question", "citation"))
                and all(isinstance(item.get(name), list) and all(isinstance(s, str) for s in item[name])
                        for name in DISCOVERY_LISTS), f"Invalid discovery metadata for {key}.")
        for direction in ("relationships", "backlinks"):
            links = item.get(direction)
            require(isinstance(links, dict) and all(
                field in TARGETS and isinstance(ids, list)
                and all(isinstance(target, str) and target in entries for target in ids)
                for field, ids in links.items()), f"Invalid {direction} for {key}.")
    return entries


def lookup(library, entries, key):
    """Only return paths to bundled entries. Never search unrelated files for an ID."""
    require(key in entries, f"Unknown Library entry {key}.")
    item = entries[key]
    target = library
    for part in item["path"].split("/"):
        target /= part
        require(not target.is_symlink(), f"Refusing a symlink for {key}.")
    require(target.is_file() and target.stat().st_nlink == 1, f"Missing Library entry file for {key}.")
    return {"id": key, **item}


def normalize(text):
    folded = unicodedata.normalize("NFKD", text.casefold())
    plain = "".join(c for c in folded if not unicodedata.combining(c))
    return " ".join(re.findall(r"[^\W_]+", plain))


def terms(text):
    # Fold common English inflections without requiring a language model or a dictionary.
    result = set()
    for word in normalize(text).split():
        if word in STOP:
            continue
        if len(word) > 4 and word.endswith("s") and not word.endswith(("ss", "is", "us")):
            word = word[:-1]
        if len(word) > 5 and word.endswith("ing"):
            word = word[:-3]
        result.add(word)
    return result


def match_fields(key, item, wanted):
    """Count each term once per field regardless of the length of its list."""
    matches = {}
    for field in WEIGHTS:
        value = key if field == "id" else item.get(field)
        if value:
            hits = wanted & terms(" ".join(value) if isinstance(value, list) else value)
            if hits:
                matches[field] = hits
    return matches


def search(library, entries, query, related=None, types=(), limit=3):
    require(limit > 0, "Use a positive result limit.")
    require(query is not None or related or types, "Supply a query, --type or --related ID.")
    phrase = normalize(query or "")
    require(query is None or phrase, "Supply a nonempty search query.")
    wanted = terms(phrase)
    neighbors = {}
    if related:
        origin = lookup(library, entries, related)
        for direction in ("relationships", "backlinks"):
            for field, ids in origin[direction].items():
                for key in ids:
                    neighbors.setdefault(key, []).append(f"{direction}.{field}")

    candidates = []
    frequency = Counter()
    for key, item in entries.items():
        if (related and key not in neighbors) or (types and item["type"] not in types):
            continue
        names = [key, item["title"], *item["aliases"]]
        exact = bool(phrase) and any(normalize(name) == phrase for name in names)
        matches = match_fields(key, item, wanted) if wanted else {}
        if query is not None and not exact and not matches:
            continue
        weights = {}
        for field, words in matches.items():
            for word in words:
                weights[word] = max(weights.get(word, 0), WEIGHTS[field])
        frequency.update(weights.keys())
        candidates.append((key, exact, matches, weights))

    def rank(candidate):
        key, exact, _, weights = candidate
        # Give rarer terms more influence. Break ties consistently across installations.
        score = math.fsum(weight * math.log1p(len(candidates) / frequency[word])
                          for word, weight in weights.items())
        return (not exact, -score, key)

    results = []
    for key, _, matches, _ in sorted(candidates, key=rank)[:limit]:
        entry = lookup(library, entries, key)
        fields = ("id", "type", "title", "path", "summary", "review_status", "source_access")
        result = {field: entry[field] for field in fields if field in entry}
        if query is not None:
            result["matched_fields"] = list(matches)
        if related:
            result["via"] = neighbors[key]
        results.append(result)
    return results
