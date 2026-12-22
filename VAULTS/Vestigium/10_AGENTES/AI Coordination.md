---
type: guide
status: active
tags: [vestigium, ai, coordination]
---
# AI coordination

[[VESTIGIUM Home]] · [[VESTIGIUM Working Protocol]]

Practices for running several AI agents on one project. Use them according to the task and verify results in the host that actually performed the work.

## Leads and specialists

- Claude and ChatGPT/OpenAI share planning, review and synthesis authority. Claude resolves an unresolved tie after both leads consider the evidence.
- When work is handed out, choose a scout for focused lookups, a builder for implementation, a critic for independent review and a librarian for durable notes. One person or agent can cover several roles on small tasks.
- Give each task a goal, owned files, constraints, acceptance checks and a requested response format. Assign separate areas when work runs in parallel.
- Use a separate reviewer when a mistake would be costly. Hand work to an agent only when it is independent and big enough to be worth the brief.

## Review and the LLM Council

For consequential decisions, obtain independent initial answers, anonymize candidates where practical, and have reviewers assess evidence against criteria written in advance. Record disagreements and verify factual claims with sources.

For versioned deliverables, use measured checks first. A failed required check blocks a pass. For subjective criteria, three independent reviewers can grade each criterion from 0 to 2. Calculate the median for each criterion and then the weighted score out of 10. Choose the best passing version, keeping earlier versions and their evidence. Treat small score changes cautiously.

The local `tools/evaluate_panel.py` calculates scores from supplied evidence and grades. It does not call models or establish reviewer independence.

## Context and handoffs

- Retrieve relevant notes with `tools/build_context.py --scope ai --query "review" --summary` from the project root. Read full sections when needed.
- Keep stable host instructions short. Maintain current project state with verified results, dated decisions, open questions and ownership.
- End work with a handoff describing changes, evidence, unfinished work and the next concrete action.

## Evaluation

Compare a new workflow against the usual approach on representative tasks. Record time to accepted result, cost where available, revisions and verification depth.

