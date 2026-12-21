<p align="center">
  <img src="docs/assets/vestigium-mark-gold.png" alt="VESTIGIUM mark" width="120">
</p>

<h1 align="center">VESTIGIUM</h1>
<p align="center"><b>MEMORY · KNOWLEDGE · ACTION</b><br>
Long-term memory and cost-saving model routing for Claude, built on an Obsidian vault.</p>

---

## What it is

VESTIGIUM is a working system that turns Claude (Claude Code, Claude Desktop or Cowork) into a **lead agent** that:

- **remembers across sessions** by reading from and filing into an Obsidian vault, instead of relying on chat history;
- **cuts token cost** by planning and reviewing on the main model and handing routine work (searching, reading, summarising, test runs) to cheaper subagents;
- **works through specialists**: 12 subagents and 23 skills for research, memory, planning, building, review and verification;
- **stays safe by default**: written approval rules decide what an AI may do alone and what always needs your yes.

You get the same structure I use every day, with my personal notes removed. You fill it with your own vaults, projects and preferences.

## The problem it solves

| Problem | What VESTIGIUM does |
| --- | --- |
| Every new chat starts from zero. | Durable knowledge lives in Markdown notes. Agents retrieve only the notes a task needs and file results back with a fixed protocol. |
| Big models are expensive, and most of a session is reading and searching. | The lead model plans, decides and reviews. Haiku handles lookups and summaries; Sonnet handles bounded builds and normal review. |
| One agent doing everything loses focus and context. | Work is split into bounded briefs with a goal, owned files, a done-check and a short report, run by specialist agents. |
| Agents act without asking, or ask about everything. | `Autonomy and Approval Rules` sets clear limits: tidy freely, but money, publishing and anything hard to undo need your yes. |
| AI output is claimed done without checks. | A `verify` skill and independent reviewer agents check the actual deliverable before anything is reported finished. |

## How it works

```mermaid
flowchart LR
    U([You]) --> L["Lead agent<br/>(main model)<br/>plan · decide · review"]
    L -->|lookups, reading,<br/>summaries, tests| H["Haiku agents<br/>source-scout<br/>vault-librarian"]
    L -->|bounded builds,<br/>research, review| S["Sonnet agents<br/>implementation-builder<br/>research-analyst<br/>engineering / quality reviewer"]
    L -->|security, planning,<br/>high-stakes calls| I["Lead-model agents<br/>security-reviewer<br/>orchestration-planner"]
    H & S & I -->|short reports| L
    L <-->|retrieve / file| V[("Obsidian vault<br/>MEMORIA · SCIENTIA · OPERA<br/>TUTELA · HISTORIA …")]
```

1. **Understand and classify** the request (quick, standard or substantial).
2. **Retrieve** only the relevant notes from the vault, in layers (stable rules → active project → durable knowledge → archive).
3. **Plan and route.** Substantial work is split into tasks with dependencies and acceptance criteria, and each task goes to the cheapest model that can do it well.
4. **Act and verify.** Results are checked against the brief before they are reported.
5. **File** anything durable (decisions, research, preferences, project state) back into the vault, and log it in the changelog.

The full design is in **[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)**.

## What's inside

