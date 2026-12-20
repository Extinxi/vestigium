---
type: evaluation
status: active
created: 2026-12-18
updated: 2026-12-18
tags: [vestigium]
---

# VESTIGIUM Retrieval Evaluation Plan

[[VIGILIA]] · [[MEMORY_LAYERS]]

## Purpose

Check whether focused retrieval finds current, relevant evidence with reasonable context size.

## Trial design

Use the same host and retrieval settings for each query. Record the command, returned paths, elapsed time, estimated context size and whether the expected note appeared. Review the full note for current claims. Repeat after material changes.

| Scope | Query | Expected note |
| --- | --- | --- |
| core | VESTIGIUM Working Protocol | VESTIGIUM Working Protocol |
| ai | AI Coordination | AI Coordination |
| all | Autonomy and Approval Rules | Autonomy and Approval Rules |
| research | VESTIGIUM Research Synthesis Operating Practices | VESTIGIUM Research Synthesis - Operating Practices |
| workflows | VESTIGIUM Research to Action Playbook | VESTIGIUM Research to Action Playbook |

## Scoring

For each query mark found or missed in the first five results. Count irrelevant results in those five. Record stale or contradictory material separately. Compare results with a baseline before changing retrieval settings. This small set is a smoke test and cannot establish general accuracy.

## State

### Smoke test on the template vault, 2026-12-20

Run with `tools/build_context.py`, limit 5, 12,000 characters, summary mode. Single local run; expected-title checks only, no relevance grading. Re-run it on your own vault once it has real notes.

| Query | Found | Characters | Time (ms) | Returned paths |
| --- | --- | ---: | ---: | --- |
| VESTIGIUM Working Protocol | yes | 6222 | 2.64 | 00_NUCLEUS/VESTIGIUM Working Protocol.md<br>00_NUCLEUS/Capture and Filing Protocol.md<br>00_NUCLEUS/VESTIGIUM Sorting Guide.md<br>00_NUCLEUS/NUCLEUS.md<br>00_NUCLEUS/UNIVERSE_NAVIGATION.md |
| AI Coordination | yes | 5206 | 2.92 | 10_AGENTES/AI Coordination.md<br>10_AGENTES/AI Agents.md<br>00_NUCLEUS/README.md<br>00_NUCLEUS/VESTIGIUM Sorting Guide.md<br>00_NUCLEUS/VESTIGIUM Working Protocol.md |
| Autonomy and Approval Rules | yes | 5248 | 9.86 | 06_TUTELA/PERMISSIONS/Autonomy and Approval Rules.md<br>00_NUCLEUS/Capture and Filing Protocol.md<br>00_NUCLEUS/VESTIGIUM Working Protocol.md<br>06_TUTELA/PERMISSIONS/PERMISSIONS.md<br>CLAUDE.md |
| VESTIGIUM Research Synthesis Operating Practices | yes | 4052 | 1.70 | 02_SCIENTIA/SYNTHESIS/VESTIGIUM Research Synthesis - Operating Practices.md<br>02_SCIENTIA/SOURCES/VESTIGIUM Source - OpenAI Evaluation Best Practices.md<br>02_SCIENTIA/SOURCES/VESTIGIUM Source - Architecture Decision Records.md<br>02_SCIENTIA/SOURCES/VESTIGIUM Source - Obsidian Internal Links.md<br>02_SCIENTIA/SOURCES/VESTIGIUM Source - Obsidian Properties.md |
| VESTIGIUM Research to Action Playbook | yes | 2985 | 0.77 | 05_ARS/PLAYBOOKS/VESTIGIUM Research to Action Playbook.md<br>05_ARS/PLAYBOOKS/PLAYBOOKS.md<br>05_ARS/ARS.md<br>05_ARS/SKILLS/SKILLS.md<br>05_ARS/TOOL_GUIDES/TOOL_GUIDES.md |
