---
name: start
description: Make a new Vestigium vault (a folder of notes for long-term memory), or connect one the user has. Use when the user wants to set up, start or change their vault, second brain or long-term memory.
allowed-tools: Bash(python3 "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" *) Bash(python "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" *) PowerShell(python "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" *)
---

# A vault of their own

The program is `${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py` (in Codex: `scripts/vestigium.py`, two folders above this skill). Run it by itself, not joined with other commands: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/vestigium.py" where`, with `python` in place of `python3` on Windows.

1. `where` shows whether there is a vault already. If there is, say so and ask what they want instead.
2. For a new one, ask for a name and a place only if they didn't say. Then: `new "My notes" --in "<folder>"`. Without `--in` it goes in Documents. `--universe` adds the galaxy view for Obsidian, which the user has to allow under Community plugins.
3. For notes they have already: `use "<folder>"`. It changes nothing in them. Read a few notes to learn how they are sorted, and offer to write that down in `How this vault works.md`.
4. Ask for three things to begin with: what they are working on, what they want to be reminded of, and how they like their answers. Save facts with the `remember` skill, and make one note for each project from `Templates/Project.md`.

Finish by showing two things they can say, such as "what did I decide about ...?" and "what should I do today?".
