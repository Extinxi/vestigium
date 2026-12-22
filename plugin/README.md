# VESTIGIUM Claude plugin

The plugin half of [VESTIGIUM](../README.md): 12 specialist agents and 23 skills. Claude works as the lead agent, keeps its long-term memory in Obsidian and hands separate, larger pieces of work to cheaper models.

## Install

```
/plugin marketplace add Extinxi/vestigium
/plugin install vestigium@vestigium
```

Or, from a downloaded copy: `claude --plugin-dir ./plugin`.

If you only need part of it, the same skills come as smaller standalone packs (`vestigium-memory`, `vestigium-routing`, `vestigium-research`, `vestigium-builder`). See [Skill packs](../README.md#skill-packs).

The plugin works best with the VESTIGIUM vault (`VAULTS/Vestigium`) open as a folder the host can read. Installing skills does not give Claude access to a vault. You grant folder access in your host. Share only the vault you mean, and start read-only if you prefer.

## Skills

A skill loads when it adds something the task needs. A slash command forces one.

| Skill | Use |
| --- | --- |
| `/vestigium:nucleus` | Entry point: the VESTIGIUM operating method and approval rules |
| `/vestigium:execute` | Carry a task through to a finished result, with as much process as it needs |
| `/vestigium:orchestrate` | Decide what is worth handing to a subagent, and on which model |
| `/vestigium:context` | Build a small, relevant context packet; manage long sessions |
| `/vestigium:recall` | Retrieve relevant vault knowledge |
| `/vestigium:remember` | Capture durable memory safely |
| `/vestigium:memory-maintenance` | Consolidate, reconcile and review memory |
| `/vestigium:session-close` | Preserve progress and write a handoff |
| `/vestigium:research` | Current, evidence-led research |
| `/vestigium:deep-research` | Multi-source research with a plan and evidence tracking |
| `/vestigium:verify` | Check the actual deliverable when a mistake would be costly |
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
| `quality-reviewer` | Sonnet | Independent check of a deliverable where a mistake would be costly |
| `app-operator` | Sonnet | Plan safe app and service integrations |
| `orchestration-planner` | Lead | Task decomposition with dependencies |
| `project-operator` | Lead | Milestones and next actions |
| `security-reviewer` | Lead | Permissions, secrets, prompt injection, risky actions |
| `council-reviewer` | Lead | Evaluate candidate outputs against criteria |
| `cross-model-coordinator` | Lead | Reconcile Claude and ChatGPT/Codex proposals |

Use agents for independent work that is big enough to be worth a brief. A one-file read or a quick edit stays with the lead.

## Optional companions

Install these separately if you want them; VESTIGIUM works without them and does not bundle them.

- [obsidian-skills](https://github.com/obsidianmd/obsidian-skills): Obsidian Markdown, Bases, Canvas and CLI skills.
- [Superpowers](https://github.com/obra/superpowers): a software-engineering workflow for Claude Code (planning, TDD, debugging, code review).

Add one component at a time, and only after you've found a real gap.

## Design boundaries

- VESTIGIUM has no model, server, database or agent engine of its own. It adds a method and a memory to the host's own tools.
- Context is still limited. Durable knowledge stays in the vault, and only the relevant part is loaded for a task.
- Short rules are always loaded. Skills and notes are loaded when a task needs them.
- The approval rules come from the vault (`06_TUTELA/PERMISSIONS/Autonomy and Approval Rules.md`). If that note can't be read, careful defaults apply.
- A connector, plugin or file is only reported as available once it actually is.

This is an independent, user-authored plugin, not an Anthropic-published one. License: [LICENSE.md](../LICENSE.md).
