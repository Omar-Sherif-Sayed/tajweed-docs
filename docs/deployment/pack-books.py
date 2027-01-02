"""Gathers the private books the backend reads into one folder, to be copied to the server.

The books (OpenITI, CC BY-NC-SA) are never in a repository. The author's private folder holds them beside their sources and
their comparisons (more than 1 GB); the backend reads only the files it names, each after its SHA-256. This script takes
the names and the checksums from the backend's own code, checks every file, and copies those files alone. It stops, and
says which, when one is missing or is not the one the code names.

    python -I docs/deployment/pack-books.py            into ai-agent-workspace/Tajweed/private-books
    python -I docs/deployment/pack-books.py --check    only checks, copies nothing
"""
import hashlib
import io
import os
import re
import shutil
import sys

WORKSPACE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
CODE = os.path.join(WORKSPACE, "tajweed-backend", "src", "main", "java", "io", "github", "omarsherifsayed", "tajweed", "business")
NAMED = re.compile(r'"([\w-]+\.json)"\s*,\s*"([0-9a-f]{64})"')
PRIVATE = os.path.normpath(os.path.join(WORKSPACE, "..", "ai-agent-workspace", "Tajweed"))
SOURCE = os.path.join(PRIVATE, "books-openiti")
TARGET = os.path.join(PRIVATE, "private-books")


def readers():
    """The classes of the backend that name a file with its SHA-256, wherever they stand: a class may move to another module."""
    for folder, _, names in os.walk(CODE):
        for name in sorted(names):
            if name.endswith(".java"):
                with io.open(os.path.join(folder, name), encoding="utf-8") as f:
                    code = f.read()
                if NAMED.search(code):
                    yield name, code


def named_files():
    """The files the backend names, each with its SHA-256; stops when a name stands without a checksum."""
    files = {}
    for reader, code in readers():
        found = NAMED.findall(code)
        if len(found) != len(re.findall(r'\.json"', code)):
            sys.exit("the books of %s could not be read: this script needs a change" % reader)
        files.update(found)
    if not files:
        sys.exit("no private book is named in %s: this script needs a change" % CODE)
    return files


def main():
    files = named_files()
    wrong = []
    for name, sha256 in sorted(files.items()):
        path = os.path.join(SOURCE, name)
        if not os.path.isfile(path):
            wrong.append(name + ": missing")
            continue
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != sha256:
                wrong.append(name + ": not the file the code names")
    if wrong:
        sys.exit("nothing was copied:\n  " + "\n  ".join(wrong))
    size = sum(os.path.getsize(os.path.join(SOURCE, name)) for name in files) / 1e6
    if sys.argv[1:] == ["--check"]:
        print("%d books, %.0f MB: all there and right" % (len(files), size))
        return
    os.makedirs(TARGET, exist_ok=True)
    for name in files:
        shutil.copyfile(os.path.join(SOURCE, name), os.path.join(TARGET, name))
    for name in os.listdir(TARGET):
        if name.endswith(".json") and name not in files:
            os.remove(os.path.join(TARGET, name))
    print("%d books, %.0f MB, in %s" % (len(files), size, TARGET))


if __name__ == "__main__":
    main()
