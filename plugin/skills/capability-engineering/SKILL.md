---
name: capability-engineering
description: Improve Claude workflows using context engineering, calibrated reasoning, tools, delegation, verification, memory and evaluation.
---
# Capability engineering

Goal: improve task outcomes without bloating prompts or adding unnecessary dependencies.

## Before a task
- Identify what must be known and what can be retrieved on demand.
- Load only the relevant VESTIGIUM skill, vault note and tool instructions.
- Choose effort appropriate to difficulty; do not demand maximum reasoning for routine work.

## Context construction
- Keep stable, high-value rules concise and early.
- Add only task-relevant memory with source paths and dates.
- Prefer a small set of authoritative notes over broad vault dumps.
- Separate facts, user preferences, hypotheses and outdated material.
- Offload large artifacts to files; return a compact checkpoint with decisions, status, blockers and next actions.

## Tool and agent use
- Inspect tool descriptions and permissions before use.
- Use the narrowest tool and minimum required access.
- Delegate only independent subtasks that are big enough to repay the overhead, with clear inputs, outputs and boundaries.
- Keep one owner responsible for integration and final verification.
- Do not parallelize dependent steps or ask multiple agents the same vague question.

## Execution
- Set the goal, the limits and what counts as done, and leave the method to the model.
- Change course when tool output contradicts the plan.
- Report what changed, what was checked and what remains uncertain.

## Quality gates
- Code: run tests, inspect diffs, check edge cases and avoid claiming success without results.
- Research: cite primary sources and separate fact from inference.
- Documents: check completeness, consistency, formatting and requested file format.
- Actions: follow the VESTIGIUM approval rules (see nucleus); get the user's yes for financial, publishing and backfire-prone changes.

## Learning loop
When a task fails, record the failure pattern and a reusable prevention rule only if it is likely to recur. Do not store temporary noise or duplicate instructions. Test changes on a few representative tasks.
