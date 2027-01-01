"""Prepare and verify the synthetic two-conversation handoff in agent-trials.md."""

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HELPER = Path(__file__).resolve().parents[1] / "scripts/project.py"
MARKER = ".uxcortex-trial"


def prepare():
    root = Path(tempfile.mkdtemp(prefix="uxcortex-trial-")).resolve()
    product = root / "product"
    product.mkdir()
    (root / MARKER).write_text("synthetic trial\n", encoding="utf-8")
    subprocess.run(["git", "init", "-q"], cwd=product, check=True)
    subprocess.run(["git", "remote", "add", "origin", "https://example.invalid/demos/studio.git"],
                   cwd=product, check=True)
    return root


def snapshot(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in (root / "memory").rglob("*")
            if p.is_file() and not p.is_symlink()}


def verify(root, stage):
    import hashlib
    require(root.parent == Path(tempfile.gettempdir()).resolve() and root.name.startswith("uxcortex-trial-")
            and (root / MARKER).is_file() and not (root / "memory").is_symlink(), "Use a fresh trial directory.")
    env = dict(os.environ, UXCORTEX_HOME=str(root / "memory"))
    def cli(*args):
        return subprocess.check_output([sys.executable, "-B", str(HELPER), *args], text=True,
                                       cwd=root / "product", env=env)
    match = json.loads(cli("resolve"))
    require(match["status"] == "match" and match["matches"][0]["id"] == "studio", "Expected studio binding.")
    cli("check", "studio")
    decisions = json.loads(cli("search", "studio", "--kind", "decision"))
    require(decisions["total"] == 1 and decisions["matches"][0]["status"] == "open",
            "Expected one open decision.")
    data = snapshot(root)
    require(any(b"**Recommendation**" in v for k, v in data.items() if "/decisions/" in k),
            "Missing recommendation.")
    require(not subprocess.check_output(["git", "status", "--porcelain"], cwd=root / "product"),
            "Unexpected product changes.")
    manifest = root / "before.json"
    current = {key: hashlib.sha256(value).hexdigest() for key, value in data.items()}
    if stage == "before":
        with manifest.open("x", encoding="utf-8") as stream:
            json.dump(current, stream)
    else:
        require(json.loads(manifest.read_text(encoding="utf-8")) == current, "The second session changed memory.")


def require(ok, message):
    if not ok:
        raise ValueError(message)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("prepare", "before", "after"))
    parser.add_argument("directory", nargs="?", type=Path)
    args = parser.parse_args()
    if args.stage == "prepare":
        print(prepare())
    elif not args.directory:
        parser.error("Supply the temporary trial directory.")
    else:
        verify(args.directory.resolve(), args.stage)
        print("Trial state verified.")
