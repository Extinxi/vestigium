---
name: today
description: A short overview of the day from the user's notes: late and coming tasks, active projects and the next step. Use when they ask what to do today, what is next, where things stand, or for a morning or weekly overview.
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" *) Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" *)
---

# Today

The program is `${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py` (in Codex: `scripts/vestigium.py`, two folders above this skill). Run it by itself, not joined with other commands: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" where`, with `python` in place of `python3` on Windows.

Run `today`. If a calendar is connected to this session, look at today and tomorrow there too. Then answer in one screen:

1. What is late or due soon, with the dates.
2. Where the active projects stand, one line each.
3. One suggestion for what to do first, and why.

Only what the notes and the calendar say. A project without a next step is worth mentioning. Leave out sections with nothing in them. For a week, do the same for the next seven days and add what was finished.
