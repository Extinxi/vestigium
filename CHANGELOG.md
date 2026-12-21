# Changelog

## 1.1.0 (2026-12-21)

- Skill packs: the plugin's skills and agents now also install as four standalone plugins from the same marketplace: `vestigium-memory`, `vestigium-routing`, `vestigium-research` and `vestigium-builder`.
- `tools/build_packs.py` generates the packs from `plugin/` and checks they stay in sync; tests added.

## 1.0.0 (2026-12-20)

First public release.

- Claude plugin with 12 specialist agents (Haiku, Sonnet and lead-model tiers) and 23 skills.
- Model routing protocol: the lead plans and reviews, cheaper subagents do routine work.
- Hub Obsidian vault template with working, filing and approval protocols, note templates and the Vestigium Universe plugin.
- Multi-vault registry and note transfer between vaults.
- Python tools for context packs, link checks, review scoring and note transfer, with tests.
