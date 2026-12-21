---
name: universe
description: Use when the user discusses VESTIGIUM's Obsidian Universe (the galaxy view), node graph, 2D/3D navigation, visual topology, logo geometry, or changing how a vault's galaxy looks.
---

# VESTIGIUM Universe: the galaxy view

The galaxy view is a working Obsidian plugin, `vestigium-universe`, shipped in the hub vault and copied into any topic vault you add. Each vault draws one galaxy from its real notes and links, in its own colour. Regions along the bottom are the vault's top-level folders.

- Code: `.obsidian/plugins/vestigium-universe/main.js` and `styles.css`, identical in every vault. Change the hub copy, then copy `main.js`, `styles.css` and `manifest.json` to the other vaults.
- Per-vault settings: `vault.json` next to it (name, colour, icon, region rules `sections`, hub-only `spaces`, events file).
- Shared registry `VAULTS/vaults.json` feeds the **Vaults** button and the *Send note to another vault* commands.
- Activity animation reads the vault's events file (hub: `07_HISTORIA/AGENT_RUNS/universe-events.jsonl`); `tools/vault_send.py` appends to it.
- In Obsidian, use `obsidian plugin:reload id=vestigium-universe` and `obsidian dev:screenshot`.

Preserve the monochrome V identity. Visualise real vault notes, links, folders and metadata; never a parallel hand-made graph.
