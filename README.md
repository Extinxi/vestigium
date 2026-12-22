<p align="center">
  <img src="docs/assets/vestigium-mark-gold.png" alt="VESTIGIUM mark" width="120">
</p>

<h1 align="center">VESTIGIUM</h1>
<p align="center"><b>MEMORY · KNOWLEDGE · ACTION</b><br>
Long-term memory and cost-saving model routing for Claude, built on an Obsidian vault.</p>

---

## What it is

VESTIGIUM gives Claude (Claude Code, Claude Desktop or Cowork) a long-term memory and a way to spend fewer tokens. The memory is an Obsidian vault of plain Markdown notes. Claude reads the notes a task needs and saves what's worth keeping, so a new chat doesn't start from zero.

To save tokens, your main model does the planning, deciding and reviewing. Large pieces of searching, reading, research or building can go to cheaper subagents, and small jobs are done directly. There are 12 of these specialists and 23 skills, covering research, memory, planning, building, review and verification.

A set of written approval rules says what an AI may do alone and what always needs your yes.

This is the structure I use every day, with my personal notes taken out. You fill it with your own vaults, projects and preferences.

## The problems it solves

| Problem | What VESTIGIUM does |
| --- | --- |
| Every new chat starts from zero. | What you want to keep is stored in Markdown notes. Agents read only the notes a task needs, and a fixed protocol says how results are filed. |
| Big models are expensive, and most of a session is reading and searching. | The lead model plans, decides and reviews. When a piece of work is separate and big enough, Haiku takes searching and summaries, and Sonnet takes well-defined builds and normal review. |
| One agent doing everything loses focus and context. | Large work can be split into short briefs for specialist agents. Each brief has a goal, a list of files the agent owns, a check for when it's done, and a short report back. |
| Agents act without asking, or ask about everything. | `Autonomy and Approval Rules` lets them tidy freely. Money, publishing and anything hard to undo need your yes. |
| AI says it's done without checking. | A `verify` skill checks the actual result when a mistake would be costly, and separate reviewer agents are there for high-stakes work. |

## How it works

```mermaid
flowchart LR
    U([You]) <-->|request / result| L["Lead agent<br/>(main model)<br/>plan · decide · review<br/>does small jobs itself"]
    L -.->|large searches,<br/>reading, summaries| H["Haiku agents<br/>source-scout<br/>vault-librarian"]
    L -.->|separate builds,<br/>research, review| S["Sonnet agents<br/>implementation-builder<br/>research-analyst<br/>engineering / quality reviewer"]
    L -.->|security, planning,<br/>high-stakes calls| I["Lead-model agents<br/>security-reviewer<br/>orchestration-planner"]
    H & S & I -.->|short reports| L
    L <-->|retrieve / file| V[("Obsidian vault<br/>MEMORIA · SCIENTIA · OPERA<br/>TUTELA · HISTORIA …")]
```

Dotted lines are used only when a piece of work is separate and big enough to hand out.

1. Use as much process as the request needs. A quick question gets a direct answer.
2. Read the notes the task needs from the vault, in this order: stable rules, active project, durable knowledge, archive.
3. Do small or closely linked work directly. Hand a piece to a subagent when it is independent and big enough to be worth it, on the cheapest model that can do it well.
4. Check the result against the request, and say what was checked.
5. Save anything worth keeping (decisions, research, preferences, project state) to the vault and log it in the changelog.

The full design is in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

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
  <img src="docs/assets/universe-galaxy-view.jpg" alt="The Vestigium Universe plugin showing the hub vault template in its default logo view" width="720"><br>
  <sub>The Vestigium Universe plugin: every note is a star. This is the hub vault template in the default logo view.</sub>
</p>

The theme folders have Latin names. Everything inside them is plain English.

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
| `11_SIGNUM` | Logo files |
| `99_TEMPLATES` | Note templates (project, decision, research, handoff …) |

The vault comes with Vestigium Universe, an Obsidian plugin that draws your notes and links as a 3D galaxy. It can also send notes between vaults.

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
5. **Work.** Ask for anything. A skill loads when it helps with the task; type `/vestigium:nucleus` to force the VESTIGIUM workflow.

