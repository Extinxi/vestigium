# VESTIGIUM vault instructions

This vault is the canonical VESTIGIUM knowledge and continuity layer.

For VESTIGIUM work, read 00_NUCLEUS/VESTIGIUM Working Protocol.md, then retrieve the relevant hub, active project and decisions. Use VESTIGIUM Home.md and VESTIGIUM Overview.canvas for navigation. Follow the protocol to link work, record verified results and maintain handoffs.

Use the actual project workspace for implementation and link its artifacts from the vault. Keep unrelated work outside this protocol. Respect user instructions and host permissions. If the vault is unavailable, report the limitation and provide a concise handoff for reconciliation.

## More vaults

You can keep everything in this one vault, or split big topics into their own vaults side by side in `VAULTS/` (list: `VAULTS/vaults.json`, readable note: `00_NUCLEUS/Vault Registry.md`). Read the target vault's own `CLAUDE.md` before writing there. `[[wikilinks]]` only work inside one vault; between vaults use `obsidian://open?vault=<Name>&file=<path>`.

To send a note to another vault, run `python tools/vault_send.py "<note path>" --to <Vault> [--move] [--why "..."]` from the repository root. It drops the note in the target's `90_INBOX`, adds `from_vault`/`sent`/`source` frontmatter and logs it in `90_INBOX/Vault Exchange.md`. In Obsidian, use the command "Send note to another vault".

## Naming and language
Theme folder names are Latin (`00_NUCLEUS`, `01_MEMORIA` …); note text and file names are in your own language. Keep one language per vault where you can.
