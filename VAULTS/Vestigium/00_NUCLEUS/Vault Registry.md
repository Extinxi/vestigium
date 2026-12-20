---
type: index
status: active
created: 2026-12-20
updated: 2026-12-20
tags: [vestigium, nucleus, vaults]
---

# Vault Registry

[[VESTIGIUM Home]] · [[VESTIGIUM Sorting Guide]] · [[Vault Exchange]]

This note is the readable list of your vaults. The machine-readable one is `VAULTS/vaults.json`, used by the galaxy view and `tools/vault_send.py`. Normal `[[links]]` work only inside one vault; between vaults use `obsidian://open?vault=<Name>&file=<path>` links.

| Vault | Folder | Holds | Open |
| --- | --- | --- | --- |
| Vestigium (hub) · here | `VAULTS/Vestigium` | Memory, research, plans, projects, AI agents, rules | [[VESTIGIUM Home]] |

## When does a topic get its own vault?
Make a new vault only when a topic has (a) well over ~150 notes or large assets that clutter search and graph, (b) its own plugins or settings, or (c) a privacy boundary (for example school or work). Otherwise make a top-level folder in the hub.

## Adding a vault
1. Create the folder in `VAULTS/` (for example `VAULTS/Work`) and open it in Obsidian as a vault.
2. Add a block for it in `VAULTS/vaults.json` (name, folder, home note, inbox, colour, what it holds).
3. Copy `.obsidian/plugins/vestigium-universe` from the hub and edit its `vault.json` (name, title, colour).
4. Give it a `CLAUDE.md`, an `AGENTS.md` and a `90_INBOX` folder.
5. Add a row to the table above.

## Sending a note to another vault
- **In Obsidian:** run *Send note to another vault* (copy) or *Move note to another vault*, or press **Vaults** in the galaxy view.
- **For AI agents:** `python tools/vault_send.py "<note path>" --to <Vault> [--move] [--why "..."]` from the repository root.

The note lands in the target vault's `90_INBOX` with `from_vault`, `sent` and `source` frontmatter, and one line is logged in [[Vault Exchange]].
