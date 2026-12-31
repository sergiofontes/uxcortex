"""Private project identities, local storage and read-only repository matching."""

import json
import os
import re
import subprocess
import tempfile
from contextlib import contextmanager
from pathlib import Path
from urllib.parse import urlsplit

SKILL = Path(__file__).resolve().parents[1]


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


def home_path():
    home = Path(os.environ.get("UXCORTEX_HOME", "~/.uxcortex")).expanduser()
    require(home.is_absolute(), "UXCORTEX_HOME must be an absolute path.")
    require(not home.is_symlink(), "Refusing a symlink at uxcortex Home.")
    home = home.resolve()
    require(not home.is_relative_to(SKILL), "Keep uxcortex Home outside the installed skill.")
    require(not (home / "projects").is_symlink(), "Refusing a symlink at projects.")
    return home


def project_path(home, project_id):
    folder = home / "projects" / slug(project_id)
    require(not folder.is_symlink(), "Refusing a project symlink.")
    return folder


def regular_file(path):
    require(not path.is_symlink(), f"Refusing a symlink at {path.name}.")
    if not path.exists():
        return False
    require(path.is_file() and path.stat().st_nlink == 1, f"Expected a regular file at {path.name}.")
    return True


def read_file(path):
    return path.read_text(encoding="utf-8") if regular_file(path) else ""


def write_file(path, text):
    tmp = tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False)
    try:
        with tmp:
            tmp.write(text)
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


@contextmanager
def locked(directory):
    lock = directory / ".updating"
    lock.mkdir()
    try:
        yield
    finally:
        lock.rmdir()


def git(directory, *args):
    try:
        result = subprocess.run(["git", "-C", str(directory), *args], capture_output=True, text=True)
    except FileNotFoundError:
        return ""
    return result.stdout.strip() if result.returncode == 0 else ""


def normalize_remote(value):
    """Keep only the host and repository path of supported network remotes."""
    if "://" not in value:
        scp = re.fullmatch(r"(?:[^/@:]+@)?([\w.-]+):(.+)", value)
        if not scp or len(scp[1]) == 1:
            return ""
        value = f"ssh://{scp[1]}/{scp[2]}"
    try:
        url = urlsplit(value)
        if url.scheme not in ("https", "http", "ssh", "git") or not url.hostname:
            return ""
        port = url.port
    except ValueError:
        return ""
    host = url.hostname.lower()
    if ":" in host:
        host = f"[{host}]"
    if port and port != {"https": 443, "http": 80, "ssh": 22, "git": 9418}[url.scheme]:
        host += f":{port}"
    path = url.path.strip("/").removesuffix(".git")
    return f"{host}/{path}" if path else ""


def repository(path):
    directory = Path(path).expanduser().resolve(strict=True)
    require(directory.is_dir(), "Select a directory.")
    root = git(directory, "rev-parse", "--show-toplevel")
    if not root:
        return directory, directory, ""
    remote = git(directory, "config", "--local", "--get", "remote.origin.url")
    return directory, Path(root).resolve(), normalize_remote(remote)


def repository_link(path, role, scope):
    _, root, remote = repository(path)
    link = {"path": str(root), "role": line(role)}
    if remote:
        link["remote"] = remote
    if scope:
        relative = Path(scope)
        require(not relative.is_absolute() and ".." not in relative.parts, "Use a repository-relative scope.")
        target = (root / relative).resolve(strict=True)
        require(target.is_dir() and target.is_relative_to(root), "Scope must be inside the repository.")
        if target != root:
            link["scope"] = target.relative_to(root).as_posix()
    return link


