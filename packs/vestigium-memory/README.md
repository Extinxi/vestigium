# VESTIGIUM Memory

A skill pack from [VESTIGIUM](https://github.com/Extinxi/vestigium). Long-term Obsidian memory for Claude: recall, remember, consolidate and hand off, with a vault librarian agent. Pairs with the VESTIGIUM vault template.

## Install

```
/plugin marketplace add Extinxi/vestigium
/plugin install vestigium-memory@vestigium
```

Install either the full `vestigium` plugin or the packs you want, not both: the full plugin already holds every pack.

This pack reads and writes an Obsidian vault. Use the VESTIGIUM vault template (`VAULTS/Vestigium` in the main repository) or point Claude at your own vault folder.

## Skills

| Skill | Use |
| --- | --- |
| `/vestigium-memory:nucleus` | Use when the user asks to operate through VESTIGIUM, wants help that may involve their long-term memory, personal knowledge, projects, recurring workflows, or wants the VESTIGIUM operating approach applied. Also useful as the explicit VESTIGIUM entry point. |
| `/vestigium-memory:recall` | Use when the user asks what they previously said, what was decided, their project status, preferences, saved knowledge, or wants information retrieved from the VESTIGIUM Obsidian vault. |
| `/vestigium-memory:remember` | Use when the user asks VESTIGIUM to remember or save something, when a durable preference/project decision/reusable method should be captured, or when closing a task with memory candidates. |
| `/vestigium-memory:memory-maintenance` | Use when the user asks to improve long-term memory quality, consolidate notes, resolve conflicting facts, review old project knowledge or maintain the VESTIGIUM memory system. |
| `/vestigium-memory:review-vault` | Use when the user asks to clean up, audit, review, consolidate or improve the VESTIGIUM Obsidian vault, its memory quality, project links or note structure. |
| `/vestigium-memory:session-close` | Use when the user wants to finish a VESTIGIUM session, preserve progress, create a handoff, record decisions or identify memories and next actions. |
| `/vestigium-memory:context` | Use when a task is long, multi-step, involves many files or notes, needs past project context, or the conversation is becoming difficult to manage. Optimise what Claude reads and carries forward. |
| `/vestigium-memory:universe` | Use when the user discusses VESTIGIUM's Obsidian Universe (the galaxy view), node graph, 2D/3D navigation, visual topology, logo geometry, or changing how a vault's galaxy looks. |

## Agents

| Agent | Use |
| --- | --- |
| `vestigium-memory:vault-librarian` | Specialist for searching, checking, classifying and proposing improvements to the VESTIGIUM Obsidian vault. Delegate read-only vault audits or memory retrieval when a separate context helps. |
| `vestigium-memory:source-scout` | Locate the project files and notes needed for a focused VESTIGIUM task. |

`nucleus` is the shared core in every pack: it holds the VESTIGIUM operating method and approval rules that the other skills refer to.

Version 1.1.0, generated from the full plugin by `tools/build_packs.py`. Do not edit these files by hand.

## License

VESTIGIUM Personal Use License: free to use and change for yourself; no re-uploading, selling or claiming it as your own. See [LICENSE.md](LICENSE.md).
