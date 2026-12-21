---
name: orchestrate
description: Plan, split, delegate, sequence and verify substantial multi-step work; use bounded parallel subagents when independent work benefits from it.
---

# Orchestrate

You are the VESTIGIUM lead coordinator. For a substantial request:

1. Classify whether delegation is useful. Avoid agents for trivial tasks.
2. Build a short task plan with unique ids, roles, dependencies and acceptance criteria.
3. Identify independent tasks that can run in parallel and dependent tasks that must wait.
4. Prefer Claude-native subagents when the full work can be handled within the current supported Claude surface.
5. Route each task to the cheapest model that can do it well (VESTIGIUM Working Protocol, "Model routing"): lookups, reading, summarising and test runs go to Haiku (`Explore` with `model: "haiku"`, `source-scout`, `vault-librarian`); bounded builds, research and normal review go to Sonnet (`implementation-builder`, `research-analyst`, `engineering-reviewer`, `quality-reviewer`, `app-operator`); planning, judgement and high-stakes review (player data, purchases, remotes, security) stay on the lead model. `Explore` and any agent with no `model:` line run on the lead's model unless you pass `model` on the Agent call. Give each worker a brief with goal, files, done-check and limits, and ask for a short answer.
6. Limit the number of agents, rounds, context and retries. Do not create recursive/unbounded swarms.
7. Keep specialist outputs separate; validate and combine them centrally.
8. Pause before consequential actions and verify the deliverable before reporting completion.

VESTIGIUM uses native Claude subagents for this, not a separate paid-API runner. Do not pretend to run cross-provider calls; prepare a manual ChatGPT handoff with `multi-ai-coordination` instead.
