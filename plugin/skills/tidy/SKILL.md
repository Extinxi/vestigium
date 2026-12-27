---
name: tidy
description: Put the user's vault in order: broken links, doubles, facts that contradict each other, projects that stand still, a full inbox. Use when they ask to clean up, sort or review their notes or memory.
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" *) Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" *)
---

# Tidy

The program is `${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py` (in Codex: `scripts/vestigium.py`, two folders above this skill). Run it by itself, not joined with other commands: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" where`, with `python` in place of `python3` on Windows.

1. Run `check`. It reads and changes nothing.
2. Mend what is certain: a link to a note that was renamed, or an inbox note with an obvious home by `How this vault works.md`.
3. For two facts about the same thing, show both with their dates and ask which counts. Many are both true: a plan and a preference don't fight.
4. For a project that stands still, ask whether it is active, waiting or finished, and write that as its `status`.
5. Never delete a note. Move it to `_to_delete/` in the vault, and say which ones lie there.

Change at most twenty notes in one go, then say what was changed, note by note.
