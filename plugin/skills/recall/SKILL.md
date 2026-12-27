---
name: recall
description: Answer from the user's own notes. Use when they ask what they said, wrote, decided or planned, about their projects, preferences or earlier work, or when an answer depends on something they may have noted.
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" *) Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" *)
---

# Recall

The program is `${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py` (in Codex: `scripts/vestigium.py`, two folders above this skill). Run it by itself, not joined with other commands: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" where`, with `python` in place of `python3` on Windows.

1. `find <the words that matter>`. Try other words, a name or a wider subject before giving up: a note about "revision" may answer a question about "studying".
2. Open the best one to three notes with `show "<path from find>"` and read the part that answers. The line that `find` shows is not the whole note.
3. Prefer the newest decision over plans and drafts. If two notes disagree, say so with both dates and ask which counts.
4. Answer first, then name the note it came from.

If the notes don't answer it, say "I can't find that in your notes" and what you searched for. Don't fill the hole with a likely answer. If private notes were left out, say that they weren't searched, not that there is nothing.
