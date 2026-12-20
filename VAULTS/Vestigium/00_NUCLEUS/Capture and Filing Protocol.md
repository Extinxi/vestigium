---
type: policy
status: active
created: 2026-12-19
updated: 2026-12-19
source: explicit user instruction
tags: [vestigium, protocol, nucleus, memory]
---

# Capture and Filing Protocol

Hub: [[NUCLEUS]] · Related: [[VESTIGIUM Working Protocol]] · [[MEMORY_POLICY]] · [[TASKS]] · [[DECISIONS]]

**Purpose:** anything important that comes up in any chat, with any AI, gets saved into the Vestigium vault and filed in the right place, so it is never lost when a chat or account ends.

**Core rule:** if it only exists in a chat, it isn't saved. The vault is the record. AI memory features (Claude memory, ChatGPT memory) are extra help, not the record.

## 1 · What counts as important

Save it if it is one of these:

| Kind | Examples |
|---|---|
| **Rule** | How AIs may act, approval limits, naming rules, safety rules |
| **System / protocol** | How the vault, the agents or a workflow works |
| **Decision** | "We chose X over Y" or "we won't do Z", with the reason |
| **Research result** | A verdict on a tool, concept or method, with sources |
| **Preference** | How you want things done (style, format, way of working) |
| **Task or idea** | Anything we might do |
| **Project state** | Where a project stands, what's left, where the files are |
| **System event** | Account moves, installs, big cleanups, new connections |

Don't save small talk, one-off answers, or anything already in the vault (update the existing note instead). **Never** save passwords, 2FA or recovery codes, API keys, tokens or full account emails. Write "stored in password manager" instead.

## 2 · Where it goes

| Kind | Home | How |
|---|---|---|
| Rule about permissions | `06_TUTELA/PERMISSIONS/` | One note per rule set |
| Other rules and policies | `06_TUTELA/POLICIES/` | One note per policy |
| System / protocol | `00_NUCLEUS/` | Policy note; link from [[VESTIGIUM Working Protocol]] |
| Decision | `07_HISTORIA/DECISIONS/` | `Title - YYYY-MM-DD.md` from [[DECISION_TEMPLATE]]; add a line to [[DECISIONS]] |
| Research result | `02_SCIENTIA/` (`SYNTHESIS/` for verdicts, `SOURCES/` for sources) | From [[RESEARCH_TEMPLATE]]; link it from its task |
| Preference | `01_MEMORIA/PREFERENCES/PREFERENCES.md` | One line, dated, marked *stated* or *inferred* |
| Task or idea | `04_OPERA/TASKS/TASKS.md` | New line, status **Idea** |
| Bigger plan | `04_OPERA/PLANS/` | Own note, linked from its task |
| Project state | `04_OPERA/PROJECTS/` | Update the project's main note |
| Reusable method | `05_ARS/PLAYBOOKS/` or `05_ARS/SKILLS/` | One note per method |
| System event | `07_HISTORIA/SYSTEM_EVENTS/` | `Event - YYYY-MM-DD.md` |
| Not sure where | `90_INBOX/INBOX.md` | The lead AI sorts it at the next review |

Every change also gets one line in [[CHANGELOG]]: `YYYY-MM-DD · who · what changed · [[note]]`.

## 3 · When

- **Straight away** for rules, decisions and system changes, in the same chat where they're decided.
- **At the end of every working session**, run the close checklist below.
- **When the vault can't be reached** (another device, an AI without access): write a short handoff at the end of the chat listing what must be filed. The next AI with vault access files it and puts it in [[INBOX]] if unsure.

## 4 · Who

- **The lead AI (Claude)** files everything and owns the structure.
- **Other agents** (Codex, ChatGPT, workstream chats) file inside their own area. If unsure, they put it in [[INBOX]] and tag the lead.
- **You** never have to file anything manually, but can correct anything.

## 5 · How a note is written

- Follow the templates in `99_TEMPLATES/`, with frontmatter `type`, `status`, `created`, `updated`, `source` and `tags`.
- Add a `Hub: · Related:` line with wikilinks so nothing is orphaned.
- One note per thing. Note names are unique across the vault.
- Mark whether something is **stated** (you said it), **decided**, **proposed**, or **inferred**.
- Date everything. When something changes, update the note and say what it replaced. Don't silently overwrite.
- Before creating a new note, search for an existing one and update that instead (no duplicates).

## 6 · Session close checklist

At the end of each working session, the lead AI checks:
1. New rules, decisions or systems → filed and indexed?
2. Research done → verdict note in `02_SCIENTIA/`, linked from its task?
3. Task statuses updated?
4. Changelog line added?
5. Anything left in a chat only → filed, or written into a handoff?

End the reply with a short **"Vault updated:"** list of the notes changed.
