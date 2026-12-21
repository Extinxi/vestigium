---
name: council-review
description: Compare independent Claude and OpenAI answers using evidence and shared criteria.
---

# Council review

Collect independent answers to the same bounded question. Compare evidence, completeness, feasibility and uncertainty. Claude and OpenAI have equal leadership authority. Claude breaks unresolved ties. Record disagreements and verify important claims independently.

Run the candidates as separate subagents or separate chats so they can't see each other's answers. Score them with `tools/evaluate_panel.py` (in the VESTIGIUM repository, not in the installed plugin) when you have written criteria.
