# Changelog

## 2.0.0 (2026-12-27)

New from the ground up, with what was learned from building [Corvigilium](https://github.com/Extinxi/corvigilium-open): fewer parts, and rules in code where a model could forget them.

New:

- It makes its own vault. No folder to download first, and it can use notes you have already without changing them.
- A program, `vestigium.py`, that searches the notes, saves facts with date and source, shows the day and finds what is out of order. It uses only Python's own library and is tested on Windows, macOS and Linux.
- A guard that looks at commands and files before Claude Code uses them. It stops secrets and private notes, and asks before deleting for good or making something public.
- A short overview of your projects and tasks when a session starts.
- Private notes, left out of every search, and you are told that they were.
- It can be installed in Codex too. That is not tried yet.

Changed:

- Eight skills in place of 23, and four helpers in place of twelve. The old ones overlapped, and long lists of rules cost tokens in every session.
- One table decides when helpers are used, from what a study measured: for parts that don't need each other, never for easy work or step-by-step work.
- `check` goes through each claim in the answer: "done", "saved" and "tested" need something that was seen.
- The galaxy view for Obsidian is optional and is added when you ask for it.

Gone: the four skill packs, the large vault template with Latin folder names, and the tools for context packs and review scores. They are in version 1.2.0. An old vault still works with version 2.

## 1.2.0 (2026-12-22)

Instructions updated for current Claude models. They already delegate and check their own work, so rules written to push older models can add cost without better results.

- Model routing: a subagent gets a piece of work when it is independent and big enough to be worth it, instead of all routine work. Which model does what is unchanged.
- Skills: loaded when they add something the task needs, instead of a check for skills on every prompt.
- `orchestrate`, `execute` and `verify`: goals, limits and useful checks replace the long fixed step lists. Their descriptions are narrower, so they load less often on small tasks.
- `nucleus`, `capability-engineering` and `build`: removed fixed work loops and the required plan before every multi-file change.
- `prompt-lab`: added guidance on writing instructions for current models and reviewing them when a new model comes out.
- README, architecture, pack descriptions and the vault's guide notes match the new rules. Both diagrams now show that small work is done directly and that planners, workers and reviewers are optional.
- README: new Universe screenshot, made from the vault template as it ships.
- `quality-reviewer`: meant for deliverables where a mistake would be costly, not every substantial one.
- Unchanged: approval rules, including asking before installs, and the model each agent runs on.

## 1.1.2 (2026-12-22)

- Model routing: the built-in `Explore` agent runs on the lead's model by default, so the routing rules now call it with `model: "haiku"`.
- Note transfer: notes with Windows line endings no longer get a second frontmatter block, in both `tools/vault_send.py` and the Universe plugin.
- Approval rules: the `execute` skill, the integration skills and `app-operator` now ask before installing software, as the approval note says.
- Integration skills no longer mention an app catalogue and an app doctor that don't exist.
- `check_workspace_links.py` lists each missing link and exits with 1 when it finds one.
- Fixed the agent run template's date field and the Universe view and command names in the vault guide.
- Docs: README, architecture, plugin README, pack READMEs and the vault's start pages are rewritten in plainer language, with corrected update instructions.
- Logo files: removed the embedded Content Credentials metadata. The images look the same.

## 1.1.1 (2026-12-21)

- Skill packs: agents inside a pack now name skills with the pack's own prefix (for example `vestigium-builder:build`), and mark skills the pack does not carry, instead of pointing at the full plugin's `vestigium:` names. `tools/build_packs.py` does this when it builds the packs; two tests added.
- Docs: README, `CLAUDE.md` files and the Working Protocol explain how agent and skill names change when you install a pack instead of the full plugin.
- README: status and update section; Universe screenshot.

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
