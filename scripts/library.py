"""Maintain the shared Library without accessing Project Context."""

import argparse
import subprocess
import sys
from contextlib import nullcontext
from pathlib import Path

if __name__ == "__main__":
    sys.dont_write_bytecode = True

from library_index import build, directory, publish, writer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True)
    index = commands.add_parser("index", help="Rebuild the Library index and backlinks.")
    index.add_argument("--check", action="store_true", help="Report invalid or stale files without writing.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    try:
        library = directory(root)
        with nullcontext() if args.check else writer(library):
            outputs, summary = build(library)
            publish(library, outputs, args.check)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
    print(f"Library index {'verified' if args.check else 'ready'}. {summary}.")


if __name__ == "__main__":
    main()