def validate_identity(data, project_id):
    require(isinstance(data, dict) and set(data) == {"id", "name", "aliases", "repositories"}
            and data["id"] == slug(project_id), "Invalid project identity. Check the ID and fields.")
    line(data["name"])
    require(isinstance(data["aliases"], list) and isinstance(data["repositories"], list),
            "Expected lists of aliases and repositories.")
    for alias in data["aliases"]:
        line(alias)
    for link in data["repositories"]:
        require(isinstance(link, dict) and not link.keys() - {"role", "path", "remote", "scope"},
                "Invalid repository link.")
        line(link.get("role"))
        require(Path(line(link.get("path"))).is_absolute(), "Expected an absolute repository path.")
        if "scope" in link:
            scope = Path(line(link["scope"]))
            require(not scope.is_absolute() and ".." not in scope.parts, "Invalid repository scope.")
        if "remote" in link:
            remote = line(link["remote"])
            require(normalize_remote("ssh://" + remote) == remote, "Expected a normalized remote.")
    return data


def header(data):
    validate_identity(data, data["id"])
    fields = {key: value for key, value in data.items() if key != "name"}
    return f"# {data['name']}\n\n```json\n{json.dumps(fields, ensure_ascii=False, indent=2)}\n```\n"


def read_header(stream, project_id):
    """Stop at the end of the identity block, before any brief or evidence."""
    title = stream.readline().rstrip("\n")
    require(title.startswith("# ") and stream.readline() == "\n" and stream.readline() == "```json\n",
            "Missing project identity in PROJECT.md.")
    lines = []
    for row in stream:
        if row.rstrip("\n") == "```":
            fields = json.loads("".join(lines))
            require(isinstance(fields, dict) and "name" not in fields, "Invalid project metadata.")
            return validate_identity({"name": title[2:], **fields}, project_id)
        lines.append(row)
    raise ValueError("Unclosed project identity in PROJECT.md.")


def load_index(home):
    path = home / "index.json"
    if not regular_file(path):
        projects = home / "projects"
        require(not projects.exists() or not any(projects.iterdir()), "Missing project index. Run reindex.")
        return {}
    index = json.loads(path.read_text(encoding="utf-8"))
    require(isinstance(index, dict), "Invalid project index. Run reindex.")
    return {key: validate_identity(item, key) for key, item in index.items()}


def save_index(home, index):
    write_file(home / "index.json", json.dumps(index, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


def rebuild_index(home):
    projects = home / "projects"
    require(projects.is_dir(), "No projects to index.")
    with locked(home):
        regular_file(home / "index.json")
        index = {}
        for folder in projects.iterdir():
            if folder.name.startswith(".") or not folder.is_dir():
                continue
            path = project_path(home, folder.name) / "PROJECT.md"
            require(regular_file(path), "Missing PROJECT.md.")
            with path.open(encoding="utf-8") as stream:
                index[folder.name] = read_header(stream, folder.name)
        save_index(home, index)


def repository_matches(index, path):
    """Compare local and remote scopes at the same depth in the working tree."""
    directory, root, remote = repository(path)
    matches = []
    for pid, item in index.items():
        for link in item["repositories"]:
            base = Path(link["path"])
            scope = Path(link.get("scope", "."))
            origin = link.get("remote")
            if directory.is_relative_to(base / scope):
                changed = origin and remote and origin != remote
                matches.append((len((base / scope).parts), pid, "conflict" if changed else "local"))
            elif remote and remote == origin and directory.is_relative_to(root / scope):
                matches.append((len((root / scope).parts), pid, "remote"))
    best = max((depth for depth, _, _ in matches), default=None)
    return [(pid, signal) for depth, pid, signal in matches if depth == best]


def resolve(home, query, path):
    index = load_index(home)
    named = set()
    if query:
        key = line(query).casefold()
        named = {pid for pid, item in index.items()
                 if key in (name.casefold() for name in (pid, item["name"], *item["aliases"]))}
    matches = repository_matches(index, path)
    found = {pid for pid, _ in matches}
    signals = {signal for _, signal in matches}
    candidates = named | found
    if not candidates:
        status = "unmatched"
    elif "conflict" in signals or (query and found and not named.intersection(found)):
        status = "conflict"
    elif len(candidates) > 1:
        status = "ambiguous"
    elif not named and signals == {"remote"}:
        status = "candidate"
    else:
        status = "match"
    return {"status": status, "matches": [{"id": pid, "name": index[pid]["name"]} for pid in sorted(candidates)]}
