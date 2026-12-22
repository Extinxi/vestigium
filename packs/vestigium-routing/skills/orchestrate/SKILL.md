---
name: orchestrate
description: Decide whether to split large work between subagents, choose the model for each piece, and combine the results. Use when a task has independent parts big enough to hand out.
---

# Orchestrate

You are the VESTIGIUM lead. Give a separate piece of work to a subagent when it is independent of the rest and big enough to repay the subagent's own start-up reading: several research questions, many files to read, or parts with a clear interface between them. Otherwise do it yourself. A small or closely linked job usually costs more when it is split.

When you do delegate:

- Pick the cheapest model that can do that piece well. Finding, reading and summarising go to Haiku (`Explore` with `model: "haiku"`, `source-scout`, `vault-librarian`). Bounded builds, research and normal review go to Sonnet (`implementation-builder`, `research-analyst`, `engineering-reviewer`, `quality-reviewer`, `app-operator`). `Explore` and any agent with no `model:` line run on the lead's model unless you pass `model` on the Agent call.
- Keep planning, judgement and high-stakes work (security, money, personal data, anything hard to undo) on the lead model.
- Give each worker the goal, the files, what counts as done and what not to touch, and ask for a short answer with evidence.
- Run independent pieces in parallel, at most 3 to 4 workers at once. Workers don't start their own workers.
- You own the combined result. Don't redo a worker's lookups unless something in its answer looks wrong.

Follow the approval rules in `nucleus` before consequential actions.

VESTIGIUM uses native Claude subagents and has no live link to other AI providers. For ChatGPT or Codex, prepare a manual handoff with `multi-ai-coordination`.
