"""Find, inspect or index shared Library entries without accessing Project Context."""

import argparse
import json
import subprocess
import sys
from contextlib import nullcontext
from pathlib import Path

if __name__ == "__main__":
    sys.dont_write_bytecode = True

from library_index import build, directory, publish, writer
from library_metadata import FOLDERS
from library_search import lookup, read_index, search


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    find = commands.add_parser("search", help="Find candidates by English terms, type or direct relationships.")
    find.add_argument("query", nargs="?", help="Name, alias, question or keywords.")
    find.add_argument("--related", metavar="ID", help="Restrict to direct outgoing links and backlinks.")
    find.add_argument("--type", dest="types", action="append", choices=sorted(FOLDERS),
                      help="Include this entry type. Repeat for multiple types.")
    find.add_argument("--limit", type=int, default=3, help="Maximum results (default 3).")
    show = commands.add_parser("show", help="Read one index record with relationships and backlinks.")
    show.add_argument("id", metavar="ID")
    index = commands.add_parser("index", help="Rebuild the Library index and backlinks.")
    index.add_argument("--check", action="store_true", help="Report invalid or stale files without writing.")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    try:
        library = directory(root)
        if args.command != "index":
            entries = read_index(library)
            if args.command == "show":
                result = lookup(library, entries, args.id)
            else:
                result = search(library, entries, args.query, args.related, args.types, args.limit)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return
        with nullcontext() if args.check else writer(library):
            outputs, summary = build(library)
            publish(library, outputs, args.check)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.error(str(error))
    print(f"Library index {'verified' if args.check else 'ready'}. {summary}.")


if __name__ == "__main__":
    main()
