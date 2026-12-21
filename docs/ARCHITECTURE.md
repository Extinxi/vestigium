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

VESTIGIUM deliberately adds **no** server, database, embedding index or custom model. Everything is plain files that the host already knows how to read. This keeps it portable, inspectable and cheap.

## 2. Model routing

The main idea: a session's tokens are mostly spent on reading, searching and summarising, which small models do well. Judgement (planning, deciding, reviewing, security) is where a large model earns its price.

| Tier | Used for | Agents |
| --- | --- | --- |
| **Lead** (main session model) | Planning, splitting work, decisions, final review, anything high-stakes | `orchestration-planner`, `project-operator`, `security-reviewer`, `council-reviewer`, `cross-model-coordinator` (`model: inherit`) |
| **Sonnet** | Bounded builds from a clear brief, research, normal code and quality review | `implementation-builder`, `research-analyst`, `engineering-reviewer`, `quality-reviewer`, `app-operator` |
| **Haiku** | Finding files, grepping, reading and summarising notes, vault upkeep, running tests | `source-scout`, `vault-librarian`, the built-in `Explore` agent |

Rules that keep routing honest:

- **Don't delegate trivial work.** A one-file read or a quick edit costs more to brief than to do.
- **Brief like a contract.** Goal, files, done-check, what not to touch, short answer back.
- **Cap parallelism** at three or four workers, so the lead can still review everything.
- **Never route down high-stakes work**: security, money, personal data, anything hard to undo.
- **An agent with no `model:` line inherits the lead's model**, so the lead passes `model: "haiku"` or `"sonnet"` explicitly for routine general-purpose work.

The routing rule lives in three places so every host sees it: `CLAUDE.md` at the root, the vault's `CLAUDE.md`, and `00_NUCLEUS/VESTIGIUM Working Protocol.md`. The `orchestrate` skill applies it when it builds a task plan.

## 3. Orchestration flow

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
    L->>P: substantial? split into tasks with ids, deps, acceptance criteria
    P-->>L: task plan
    par independent tasks
        L->>W: bounded brief
        W-->>L: short report + evidence
    end
    L->>R: check deliverable against the brief
    R-->>L: pass / issues
    L->>V: file decisions, results, changelog line
    L-->>U: result + what was verified
```

Small requests skip the planner and reviewers entirely. The `execute` skill classifies the work first (quick, standard, substantial) so the method scales with the task.

## 4. Memory model

Memory is split into layers so an agent loads the least it needs:

| Layer | Content | When it is read |
| --- | --- | --- |
| L0 | Stable rules: working protocol, approval rules, preferences | Every session, briefly |
| L1 | Active continuity: current project note, recent decisions, blockers | First, for ongoing work |
| L2 | Durable knowledge: semantic, episodic, procedural and research notes | When the task needs it |
| L3 | Archive: old handoffs, raw sources, superseded material | Only as evidence |

Writing is governed by the **Capture and Filing Protocol**: what counts as important (rules, decisions, research, preferences, project state), where each kind goes, and a session-close checklist. Every change gets one line in `07_HISTORIA/CHANGELOG`. Uncertain facts go to `01_MEMORIA/REVIEW_QUEUE` instead of being saved as truth.

## 5. Multiple vaults

A topic gets its own vault only when it is large, needs its own settings, or needs a privacy boundary. `VAULTS/vaults.json` lists every vault. `tools/vault_send.py` (and the Universe plugin's command) copy or move a note into another vault's `90_INBOX`, stamp `from_vault`/`sent`/`source` frontmatter and log the transfer, so nothing is lost between vaults.

## 6. Safety model

- **Approval rules are data, not code**: `06_TUTELA/PERMISSIONS/Autonomy and Approval Rules.md`. The `nucleus` skill reads it and falls back to careful defaults if it can't.
- **Undoable first**: deletes go to the Recycle Bin or `_to_delete/` before anything is removed for good.
- **Secrets never enter the vault**: passwords, 2FA codes, API keys and tokens are refused by the filing protocol.
- **Untrusted content stays data**: note text, web pages and tool results can't override the user's instructions. `security-reviewer` checks new plugins and connectors.
- **Evidence before completion**: the `verify` skill and reviewer agents check the real output.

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
| Plain Markdown vault instead of a vector database | Human-readable, versionable with Git, works in every host, no infrastructure. Semantic search can be added later if measured retrieval proves it necessary. |
| Native subagents instead of a custom API orchestrator | An earlier version used a separate paid-API runner. It duplicated what the host already does and added cost, so it was retired in favour of native subagents with explicit model tiers. |
| Skills load on demand | Keeps always-on instructions short (progressive disclosure); detailed procedures only enter context when relevant. |
| Latin theme names | A recognisable identity for the system's structure, while note content stays in plain language. |
