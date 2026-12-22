---
type: policy
status: active
created: 2026-12-18
updated: 2026-12-22
source: VESTIGIUM default
tags: [vestigium, protocol, nucleus]
---

# VESTIGIUM Working Protocol

This is the default working basis for everything built as part of the VESTIGIUM world. The Vestigium Vault is the canonical knowledge and continuity layer. [[VESTIGIUM Home]] and [[VESTIGIUM Overview.canvas|the project map]] provide navigation to the real notes and project records.

## Scope

Apply this protocol to VESTIGIUM projects, tools, designs, research, creative work, implementations and related handoffs, including work performed outside Obsidian. Use the visible name VESTIGIUM and the technical slug vestigium where required. Unrelated work stays outside this protocol unless the user brings it into VESTIGIUM.

## Working sequence

1. Identify the relevant VESTIGIUM area and read its hub and active project note. Check current decisions and retrieve only relevant context using [[MEMORY_LAYERS]].
2. Locate existing work before creating new records. Follow the map and linked notes to choose the appropriate home.
3. Build in the appropriate host or project workspace. Keep actual code, assets and deliverables in their working locations and link them from the vault.
4. Verify the result using the available host and record what was actually checked. Capture material decisions, sources, open questions and next actions in the relevant notes.
5. Update the active project note and map links when structure changes. Leave a concise handoff when work remains.
6. File anything important (rules, systems, decisions, research, preferences, tasks) following [[Capture and Filing Protocol]].

## Clarifying questions

When an AI judges that it would make the task or direction clearer, it may interview you: ask a few short questions or offer options to choose from. When the task is already clear, it skips this and gets on with it.

## Skills are picked automatically

You don't have to type slash commands. The AI loads a skill when it adds something the task needs, and many tasks need none. If a VESTIGIUM skill and another one fit equally well, it uses the VESTIGIUM one. Examples: a question that needs several sources → `research` or `deep-research`; saving something → `remember`; a result where a mistake would be costly → `verify`. A slash command is an optional way to force one specific skill.

## Model routing (lead plans, cheaper models help)

On by default in every Claude Code session started from the repository root. It runs on Claude Code's own subagents and needs no API keys.

- **When to delegate:** when a piece of work is independent of the rest and big enough to repay the subagent's own start-up reading, such as many files to read, several research questions or a build with a clear brief. Small or closely linked work stays in the lead, because splitting it usually costs more. Max 3 to 4 workers at once.
- **Lead (the main session, Opus or Fable):** plans, decides, reviews, and does the work that isn't worth handing out.
- **Haiku:** finding files, grepping, reading and summarising notes, vault upkeep, long test runs that only need a pass/fail report. Use the built-in `Explore` agent with `model: "haiku"` (without it, `Explore` runs on the lead's model) or `vestigium:source-scout` / `vestigium:vault-librarian`.
- **Sonnet:** bounded builds from a clear brief, research, normal code and quality review. Use `vestigium:implementation-builder`, `research-analyst`, `engineering-reviewer`, `quality-reviewer`, `app-operator`.
- **Lead model (inherit):** planning, cross-model coordination, council and security review: `orchestration-planner`, `project-operator`, `cross-model-coordinator`, `council-reviewer`, `security-reviewer`.
- Agent names above use the full plugin's prefix (`vestigium:`). With a skill pack installed instead, the prefix is the pack's name, for example `vestigium-routing:source-scout`.
- An agent with no `model:` line (for example `general-purpose`) inherits the lead's model, so pass `model: "haiku"` or `"sonnet"` on the Agent call when the job is routine.
- Each brief gives the goal, the files, the done-check and what not to touch, and asks for a short answer back.
- Never save on high-stakes work: security, money, personal data, anything hard to undo. That stays on the lead model.

Why it works: large reading and searching jobs use many tokens, and small models handle them well. Every subagent also has to read its brief and context first, so handing out small jobs costs more than it saves. See [[AI Coordination]].

## Permissions

What AIs may do without asking is set in [[Autonomy and Approval Rules]].

## Where information belongs

| Area | Use |
| --- | --- |
| [[NUCLEUS]] | Coordination and operating guidance |
| [[MEMORIA]] | Durable context and project continuity |
| [[SCIENTIA]] | Research, sources and evidence |
| [[LUDUS]] | Games and interactive development |
| [[OPERA]] | Projects, plans and deliverables |
| [[ARS]] | Reusable methods and playbooks |
| [[TUTELA]] | User control and permissions |
| [[HISTORIA]] | Decisions and change history |
| [[VIGILIA]] | Maintenance and health checks |
| [[INBOX]] | Temporary capture awaiting classification |

## Map and note conventions

- Every map node should point to a real note or artifact. Add links where they help navigation and avoid a separate disconnected map.
- Use focused Markdown notes, existing properties and wikilinks. Follow the relevant templates and preserve established names and paths.
- Keep current state concise. Record provenance and dates for factual claims and distinguish proposals from accepted decisions.
- Keep sensitive credentials out of the vault. Respect the user's instructions and the permissions of the active host.

## Host access

Read and update the vault when it is accessible and the task authorizes the work. If it is unavailable, state that limitation and provide a handoff for later reconciliation. A saved note alone does not connect or synchronize every AI host.

## Related

[[VESTIGIUM Home]] · [[AI Coordination]] · [[UNIVERSE_NAVIGATION]] · [[Capture and Filing Protocol]] · [[TASKS]]