# The agent's memory — a copy

The author's rule (2026-11-19): the agent's memory files stay in their own place, and an up-to-date copy lives here,
committed and pushed **with every commit**.

| | |
| --- | --- |
| The memory itself | the agent's folder for this workspace: `~/.claude/projects/C--Programming-WorkSpaces-Tajweed---The-Noble-Quran-and-Its-Sciences/memory/` |
| The copy | [`copy/`](copy/) — `MEMORY.md` (the index) and one file per memory |
| Made by | [`sync_memory.py`](sync_memory.py) — `python -I docs/memory/sync_memory.py` |
| When | before every commit of this repository: the pre-commit hook runs it and adds the copy to the commit; the agent also runs it by hand |

This repository is public, so the script removes two private facts on the way — the author's e-mail address and the
name of his other project — and stops if either would still be written. Everything else is copied as it is.

**If the memory folder is wiped** (it can be, on this machine): copy `copy/*.md` back into the memory folder, then put
back the two removed facts from the private notes in `C:\Programming\WorkSpaces\ai-agent-workspace\Tajweed\`.

**Between two commits** Claude Code itself copies the memory, as it is, to the author's private folder
`ai-agent-workspace\Handoff\Tajweed\memory\claude\` (the author, 2026-12-30: always up to date there): after every file it
writes and at the end of every turn. The two hooks are in `.claude/settings.json` of the workspace folder, which is in no
repository; to make it again:

```json
{
  "hooks": {
    "PostToolUse": [
      { "matcher": "Write|Edit", "hooks": [{ "type": "command", "command": "python -I \"C:/Programming/WorkSpaces/Tajweed - The Noble Quran and Its Sciences/tajweed-docs/docs/handoff/sync_handoff.py\" --memory", "timeout": 20 }] }
    ],
    "Stop": [
      { "hooks": [{ "type": "command", "command": "python -I \"C:/Programming/WorkSpaces/Tajweed - The Noble Quran and Its Sciences/tajweed-docs/docs/handoff/sync_handoff.py\" --memory", "timeout": 20 }] }
    ]
  }
}
```

A memory folder without its index `MEMORY.md` is taken as wiped, and changes no copy. A memory that was taken out is moved to
`ai-agent-workspace\Tajweed\memory-removed\`, never deleted.

**The pre-commit hook** lives in `.git/hooks/pre-commit` (git does not version hooks). On a new clone, create it with:

```sh
#!/bin/sh
# Keep the copies of the agents' memory and of the handoff folder, and the table of releases, up to date in every
# commit, and block a commit that adds a private name (docs/memory/README.md, docs/handoff/README.md).
if [ -f docs/history/build_releases.py ]; then
  python -I docs/history/build_releases.py && git add docs/history/releases.md || echo "releases.md was not refreshed"
fi
python -I docs/memory/sync_memory.py && git add docs/memory/copy && python -I docs/handoff/sync_handoff.py && git add docs/handoff/copy && python -I docs/handoff/sync_handoff.py --check-staged
```

The parent `AGENTS.md` §0 and §1 hold the same rule.
