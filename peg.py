#!/usr/bin/env python3
"""Search, verify or export a single source from the Slop Big Peg archive."""
import argparse
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent


def load():
    global sources, index
    sources = {s["path"]: s for s in json.loads((ROOT / "sources.json").read_text("utf-8"))}
    with (ROOT / "index.jsonl").open(encoding="utf-8") as f:
        records = [json.loads(line) for line in f]
    index = {r["path"]: r for r in records}
    if len(index) != len(records):
        raise ValueError("Duplicate index path")


def check(data, record):
    if len(data) != record["bytes"] or hashlib.sha256(data).hexdigest() != record["sha256"]:
        raise ValueError(f'Content mismatch for {record["path"]}')
    return data


@lru_cache(maxsize=3)
def source(path):
    src = sources[path]
    data = b"".join((ROOT / part).read_bytes() for part in src["files"])
    return check(data, src)


def document(data):
    try:
        import pymupdf
    except ImportError:
        raise SystemExit("Reading embedded PDF files requires PyMuPDF. All other lookups use the standard library.")
    return pymupdf.open(stream=data, filetype="pdf")


@lru_cache(maxsize=4)
def archive(path):
    return ZipFile(io.BytesIO(read(path)))


def read(path):
    parent, sep, item = path.rpartition("!")
    if not sep:
        data = source(path)
    elif parent.lower().endswith(".pdf"):
        with document(read(parent)) as doc:
            data = doc.embfile_get(item)
    else:
        data = archive(parent).read(item)
    return check(data, index[path])


def verify(deep):
    for path in sources:
        read(path)
    print(f"Verified {len(sources)} source entries, including all split parts in order.")
    if not deep:
        return
    seen = set()

    def walk(path, data):
        check(data, index[path])
        seen.add(path)
        if path.lower().endswith(".zip"):
            with ZipFile(io.BytesIO(data)) as z:
                for entry in z.infolist():
                    if not entry.is_dir():
                        walk(path + "!" + entry.filename, z.read(entry))
        elif path.lower().endswith(".pdf"):
            with document(data) as doc:
                for name in doc.embfile_names():
                    walk(path + "!" + name, doc.embfile_get(name))
    for path in sources:
        walk(path, source(path))
    if seen != set(index):
        raise ValueError(f"Index differs at {sorted(seen ^ set(index))[:5]}")
    print(f"Verified {len(seen)} paths and {len({r['sha256'] for r in index.values()})} distinct SHA-256 digests.")


def find(args):
    results = {}
    for path, r in sorted(index.items(), key=lambda it: (it[0].count("!"), len(it[0]), it[0])):
        haystack = (json.dumps(r, ensure_ascii=False) + " " +
                    " ".join(sources.get(path, {}).get("sources", []))).casefold()
        if all(word.casefold() in haystack for word in args.terms):
            results.setdefault(path if args.all else r["sha256"], r)
    for r in results.values():
        print(json.dumps(r, ensure_ascii=False) if args.json else r["path"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(required=True, dest="action")
    search = sub.add_parser("find", help="Match every literal term in path, aliases or metadata")
    search.add_argument("terms", nargs="+")
    search.add_argument("--all", action="store_true", help="Show every matching copy")
    search.add_argument("--json", action="store_true", help="Print one metadata record per match")
    get = sub.add_parser("get", help="Read one exact index path, joining parts if necessary")
    get.add_argument("path")
    get.add_argument("-o", "--output", type=Path, help="Create a new file instead of writing to stdout")
    verify_cmd = sub.add_parser("verify", help="Check the source file bytes against the manifest")
    verify_cmd.add_argument("--deep", action="store_true", help="Check ZIP members and PDF attachments too")
    args = parser.parse_args()
    load()
    if args.action == "find":
        find(args)
    elif args.action == "verify":
        verify(args.deep)
    else:
        if args.path not in index:
            parser.error("Unknown path. Copy an exact path from find, including any ! separators.")
        data = read(args.path)
        if args.output:
            with args.output.open("xb") as out:
                out.write(data)
        elif sys.stdout.isatty() and (b"\x00" in data or data.startswith((b"PK", b"%PDF"))):
            parser.error("Use -o or redirect stdout for a binary file.")
        else:
            sys.stdout.buffer.write(data)


if __name__ == "__main__":
    main()
