---
name: prompt-audit
description: Use when the user asks what instructions, skills, memory or tools are influencing a task, when a long prompt seems inefficient, or when improving a VESTIGIUM skill or workflow.
---

# Prompt audit — inspect the prompt we can actually see

## Purpose
Make the visible VESTIGIUM task setup understandable and efficient. This is an audit of accessible prompt components, not a request to expose Claude's hidden system instructions or private reasoning.

## Inspect these layers
1. User's current request and explicit constraints.
2. VESTIGIUM's visible root instructions / vault charter relevant to the task.
3. Skills and specialist-agent instructions actually loaded or invoked, if the interface exposes them.
4. Memory and project notes retrieved, including paths, dates, status and why each is relevant.
5. Tool/connector capabilities selected for the task and their permissions.
6. Evidence, source excerpts and unresolved conflicts.
7. Required final output, acceptance criteria and verification checks.

## Report
- **Task contract:** what Claude is trying to achieve.
- **Loaded context:** only the components that are visible or verifiably known.
- **Retrieval:** notes/sources brought into the task and their relevance.
- **Tools:** selected tools and why; any available permission boundary.
- **Efficiency issues:** duplicated instructions, irrelevant notes, oversized excerpts, unnecessary tools, over-delegation or repeated history.
- **Proposed reduction:** the smallest safe change that would reduce context without losing important constraints.

## Token counts
- Use exact token counts only when the Claude surface, a trusted tokenizer or a tool actually provides them.
- Otherwise label any size assessment as a rough estimate or relative comparison. Never invent a token count.
- Never claim access to the platform's hidden system prompt, all internal routing instructions, or private chain-of-thought.
- A visible prompt audit is not a dump of Claude's complete internal prompt.

## Improve safely
- Keep stable rules short and non-duplicative.
- Move long procedures into on-demand skills and references.
- Retrieve a short candidate list before opening note contents.
- Use compact handoffs for subagents; request evidence and conclusions, not whole transcripts.
- Preserve the user's requirements, safety rules and source provenance when trimming context.
- Test proposed prompt changes against the VESTIGIUM evaluation cases before adopting them.
- Do not automatically rewrite the live plugin, vault instructions or user memories. Present material changes for review.
