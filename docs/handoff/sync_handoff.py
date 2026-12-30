"""Keep the handoff folder between Claude and ChatGPT in step, and its copy on GitHub.

1. Copies Claude's memory (the agent's folder under ~/.claude/projects/) into
   ai-agent-workspace/Handoff/Tajweed/memory/claude/, so that ChatGPT can read it.
2. Mirrors ai-agent-workspace/Handoff/Tajweed/ (every .md file except memory/claude/, whose public copy is
   docs/memory/copy/) into docs/handoff/copy/ of this repository, removing e-mail addresses, phone numbers and the
   name of the author's other project (this repository is public).

Run from the root of tajweed-docs: python -I docs/handoff/sync_handoff.py (the pre-commit hook runs it too, then
--check-staged, which blocks a commit that adds a private name). With --memory only the first part is done: Claude Code
runs that by itself after every change of a file and at the end of every turn (docs/memory/README.md). The private names
are kept outside every repository, in ai-agent-workspace/Tajweed/private-redactions.txt.
"""
import io
import os
import re
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
HANDOFF = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "ai-agent-workspace", "Handoff", "Tajweed"))
CLAUDE_MEMORY = os.path.join(os.path.expanduser("~"), ".claude", "projects",
                             "C--Programming-WorkSpaces-Tajweed---The-Noble-Quran-and-Its-Sciences", "memory")
COPY = os.path.join(HERE, "copy")
# where a memory that left the agent's folder is moved, so that a wiped folder can never empty the copy
REMOVED = os.path.normpath(os.path.join(HERE, "..", "..", "..", "..", "ai-agent-workspace", "Tajweed", "memory-removed"))

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@(?!anthropic\.com)[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<![\w.])\+?\d[\d \-]{9,}\d(?![\w.])")
PRIVATE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..",
                                       "ai-agent-workspace", "Tajweed", "private-redactions.txt"))


def private_patterns():
    """The names that must never reach GitHub, kept outside every repository (the author, 2026-12-21)."""
    if not os.path.isfile(PRIVATE):
        sys.exit("private-redactions.txt not found (%s): nothing copied" % PRIVATE)
    lines = [l.strip() for l in io.open(PRIVATE, encoding="utf-8") if l.strip() and not l.startswith("#")]
    return re.compile("|".join("(?:%s)" % l for l in lines), re.I)


OTHER = private_patterns()


def clean(text):
    """The text with private details replaced (the copy is public)."""
    return OTHER.sub("<other project>", PHONE.sub("<phone>", EMAIL.sub("<e-mail>", text)))


def read(path):
    with io.open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def copy_memory():
    """Copies Claude's memory into the handoff folder. A memory that is gone from the source is moved to REMOVED, never
    deleted, and a source without its index MEMORY.md (a wiped folder) changes nothing."""
    if not os.path.isdir(HANDOFF):
        return
    if not os.path.isfile(os.path.join(CLAUDE_MEMORY, "MEMORY.md")):
        print("memory: no MEMORY.md in %s: the copy is left as it is" % CLAUDE_MEMORY)
        return
    target = os.path.join(HANDOFF, "memory", "claude")
    os.makedirs(target, exist_ok=True)
    names = {n for n in os.listdir(CLAUDE_MEMORY) if n.endswith(".md")}
    for n in names:
        shutil.copyfile(os.path.join(CLAUDE_MEMORY, n), os.path.join(target, n))
    for n in os.listdir(target):
        if n.endswith(".md") and n not in names:
            os.makedirs(REMOVED, exist_ok=True)
            os.replace(os.path.join(target, n), os.path.join(REMOVED, time.strftime("%Y-%m-%d-%H%M%S-") + n))


def main():
    if not os.path.isdir(HANDOFF):
        print("handoff folder not found (%s): nothing done" % HANDOFF)
        return
    copy_memory()
    wanted = {}
    for root, _, files in os.walk(HANDOFF):
        rel = os.path.relpath(root, HANDOFF).replace("\\", "/")
        if rel == "memory/claude" or rel.startswith("memory/claude/"):
            continue
        for n in files:
            if n.endswith(".md"):
                wanted[os.path.normpath(os.path.join(rel, n))] = os.path.join(root, n)
    for key, src in wanted.items():
        write(os.path.join(COPY, key), clean(read(src)))
    if os.path.isdir(COPY):
        for root, _, files in os.walk(COPY, topdown=False):
            for n in files:
                if os.path.normpath(os.path.relpath(os.path.join(root, n), COPY)) not in wanted:
                    os.remove(os.path.join(root, n))
            if root != COPY and not os.listdir(root):
                os.rmdir(root)
    print("handoff synced: %d files in docs/handoff/copy" % len(wanted))


def check_staged():
    """Blocks a commit whose added lines hold a private name, an e-mail other than the commit's own, or a phone."""
    import subprocess
    diff = subprocess.run(["git", "diff", "--cached", "-U0", "--no-color"], capture_output=True, text=True,
                          encoding="utf-8", errors="replace").stdout
    bad = [l for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++") and OTHER.search(l)]
    if bad:
        sys.exit("commit blocked: %d added line(s) name a private project (private-redactions.txt)" % len(bad))


if __name__ == "__main__":
    if sys.argv[1:] == ["--check-staged"]:
        check_staged()
    elif sys.argv[1:] == ["--memory"]:
        copy_memory()
    else:
        main()
