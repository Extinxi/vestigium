---
name: context
description: Use when a task is long, multi-step, involves many files or notes, needs past project context, or the conversation is becoming difficult to manage. Optimise what Claude reads and carries forward.
---

# Context engineering — retrieve only what helps

## Objective
Give Claude the smallest reliable context set that is sufficient to complete the task. More context is not automatically better.

## Context assembly sequence
1. **Task contract:** restate the goal, required deliverable, constraints, deadline if relevant, and what counts as done.
2. **Find the active project:** locate its current overview/status/decision note. Do not scan every folder.
3. **Retrieve narrowly:** search by exact names and terms first; inspect headings or a compact index before opening full notes; follow only high-value links.
4. **Expand progressively:** fetch the specific sections or source passages needed. Prefer short excerpts with paths, dates and provenance over large raw dumps.
5. **Resolve context:** distinguish current decisions from drafts, old plans, guesses and superseded facts. Note conflicts explicitly.
6. **Create a compact task packet:** only when the work is substantial, capture the goal, constraints, relevant notes, decisions, sources, open questions, next actions and verification criteria.
7. **Build a prompt packet:** for substantial work, assemble a compact task contract, selected notes and evidence, tools/permissions, output format and acceptance tests. Keep a list of included context paths so the context can be audited.
8. **Keep output bounded:** summarise large tool outputs immediately; do not paste huge logs or files into the conversation if a focused extract is enough.

## Context layers
- Always-on instructions: identity, stable user rules and safety boundaries only.
- Task skill: load the one workflow needed now.
- Retrieved memory: current project note plus only the relevant supporting notes.
- Evidence/tool output: only the passages needed to support the answer or action.
- Output contract: exact format, acceptance criteria and citations required by the task.

## Claude Code controls (only when running in Claude Code)
- Use `/context` to inspect what occupies the context window.
- Use `/compact` with a specific focus when a long task needs continuity. Preserve current objective, accepted decisions, completed work, unresolved risks, file paths and next actions.
- Use `/clear` before a genuinely unrelated task; use session resume/fork only when its history is useful.
- Put stable, critical project rules in a concise `CLAUDE.md`; put long procedures in skills and supporting references.
- Skills load their full instructions on demand; keep descriptions concise and specific.
- Subagents have separate context windows. Delegate isolated work and request a concise, evidence-linked result instead of copying their entire transcripts into the parent context.

## Context budget checklist
- Prefer one current project overview over several historical summaries.
- Ask subagents for structured findings and source paths, not their raw transcripts.
- For code repositories, use a compact file/symbol map before opening implementation files.
- For web pages, use clean extracted Markdown when available (the official Obsidian Defuddle skill is a separate companion); avoid carrying navigation and boilerplate into the task.
- Defer tool descriptions and connector setup until the task actually needs them.
- Never sacrifice critical user constraints, evidence or safety boundaries merely to reduce context.

## Rules
- Never claim that a vault or file was searched unless it was actually available and searched.
- Never claim unlimited context. Persistent storage and active model context are different things.
- Do not load the whole vault, entire chat history, every agent definition or every tool description by default.
- If a task cannot be completed with available context, say exactly what is missing and retrieve/ask for that item.
- Do not reveal hidden chain-of-thought. Provide concise conclusions, key reasons, evidence and uncertainty instead.
