---
name: review-vault
description: Use when the user asks to clean up, audit, review, consolidate or improve the VESTIGIUM Obsidian vault, its memory quality, project links or note structure.
---

# Vault health review

Review one vault at a time (the hub first, then each topic vault) in bounded sections. Between vaults, check `obsidian://open?vault=…` links point at a real vault and file. Look for duplicate notes, stale project statuses, conflicting decisions, broken `[[wikilinks]]`, missing source URLs/dates, orphaned high-value notes, empty templates and unresolved review-queue items.

Return findings grouped by severity and propose exact changes. Deletes, renames and moves follow the VESTIGIUM approval rules: undoable first, logged in CHANGELOG. Preserve existing meaning and links. Keep the vault human-readable and avoid adding a database, vector index, plugin dependency or custom search engine.
