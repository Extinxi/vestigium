---
type: policy
status: active
created: 2026-12-18
updated: 2026-12-20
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

You don't have to type slash commands. For every prompt, the AI reads it, decides which skills would help (the VESTIGIUM plugin's skills first, then any other installed skills) and loads them itself, as many as the task needs. Examples: a research question → `research` or `deep-research`; saving something → `remember`; a multi-step job → `execute` or `orchestrate`; finishing substantial work → `verify`. A slash command is only an optional way to force one specific skill.

## Model routing (lead plans, cheaper models do)

On by default in every Claude Code session started from the repository root. It runs on Claude Code's own subagents and needs no API keys.

- **Lead (the main session, Opus or Fable):** plans, splits work into tasks, decides, reviews and verifies. It hands routine work down instead of doing it itself.
- **Haiku:** finding files, grepping, reading and summarising notes, vault upkeep, running tests and reporting pass/fail. Use the built-in `Explore` agent with `model: "haiku"` (without it, `Explore` runs on the lead's model) or `vestigium:source-scout` / `vestigium:vault-librarian`.
- **Sonnet:** bounded builds from a clear brief, research, normal code and quality review. Use `vestigium:implementation-builder`, `research-analyst`, `engineering-reviewer`, `quality-reviewer`, `app-operator`.
- **Lead model (inherit):** planning, cross-model coordination, council and security review: `orchestration-planner`, `project-operator`, `cross-model-coordinator`, `council-reviewer`, `security-reviewer`.
- Agent names above use the full plugin's prefix (`vestigium:`). With a skill pack installed instead, the prefix is the pack's name, for example `vestigium-routing:source-scout`.
- An agent with no `model:` line (for example `general-purpose`) inherits the lead's model, so pass `model: "haiku"` or `"sonnet"` on the Agent call when the job is routine.
- Each brief gives the goal, the files, the done-check and what not to touch, and asks for a short answer back.
- Don't delegate trivial work: a one-file read or a quick edit stays in the lead. Max 3 to 4 workers at once.
- Never save on high-stakes work: security, money, personal data, anything hard to undo. That stays on the lead model.

Why it works: most of a session's tokens go to reading and searching, which small models do just as well. The expensive model is kept for the parts where judgement matters. See [[AI Coordination]].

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