Want a separate vault for a big topic? See `VAULTS/Vestigium/00_NUCLEUS/Vault Registry.md`.

## Agents and skills

| Agent | Model | Job |
| --- | --- | --- |
| `source-scout` | Haiku | Find the files and notes a task needs |
| `vault-librarian` | Haiku | Search, check and tidy the vault |
| `implementation-builder` | Sonnet | Build a bounded change with acceptance checks |
| `research-analyst` | Sonnet | Current web research and source comparison |
| `engineering-reviewer` | Sonnet | Review code, design and tests |
| `quality-reviewer` | Sonnet | Independent check of a deliverable where a mistake would be costly |
| `app-operator` | Sonnet | Plan safe connections to apps and services |
| `orchestration-planner` | Lead model | Split work into tasks with dependencies |
| `project-operator` | Lead model | Milestones and next actions for a project |
| `security-reviewer` | Lead model | Permissions, secrets, prompt injection, risky actions |
| `council-reviewer` | Lead model | Compare candidate answers against criteria |
| `cross-model-coordinator` | Lead model | Hand work between Claude and ChatGPT/Codex |

**Skills:** `nucleus` (entry point), `execute`, `orchestrate`, `context`, `recall`, `remember`, `memory-maintenance`, `session-close`, `research`, `deep-research`, `verify`, `build`, `project`, `project-identity`, `prompt-audit`, `prompt-lab`, `capability-engineering`, `council-review`, `multi-ai-coordination`, `integrations`, `app-integration`, `review-vault`, `universe`.

## Skill packs

The same skills also come as four smaller plugins, if you only need part of it. Each pack works by itself and installs from the same marketplace:

| Pack | What it does | Skills |
| --- | --- | --- |
| `vestigium-memory` | Long-term Obsidian memory: recall, remember, consolidate, hand off. Needs a vault. | recall, remember, memory-maintenance, review-vault, session-close, context, universe |
| `vestigium-routing` | Cost-saving model routing: the lead plans and reviews, cheaper subagents take separate pieces that are big enough to hand out | orchestrate, execute, verify, capability-engineering |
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

- If something only exists in a chat, it isn't saved. The vault is the record.
- Context windows are finite, so agents load the smallest set of notes that answers the task.
- VESTIGIUM adds a method and a memory to the tools, subagents and skills Claude already has. It has no model, server or database of its own.
- Separate, larger pieces of work can go to a cheaper model. Small jobs, judgement and high-stakes work stay with the lead.
- Instructions give the goal, the facts and the real limits. The model chooses the method.
- Work is checked against the real output before anyone calls it done.
- The approval rules are a note you can open and edit, so you decide what the agents may do.

## Limitations

- VESTIGIUM is a method and a set of instructions. How well it works depends on the Claude host and models you use.
- Vault access depends on your host: Claude Code and Cowork can read a local folder; ordinary claude.ai chat cannot.
- The retrieval tools are simple keyword ranking, meant for small and medium vaults. The included smoke test is a sanity check, not a benchmark.
- It is not an official Anthropic or Obsidian product.

## Status and updates

VESTIGIUM 1.x is complete and stable. Everything described above is included, validated and tested. Improvements come as new versions, listed in the [CHANGELOG](CHANGELOG.md) and the [Releases](https://github.com/Extinxi/vestigium/releases) page. To update an installed plugin, run `claude plugin marketplace update vestigium` and then `claude plugin update vestigium@vestigium` in a terminal, and restart Claude Code.

## License

VESTIGIUM is source-available, not open source. You may use it for free, change it and fill it with your own content. You may **not** re-upload it elsewhere, sell it or present it as your own work. Forking on GitHub is allowed. Your own notes and vaults are yours. The full terms are in [LICENSE.md](LICENSE.md).

Third-party credits and trademarks are in [CREDITS.md](CREDITS.md).

## Author

Designed and built by **Extinxi**.

Contact: extinxi@proton.me
