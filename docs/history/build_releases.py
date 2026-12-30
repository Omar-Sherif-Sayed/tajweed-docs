"""Write the tables of docs/history/releases.md from git: the releases, and every commit with the pair that goes with it.

The author's wish (2026-12-30): a change log that updates itself with every release and change, with the commit, so that
the product can go back safely or a branch can start from any feature. Nothing here is typed by hand: the commits, the
dates and the tags are read from the repositories beside this one, from what is already on GitHub (origin/main), and the
database version from the migrations of the backend at that commit. Only the text above the first marker is written by
people, and it is left as it is.

Usage (from anywhere):  python -I docs/history/build_releases.py            write the tables
                        python -I docs/history/build_releases.py --check    write nothing; fail when they are out of date
Run by the pre-commit hook of this repository (docs/memory/README.md). On a computer without the other repositories it
prints a note and leaves the file as it is.
"""
import io
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.normpath(os.path.join(HERE, "..", ".."))
WORKSPACE = os.path.dirname(DOCS)
PAGE = os.path.join(HERE, "releases.md")
GITHUB = "https://github.com/Omar-Sherif-Sayed/"

# name in the tables -> (repository on GitHub, folder on this computer)
REPOSITORIES = {
    "backend": ("tajweed-backend", os.path.join(WORKSPACE, "tajweed-backend")),
    "web": ("tajweed-frontend", os.path.join(WORKSPACE, "tajweed-frontend")),
    "docs": ("tajweed-docs", DOCS),
}
MIGRATION = re.compile(r"/V(\d+(?:_\d+)*)__[^/]*\.(?:sql|java)$")
RELEASE = re.compile(r"^v\d+\.\d+\.\d+$")
START, END = "<!-- %s: written by build_releases.py -->", "<!-- end of %s -->"


# inside a hook git points these variables at the repository being committed; the others must be read as themselves
ENVIRONMENT = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def git(folder, *arguments):
    """The output of a git command in a repository; the script stops when git fails."""
    done = subprocess.run(["git", "-C", folder, *arguments], capture_output=True, encoding="utf-8", errors="strict",
                          env=ENVIRONMENT)
    if done.returncode:
        sys.exit("git %s failed in %s: %s" % (" ".join(arguments), folder, done.stderr.strip()))
    return done.stdout


def commits(folder):
    """The commits on GitHub's main, the oldest first: (hash, time as a number, day, first line of the message)."""
    out = git(folder, "log", "origin/main", "--first-parent", "--reverse", "--format=%H%x1f%ct%x1f%cs%x1f%s")
    rows = [line.split("\x1f") for line in out.splitlines()]
    return [(h, int(t), day, subject) for h, t, day, subject in rows]


def database_versions(folder):
    """For every backend commit, the newest migration it holds (for example 1.24.0), or an empty text before the first."""
    out = git(folder, "log", "origin/main", "--first-parent", "--reverse", "--no-renames", "--name-status",
              "--format=%x1e%H", "--", "src/main")
    held, versions = set(), {}
    for block in out.split("\x1e")[1:]:
        lines = block.strip().splitlines()
        for line in lines[1:]:
            if not line:
                continue
            state, path = line.split("\t", 1)
            found = MIGRATION.search(path)
            if found:
                number = tuple(int(n) for n in found.group(1).split("_"))
                held.discard((number, path)) if state == "D" else held.add((number, path))
        versions[lines[0]] = ".".join(str(n) for n in max(held)[0]) if held else ""
    result, last = {}, ""
    for h, *_ in commits(folder):
        last = versions.get(h, last)
        result[h] = last
    return result


def link(name, commit):
    """A commit as a link to its page on GitHub, where its check mark also is."""
    return "[`%s`](%s%s/commit/%s)" % (commit[:7], GITHUB, REPOSITORIES[name][0], commit) if commit else "—"


def cell(text):
    """A text that cannot break a table or be read as HTML."""
    return text.replace("|", "\\|").replace("<", "&lt;").strip()


