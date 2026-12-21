# VESTIGIUM Claude plugin

The plugin half of [VESTIGIUM](../README.md): 12 specialist agents and 23 skills that make Claude work as a lead agent with long-term Obsidian memory and cost-saving model routing.

## Install

```
/plugin marketplace add Extinxi/vestigium
/plugin install vestigium@vestigium
```

Or, from a downloaded copy: `claude --plugin-dir ./plugin`.

Only need part of it? The same skills come as smaller standalone packs (`vestigium-memory`, `vestigium-routing`, `vestigium-research`, `vestigium-builder`). See [Skill packs](../README.md#skill-packs).

The plugin works best with the VESTIGIUM vault (`VAULTS/Vestigium`) open as a folder the host can read. Installing skills does not by itself give Claude access to a vault: grant folder access in your host, start read-only if you prefer, and expose only the vault you mean.

## Skills

Skills load automatically when relevant. A slash command forces one.

| Skill | Use |
| --- | --- |
| `/vestigium:nucleus` | Entry point: the VESTIGIUM operating method and approval rules |
| `/vestigium:execute` | Classify, plan, act and verify, proportionate to the task |
| `/vestigium:orchestrate` | Split substantial work into tasks and route each to the cheapest capable model |
| `/vestigium:context` | Build a small, relevant context packet; manage long sessions |
| `/vestigium:recall` | Retrieve relevant vault knowledge |
| `/vestigium:remember` | Capture durable memory safely |
| `/vestigium:memory-maintenance` | Consolidate, reconcile and review memory |
| `/vestigium:session-close` | Preserve progress and write a handoff |
| `/vestigium:research` | Current, evidence-led research |
| `/vestigium:deep-research` | Multi-source research with a plan and evidence tracking |
| `/vestigium:verify` | Check the actual deliverable before calling it done |
| `/vestigium:build` | Software and technical work |
| `/vestigium:project` | Plan and run a project |
| `/vestigium:project-identity` | Keep account and project names consistent everywhere |
| `/vestigium:prompt-audit` | Inspect the visible instructions, skills, notes and tools shaping a task |
| `/vestigium:prompt-lab` | Improve a prompt or skill with repeatable tests |
| `/vestigium:capability-engineering` | Improve workflows: context, tools, delegation, evaluation |
| `/vestigium:council-review` | Compare independent answers against shared criteria |
| `/vestigium:multi-ai-coordination` | Hand work between Claude and ChatGPT/Codex |
| `/vestigium:integrations` | Review and connect tools, plugins and MCP servers |
| `/vestigium:app-integration` | Plan and secure a connection to a specific app |
| `/vestigium:review-vault` | Audit vault quality and structure |
| `/vestigium:universe` | Work on the Vestigium Universe galaxy view |

## Agents

| Agent | Model tier | Job |
| --- | --- | --- |
| `source-scout` | Haiku | Find the files and notes a task needs |
| `vault-librarian` | Haiku | Search, check and tidy the vault |
| `implementation-builder` | Sonnet | Build a bounded change with acceptance checks |
| `research-analyst` | Sonnet | Web research and source comparison |
| `engineering-reviewer` | Sonnet | Review code, design and tests |
| `quality-reviewer` | Sonnet | Independent check of a finished deliverable |
| `app-operator` | Sonnet | Plan safe app and service integrations |
| `orchestration-planner` | Lead | Task decomposition with dependencies |
| `project-operator` | Lead | Milestones and next actions |
| `security-reviewer` | Lead | Permissions, secrets, prompt injection, risky actions |
| `council-reviewer` | Lead | Evaluate candidate outputs against criteria |
| `cross-model-coordinator` | Lead | Reconcile Claude and ChatGPT/Codex proposals |

Use agents for substantial independent work only. A one-file read or a quick edit stays with the lead.

## Optional companions

Install these separately if you want them; VESTIGIUM works without them and does not bundle them.

- [obsidian-skills](https://github.com/obsidianmd/obsidian-skills): Obsidian Markdown, Bases, Canvas and CLI skills.
- [Superpowers](https://github.com/obra/superpowers): a software-engineering workflow for Claude Code (planning, TDD, debugging, code review).

Add one component at a time, and only after you've found a real gap.

## Design boundaries

- No separate VESTIGIUM model, server, database or agent engine. It adds method and memory on top of the host's own tools.
- No claims of unlimited context. Durable knowledge lives in the vault; only the relevant subset is loaded per task.
- Progressive disclosure: short always-on rules, focused skills, then targeted notes.
- Approval rules come from the vault (`06_TUTELA/PERMISSIONS/Autonomy and Approval Rules.md`), with careful defaults when it can't be read.
- No claim that a connector, plugin or file is available until it actually is.

This is an independent, user-authored plugin, not an Anthropic-published one. License: [LICENSE.md](../LICENSE.md).