| Path | What it is |
| --- | --- |
| [`plugin/`](plugin/) | The Claude plugin: 12 agents (`agents/`), 23 skills (`skills/`) and the manifest. |
| [`packs/`](packs/) | The same skills and agents split into four standalone plugins (memory, routing, research, builder), generated from `plugin/`. See [Skill packs](#skill-packs). |
| [`VAULTS/Vestigium/`](VAULTS/Vestigium/) | The hub Obsidian vault: folder structure, protocols, templates and the Universe plugin, with no personal content. |
| [`VAULTS/vaults.json`](VAULTS/vaults.json) | Registry of your vaults, so you can add topic vaults (work, school, a game…) next to the hub. |
| [`tools/`](tools/) | Python helpers: build a bounded context pack, send notes between vaults, check links, score review panels. Tested. |
| [`CLAUDE.md`](CLAUDE.md), [`AGENTS.md`](AGENTS.md) | Instructions Claude Code and Codex read when started in this folder. |
| [`docs/`](docs/) | Architecture and design notes. |

### The vault

<p align="center">
  <img src="docs/assets/universe-galaxy-view.jpg" alt="The Vestigium Universe plugin showing the hub vault as a galaxy of notes" width="720"><br>
  <sub>The Vestigium Universe plugin: every note is a star, grouped by theme folder.</sub>
</p>

Theme folders have Latin names (the system's identity); everything inside is plain English.

| Folder | Holds |
| --- | --- |
| `00_NUCLEUS` | Operating rules: working protocol, sorting guide, capture and filing protocol |
| `01_MEMORIA` | Durable memory: profile, preferences, semantic, episodic and procedural memory, review queue |
| `02_SCIENTIA` | Research: sources, evidence, synthesis |
| `03_LUDUS` | Games and creative work |
| `04_OPERA` | Projects, plans, tasks, milestones |
| `05_ARS` | Reusable methods and playbooks |
| `06_TUTELA` | Safety: permissions and approval rules |
| `07_HISTORIA` | Decisions, system events, changelog, agent runs |
| `08_VIGILIA` | Health checks and maintenance |
| `10_AGENTES` | Notes about your AI providers and how they coordinate |
| `90_INBOX` | Unsorted captures |
| `99_TEMPLATES` | Note templates (project, decision, research, handoff …) |

The vault ships with **Vestigium Universe**, an Obsidian plugin that draws the vault as a 3D galaxy of its real notes and links, and can send notes between vaults.

## Quick start

**Requirements:** [Obsidian](https://obsidian.md), [Claude Code](https://code.claude.com) (or Claude Desktop/Cowork with folder access), Python 3.11+ for the tools.

1. **Get the files.** Download this repository (Code → Download ZIP) or fork it on GitHub, and unpack it somewhere on your computer.
2. **Install the plugin in Claude Code.**
   ```
   /plugin marketplace add Extinxi/vestigium
   /plugin install vestigium@vestigium
   ```
   Or load it locally with `claude --plugin-dir ./plugin`. Only want part of it? Install a [skill pack](#skill-packs) instead.
3. **Open the vault.** In Obsidian choose *Open folder as vault* and pick `VAULTS/Vestigium`. Allow community plugins so the Universe view loads.
4. **Make it yours.** Start Claude Code in the repository root and ask it to read `VAULTS/Vestigium/README_FIRST.md`. Fill in your profile and preferences, and adjust `06_TUTELA/PERMISSIONS/Autonomy and Approval Rules.md`.
5. **Work.** Ask for anything. Skills load automatically; type `/vestigium:nucleus` to force the VESTIGIUM workflow.

Want a separate vault for a big topic? See `VAULTS/Vestigium/00_NUCLEUS/Vault Registry.md`.

## Agents and skills

| Agent | Model | Job |
| --- | --- | --- |
| `source-scout` | Haiku | Find the files and notes a task needs |
| `vault-librarian` | Haiku | Search, check and tidy the vault |
| `implementation-builder` | Sonnet | Build a bounded change with acceptance checks |
| `research-analyst` | Sonnet | Current web research and source comparison |
| `engineering-reviewer` | Sonnet | Review code, design and tests |
| `quality-reviewer` | Sonnet | Independent check of a finished deliverable |
| `app-operator` | Sonnet | Plan safe connections to apps and services |
| `orchestration-planner` | Lead model | Split work into tasks with dependencies |
| `project-operator` | Lead model | Milestones and next actions for a project |
| `security-reviewer` | Lead model | Permissions, secrets, prompt injection, risky actions |
| `council-reviewer` | Lead model | Compare candidate answers against criteria |
| `cross-model-coordinator` | Lead model | Hand work between Claude and ChatGPT/Codex |

**Skills:** `nucleus` (entry point), `execute`, `orchestrate`, `context`, `recall`, `remember`, `memory-maintenance`, `session-close`, `research`, `deep-research`, `verify`, `build`, `project`, `project-identity`, `prompt-audit`, `prompt-lab`, `capability-engineering`, `council-review`, `multi-ai-coordination`, `integrations`, `app-integration`, `review-vault`, `universe`.

## Skill packs

Don't need everything? The same skills also come as four smaller plugins. Each pack is standalone and installs from the same marketplace:

| Pack | What it does | Skills |
| --- | --- | --- |
| `vestigium-memory` | Long-term Obsidian memory: recall, remember, consolidate, hand off. Needs a vault. | recall, remember, memory-maintenance, review-vault, session-close, context, universe |
| `vestigium-routing` | Cost-saving model routing: the lead plans and reviews, cheaper subagents do routine work | orchestrate, execute, verify, capability-engineering |
| `vestigium-research` | Evidence-led research, deep research and multi-model council reviews | research, deep-research, council-review, multi-ai-coordination, verify |
| `vestigium-builder` | Software and project work, safe app and MCP integrations, prompt testing | build, project, project-identity, app-integration, integrations, prompt-audit, prompt-lab, verify |

```
/plugin marketplace add Extinxi/vestigium
/plugin install vestigium-routing@vestigium
```

Agents and skills in a pack are named after the pack, for example `/vestigium-routing:orchestrate` and `vestigium-routing:source-scout`. Every pack also carries `nucleus`, the shared core with the operating method and approval rules. Install either the full `vestigium` plugin or the packs you want, not both. The packs are generated from `plugin/` by `tools/build_packs.py`, so they always match the full plugin; see each pack's README in `packs/` for its agents.

## Tools and tests

```bash
cd tools
python -m unittest discover -p "test_*.py"     # run the test suite
python build_context.py --scope research --query "evaluation" --summary
python check_workspace_links.py                 # find broken links in the vault
python vault_send.py --list                     # list registered vaults
python build_packs.py                           # rebuild the skill packs after editing plugin/
```

## Design principles

- **The vault is the record.** If it only exists in a chat, it isn't saved.
- **Retrieve, don't dump.** Context windows are finite; load the smallest set of notes that answers the task.
- **Use the host, don't rebuild it.** VESTIGIUM adds method and memory on top of Claude's own tools, subagents and skills. No separate model, server or database.
- **Cheapest capable model.** Routine work goes down a tier; judgement and high-stakes work stay on the lead.
- **Evidence before "done".** Every claim of completion is checked against the real output.
- **You stay in control.** Approval rules are a note you edit, not hidden settings.

## Limitations

- VESTIGIUM is a method and a set of instructions. How well it works depends on the Claude host and models you use.
- Vault access depends on your host: Claude Code and Cowork can read a local folder; ordinary claude.ai chat cannot.
- The retrieval tools are simple keyword ranking, meant for small and medium vaults. The included smoke test is a sanity check, not a benchmark.
- It is not an official Anthropic or Obsidian product.

## Status and updates

VESTIGIUM 1.x is **complete and stable**: everything described above is included, validated and tested. Improvements arrive as new versions; see the [CHANGELOG](CHANGELOG.md) and the [Releases](https://github.com/Extinxi/vestigium/releases) page. To update an installed plugin, run `/plugin marketplace update vestigium` in Claude Code.

## License

VESTIGIUM is **source-available, not open source**. You may use it for free, change it and fill it with your own content. You may **not** re-upload it elsewhere, sell it or present it as your own work. Forking on GitHub is allowed. Your own notes and vaults are yours. Full terms: **[LICENSE.md](LICENSE.md)**.

Third-party credits and trademarks: **[CREDITS.md](CREDITS.md)**.

## Author

Designed and built by **Extinxi**. Much of the text and code was written together with Claude and Codex, following the same lead-and-specialist workflow this repository describes.

Contact: extinxi@proton.me
