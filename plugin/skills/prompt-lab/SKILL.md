---
name: prompt-lab
description: Use when a VESTIGIUM skill, instruction, prompt, agent definition or workflow needs to be improved because it produced weak, inconsistent, costly or incomplete results.
---

# Prompt and workflow improvement lab

Do not optimise instructions by taste alone. Treat a prompt or skill as a versioned procedure that must pass representative tests.

## Method
1. Identify the failure precisely: wrong trigger, missing context, poor tool choice, incomplete execution, weak verification, unsafe action or poor final format.
2. Collect a small set of representative examples, including at least one normal case and one edge case. Remove private data before saving examples.
3. Record the current expected behaviour and baseline result.
4. Trace the failure to the smallest likely cause. Do not rewrite the entire plugin for one bad example.
5. Propose one focused change to the skill description, instructions, reference material or command workflow.
6. Run the same test set against the revised version. Add a regression test for the failure.
7. Compare correctness, completeness, evidence quality, unnecessary tool calls, context consumed where observable, side effects and response usefulness.
8. Keep the change only if it improves the important criteria without causing regressions. Record the version, results and limitations.

## Prompt construction principles
- Give each skill one clear purpose and a precise activation description.
- Put stable rules in concise top-level instructions; put procedures and examples in on-demand skills/references.
- Specify inputs, task boundaries, tool permissions, output format and acceptance criteria.
- Prefer explicit evidence requirements and stop conditions over vague instructions like “be very smart”.
- State the goal, the facts the model can't know, the real limits and what counts as done. Use numbered steps only when the order matters.
- Write a rule once, in a normal voice, with its reason. Words like "always" and "for every prompt", and capitals for emphasis, can make current models do extra work.
- Name a specific check to run instead of a general "double-check your work". Offer subagents and skills with the condition that makes them worth using.
- When a new main model comes out, review rules that were written to push an older one. Smaller models may still need clear steps.
- Do not stuff examples, all vault content or every possible tool into every prompt.
- Do not instruct models to reveal private chain-of-thought. Ask for a concise rationale, evidence, assumptions and conclusion.

## Prompt transparency
When asked how Claude is being instructed, use `prompt-audit` to inspect the accessible VESTIGIUM layers. Identify which instructions and skills are known to be active, what memory was retrieved, and which tools were selected. Do not claim to expose the entire hidden Claude prompt. Give exact token counts only when the current interface or a trusted tool supplies them; otherwise use clearly labelled estimates.

## Improvement boundary
Do not silently edit the active plugin or auto-install prompt optimisers. Present proposed changes and test results. Keep rollback copies. Use DSPy/GEPA-style reflective optimisation only as a future developer experiment with a fixed test set; it is not a requirement for everyday VESTIGIUM use.
