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
FORMAT_VERSION = 4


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
    require(not home.is_relative_to(SKILL) and not SKILL.is_relative_to(home), "Keep uxcortex Home outside the installed skill.")
    require(not (home / "projects").is_symlink(), "Refusing a symlink at projects.")
    for directory in (home, *home.parents):
        marker = directory / ".git"
        require(not marker.exists() and not marker.is_symlink(),
                "Keep uxcortex Home outside Git repositories.")
    return home


def check_location(home, links):
    for link in links:
        root = Path(link["path"]).resolve()
        require(not home.is_relative_to(root) and not root.is_relative_to(home),
                "Keep uxcortex Home separate from the Project Repository.")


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
            tmp.flush()
            os.fsync(tmp.fileno())
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


@contextmanager
def locked(directory):
    # An OS lock is released even if a writer dies before it can run finally.
    require(not (directory / ".updating").exists(), "Project update in progress. Retry.")
    path = directory / ".writer"
    regular_file(path)
    with path.open("a+b") as lock:
        try:
            if os.name == "nt":
                import msvcrt
                lock.seek(0)
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError as error:
            raise ValueError("Project update in progress. Retry.") from error
        yield


def git(directory, *args):
    try:
        result = subprocess.run(["git", "-C", str(directory), *args], capture_output=True, text=True,
                                env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"})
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
        return directory, None, "", ""
    remote = git(directory, "config", "--local", "--get", "remote.origin.url")
    head = git(directory, "rev-parse", "--verify", "HEAD")
    return directory, Path(root).resolve(), normalize_remote(remote), head


def repository_link(path, role, scope):
    directory, git_root, remote, head = repository(path)
    root = git_root or directory
    link = {"path": str(root), "role": line(role), "git": git_root is not None}
    if remote:
        link["remote"] = remote
    if head:
        link["commit"] = head
    if scope:
        relative = Path(scope)
        require(not relative.is_absolute() and ".." not in relative.parts, "Use a repository-relative scope.")
        target = (root / relative).resolve(strict=True)
        require(target.is_dir() and target.is_relative_to(root), "Scope must be inside the repository.")
        if target != root:
            require(repository(target)[1] == git_root, "Scope crosses a repository boundary.")
            link["scope"] = target.relative_to(root).as_posix()
    return link


def validate_identity(data, project_id):
    require(isinstance(data, dict) and set(data) - {"archived"} == {"id", "name", "aliases", "repositories"}
            and isinstance(data.get("archived", False), bool)
            and data["id"] == slug(project_id), "Invalid project identity. Check the ID and fields.")
    line(data["name"])
    require(isinstance(data["aliases"], list) and isinstance(data["repositories"], list),
            "Expected lists of aliases and repositories.")
    for alias in data["aliases"]:
        line(alias)
    for link in data["repositories"]:
        require(isinstance(link, dict) and not link.keys() - {"role", "path", "remote", "scope", "git", "commit"},
                "Invalid repository link.")
        if "git" in link:
            require(isinstance(link["git"], bool), "Invalid Git marker.")
        if "commit" in link:
            require(re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", line(link["commit"])), "Invalid Git commit.")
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
    fields = {"format_version": FORMAT_VERSION, **{key: value for key, value in data.items() if key != "name"}}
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
            version = fields.pop("format_version", 1)
            require(type(version) is int and version in (1, 2, 3, FORMAT_VERSION),
                    "Unsupported Project Context format. Use a compatible uxcortex installation.")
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
    for item in index.values():
        check_location(home, item["repositories"])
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


def local_signal(link, root, remote, head):
    """A path locates a checkout. Additional signals establish its continuity."""
    if root and root != Path(link["path"]):
        return "conflict", "git-root-changed"
    origin = link.get("remote")
    if origin and not remote:
        return "conflict", "origin-missing"
    if origin and origin != remote:
        return "conflict", "origin-changed"
    if link.get("git") is True and not root:
        return "conflict", "git-root-missing"
    if root and link.get("git") is False:
        return "candidate", "git-root-added"
    if origin:
        return "match", "origin-matched"
    anchor = link.get("commit")
    if anchor:
        if head and (head == anchor or git(root, "merge-base", anchor, head)):
            return "match", "shared-history"
        return "candidate", "history-unconfirmed"
    return "candidate", "path-only"


def repository_matches(index, path):
    directory, root, remote, head = repository(path)
    matches = []
    for pid, item in index.items():
        for link in item["repositories"]:
            base = Path(link["path"])
            scope = Path(link.get("scope", "."))
            if directory.is_relative_to(base / scope) and (not root or base.is_relative_to(root)):
                status, reason = local_signal(link, root, remote, head)
                signals = ["local-path", reason]
                target = base / scope
            elif remote and remote == link.get("remote") and directory.is_relative_to(root / scope):
                status, signals = "candidate", ["other-checkout", "origin-matched"]
                target = root / scope
            else:
                # A nested repository has its own identity, even without an origin.
                continue
            if scope.parts:
                signals.append("scope-matched")
            matches.append((len(target.parts), pid, status, signals))
    best = max((depth for depth, *_ in matches), default=None)
    return [(pid, status, why) for depth, pid, status, why in matches if depth == best]


def resolve(home, query, path):
    index = load_index(home)
    index = {key: item for key, item in index.items() if not item.get("archived")}
    reasons = {}
    if query:
        key = line(query).casefold()
        for pid, item in index.items():
            for field, values in (("id", [pid]), ("name", [item["name"]]), ("alias", item["aliases"])):
                if any(key == name.casefold() for name in values):
                    reasons[pid] = {field}
                    break
    named = set(reasons)
    matches = repository_matches(index, path)
    for pid, _, signals in matches:
        reasons.setdefault(pid, set()).update(signals)
    for pid in reasons:
        root = project_path(home, pid)
        path = root / "PROJECT.md"
        require(regular_file(path), "Missing project identity. Run reindex.")
        with path.open(encoding="utf-8") as stream:
            require(read_header(stream, pid) == index[pid], "Project identity changed. Run reindex.")
        check_location(home, index[pid]["repositories"])
    statuses = {status for _, status, _ in matches}
    if not reasons:
        status = "unmatched"
    elif "conflict" in statuses or (query and matches and not any(pid in named for pid, _, _ in matches)):
        status = "conflict"
        if query and not named:
            for signals in reasons.values():
                signals.add("unknown-name")
    elif len(reasons) > 1:
        status = "ambiguous"
    elif not named and statuses == {"candidate"}:
        status = "candidate"
    else:
        status = "match"
    return {"status": status, "matches": [
        {"id": pid, "name": index[pid]["name"], "signals": sorted(reasons[pid])} for pid in sorted(reasons)
    ]}