def tags(folder):
    """The release tags of a repository: name -> (commit, day of the tag, first line of its message)."""
    out = git(folder, "for-each-ref", "refs/tags",
              "--format=%(refname:short)%1f%(*objectname)%1f%(objectname)%1f%(creatordate:short)%1f%(contents:subject)")
    found = {}
    for line in out.splitlines():
        name, target, own, day, note = line.split("\x1f")
        if RELEASE.match(name):
            found[name] = (target or own, day, note)
    return found


def releases_table(database):
    """One row per release, the newest first; a tag missing in one of the three repositories is said."""
    held = {name: tags(folder) for name, (_, folder) in REPOSITORIES.items()}
    names = sorted(set().union(*held.values()), key=lambda n: [int(x) for x in n[1:].split(".")], reverse=True)
    if not names:
        return ["No release has been tagged yet."]
    lines = ["| Release | Date | What | Backend | Web | Documents | Database |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for n in names:
        _, day, note = next(held[r][n] for r in ("docs", "backend", "web") if n in held[r])
        points = [link(r, held[r][n][0]) if n in held[r] else "⚠ no tag" for r in ("backend", "web", "docs")]
        version = database.get(held["backend"][n][0], "") if n in held["backend"] else ""
        lines.append("| **%s** | %s | %s | %s | %s |" % (n, day, cell(note), " | ".join(points), version or "—"))
    return lines


def changes_table(database):
    """Every commit of the backend and the web, day by day, the newest first, with the state of both after it."""
    every = [(t, i, name, h, day, subject) for name in ("backend", "web")
             for i, (h, t, day, subject) in enumerate(commits(REPOSITORIES[name][1]))]
    state, rows = {"backend": "", "web": ""}, []
    for _, _, name, h, day, subject in sorted(every, key=lambda c: (c[0], c[2], c[1])):
        state[name] = h
        rows.append((day, name, subject, state["backend"], state["web"]))
    lines, current = [], None
    for day, name, subject, backend, web in reversed(rows):
        if day != current:
            lines += ["", "### %s" % day, "", "| In | Change | Backend | Web | Database |", "| --- | --- | --- | --- | --- |"]
            current = day
        points = [("**%s**" % link(r, h)) if r == name else link(r, h) for r, h in (("backend", backend), ("web", web))]
        lines.append("| %s | %s | %s | %s |" % (name, cell(subject), " | ".join(points), database.get(backend, "") or "—"))
    return lines[1:]


def replace(text, name, lines):
    """The page with the part between a pair of markers written again."""
    start, end = START % name, END % name
    if text.count(start) != 1 or text.count(end) != 1:
        sys.exit("releases.md: the markers of «%s» are missing or doubled" % name)
    head, rest = text.split(start)
    return head + start + "\n\n" + "\n".join(lines) + "\n\n" + end + rest.split(end)[1]


def main():
    """Write the page, or only compare it with --check."""
    sys.stdout.reconfigure(encoding="utf-8")
    missing = [r for r, folder in REPOSITORIES.values() if not os.path.exists(os.path.join(folder, ".git"))]
    if missing:
        print("releases: %s not beside this repository, releases.md left as it is" % ", ".join(missing))
        return
    with io.open(PAGE, encoding="utf-8") as f:
        old = f.read()
    database = database_versions(REPOSITORIES["backend"][1])
    new = replace(replace(old, "releases", releases_table(database)), "changes", changes_table(database))
    if "--check" in sys.argv[1:]:
        if new != old:
            sys.exit("releases.md is out of date: run python -I docs/history/build_releases.py")
        print("releases.md is up to date")
        return
    if new != old:
        with io.open(PAGE, "w", encoding="utf-8", newline="\n") as f:
            f.write(new)
    print("releases: releases.md %s" % ("written" if new != old else "already up to date"))


if __name__ == "__main__":
    main()
