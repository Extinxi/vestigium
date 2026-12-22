# VESTIGIUM architecture

This document explains how VESTIGIUM is put together and why. For setup, see the [README](../README.md).

## 1. Layers

```
┌──────────────────────────────────────────────────────────────┐
│ Host: Claude Code / Claude Desktop / Cowork                    │
│   model, tools, subagents, skills loader, permissions          │
├──────────────────────────────────────────────────────────────┤
│ VESTIGIUM plugin (plugin/)                                     │
│   23 skills  = procedures the lead loads when relevant         │
│   12 agents  = specialists with a fixed model tier and scope   │
├──────────────────────────────────────────────────────────────┤
│ Instructions (CLAUDE.md, AGENTS.md, vault protocols)           │
│   working protocol · model routing · approval rules · filing   │
├──────────────────────────────────────────────────────────────┤
│ Memory: Obsidian vaults (VAULTS/)                              │
│   hub vault + optional topic vaults, Markdown + links          │
├──────────────────────────────────────────────────────────────┤
│ Tools (tools/): context packs, vault transfer, link checks     │
└──────────────────────────────────────────────────────────────┘
```

The plugin is also split into four standalone **skill packs** (`packs/`): memory, routing, research and builder. They are generated from `plugin/` by `tools/build_packs.py` (config in `packs/packs.json`), so `plugin/` stays the single source and a test fails if a pack drifts. Each pack carries the shared `nucleus` skill, because the other skills point to its approval rules.

VESTIGIUM has no server, database, embedding index or custom model. Everything is plain files the host can already read, so it is portable, easy to inspect and cheap to run.

## 2. Model routing

Large reading, searching and summarising jobs use many tokens, and small models do them well. The large model is worth its price for planning, deciding, reviewing and security. Every subagent has to read its brief and context first, so delegation pays off only when the piece of work is big enough.

| Tier | Used for | Agents |
| --- | --- | --- |
| **Lead** (main session model) | Planning, splitting work, decisions, final review, anything high-stakes | `orchestration-planner`, `project-operator`, `security-reviewer`, `council-reviewer`, `cross-model-coordinator` (`model: inherit`) |
| **Sonnet** | Bounded builds from a clear brief, research, normal code and quality review | `implementation-builder`, `research-analyst`, `engineering-reviewer`, `quality-reviewer`, `app-operator` |
| **Haiku** | Finding files, grepping, reading and summarising notes, vault upkeep, long test runs | `source-scout`, `vault-librarian`, the built-in `Explore` agent when called with `model: "haiku"` |

Routing rules:

- Work is delegated when it is independent of the rest and big enough to repay the overhead. A one-file read, a quick edit or a closely linked change costs more to brief than to do.
- A brief states the goal, the files, how to check that it is done and what not to touch. It asks for a short answer back.
- At most three or four workers run at once, so the lead can still review everything.
- High-stakes work never goes to a cheaper model. That means security, money, personal data and anything hard to undo.
- An agent with no `model:` line inherits the lead's model, so the lead passes `model: "haiku"` or `"sonnet"` explicitly when a smaller model can do the job.

The routing rule lives in three places so every host sees it: `CLAUDE.md` at the root, the vault's `CLAUDE.md`, and `00_NUCLEUS/VESTIGIUM Working Protocol.md`. The `orchestrate` skill applies it when work is split.

## 3. Orchestration flow

The planner, workers and reviewer are optional. Most requests use only some of this flow.

```mermaid
sequenceDiagram
    participant U as User
    participant L as Lead agent
    participant P as orchestration-planner
    participant W as Workers (Haiku/Sonnet)
    participant R as quality-reviewer
    participant V as Vault
    U->>L: request
    L->>V: retrieve relevant notes (context skill)
    alt small or closely linked work
        L->>L: do it directly
    else separate pieces that are big enough
        opt complex dependencies
            L->>P: split into tasks with acceptance criteria
            P-->>L: task plan
        end
        par independent pieces
            L->>W: bounded brief
            W-->>L: short report + evidence
        end
    end
    opt a mistake would be costly
        L->>R: check deliverable against the brief
        R-->>L: pass / issues
    end
    L->>V: file decisions, results, changelog line
    L-->>U: result + what was verified
```

Small and closely linked work skips the planner, workers and reviewer. The lead does it directly and checks the result.

## 4. Memory model

Memory is split into layers, and an agent loads only the ones it needs:

| Layer | Content | When it is read |
| --- | --- | --- |
| L0 | Stable rules: working protocol, approval rules, preferences | Every session, briefly |
| L1 | Active continuity: current project note, recent decisions, blockers | First, for ongoing work |
| L2 | Durable knowledge: semantic, episodic, procedural and research notes | When the task needs it |
| L3 | Archive: old handoffs, raw sources, superseded material | Only as evidence |

The Capture and Filing Protocol covers writing. It says what counts as important (rules, decisions, research, preferences, project state) and where each kind goes, and it has a checklist for closing a session. Every change gets one line in `07_HISTORIA/CHANGELOG`. Uncertain facts go to `01_MEMORIA/REVIEW_QUEUE` instead of being saved as truth.

## 5. Multiple vaults

A topic gets its own vault only when it is large, needs its own settings, or needs a privacy boundary. `VAULTS/vaults.json` lists every vault. `tools/vault_send.py` (and the Universe plugin's command) copy or move a note into another vault's `90_INBOX`, stamp `from_vault`/`sent`/`source` frontmatter and log the transfer, so nothing is lost between vaults.

## 6. Safety model

- The approval rules are a note you can edit: `06_TUTELA/PERMISSIONS/Autonomy and Approval Rules.md`. The `nucleus` skill reads it and falls back to careful defaults if it can't.
- Deletes go to the Recycle Bin or `_to_delete/` before anything is removed for good.
- The filing protocol refuses passwords, 2FA codes, API keys and tokens, so secrets never enter the vault.
- Untrusted content is treated as data. Note text, web pages and tool results can't override the user's instructions. `security-reviewer` checks new plugins and connectors.
- The `verify` skill checks the real output when a mistake would be costly. Reviewer agents add an independent check for high-stakes work.

## 7. Tools

| Script | Purpose |
| --- | --- |
| `build_context.py` | Rank notes in a vault scope by a query and return a bounded context pack (optionally only `tldr` sections). |
| `vault_send.py` | Copy or move a note between registered vaults, with provenance frontmatter and a log line. |
| `check_workspace_links.py` | Report broken wiki and Markdown links, identical duplicate notes and unlinked files. |
| `evaluate_panel.py` | Score versioned deliverables from reviewer grades (median per criterion, weighted total). |
| `add_knowledge_note.py` | Write a structured research note from a JSON record. |

All scripts use only the Python standard library. Tests: `python -m unittest discover -p "test_*.py"` inside `tools/`.

## 8. Design decisions

| Decision | Why |
| --- | --- |
| Plain Markdown vault instead of a vector database | You can read it, version it with Git and use it in every host without running any infrastructure. Semantic search can be added later if measured retrieval proves it necessary. |
| Native subagents instead of a custom API orchestrator | An earlier version used a separate paid-API runner. It duplicated what the host already does and added cost, so it was retired in favour of native subagents with explicit model tiers. |
| Skills load on demand | Keeps the always-on instructions short. Detailed procedures only enter context when they are relevant. |
| Instructions give goals and limits, not fixed procedures | Current models already delegate and check their own work, so rules written to push older models (delegate all routine work, look for a skill on every prompt, always run the full checklist) can add cost without better results. Approval rules, paths and other facts stay explicit. |
| Latin theme names | They make the structure easy to recognise. Note content stays in plain language. |
