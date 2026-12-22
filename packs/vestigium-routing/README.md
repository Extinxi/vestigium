# VESTIGIUM Routing

A skill pack from [VESTIGIUM](https://github.com/Extinxi/vestigium). Cost-saving model routing: the lead model plans and reviews, and cheaper subagents take separate pieces that are big enough to hand out. Includes planning, building and review agents.

## Install

```
/plugin marketplace add Extinxi/vestigium
/plugin install vestigium-routing@vestigium
```

Install the full `vestigium` plugin or the packs you want, but not both. The full plugin already has everything in the packs.

This pack works on its own. If a VESTIGIUM vault is open, its skills also use it for memory and filing.

## Skills

| Skill | Use |
| --- | --- |
| `/vestigium-routing:nucleus` | Use when the user asks to operate through VESTIGIUM, wants help that may involve their long-term memory, personal knowledge, projects, recurring workflows, or wants the VESTIGIUM operating approach applied. Also useful as the explicit VESTIGIUM entry point. |
| `/vestigium-routing:orchestrate` | Decide whether to split large work between subagents, choose the model for each piece, and combine the results. Use when a task has independent parts big enough to hand out. |
| `/vestigium-routing:execute` | Use when the user wants a larger task carried through to a finished result with VESTIGIUM, including planning, tools, approvals and follow-up. |
| `/vestigium-routing:verify` | Use when the user asks for a check or second opinion, or before finishing work where a mistake would be costly or hard to notice, such as a release, a security change or a large deliverable. |
| `/vestigium-routing:capability-engineering` | Improve Claude workflows using context engineering, calibrated reasoning, tools, delegation, verification, memory and evaluation. |

## Agents

| Agent | Use |
| --- | --- |
| `vestigium-routing:orchestration-planner` | Design a bounded task decomposition with explicit dependencies and acceptance criteria. |
| `vestigium-routing:implementation-builder` | Implement a bounded VESTIGIUM project change with acceptance checks and a concise handoff. |
| `vestigium-routing:quality-reviewer` | Independent reviewer for VESTIGIUM deliverables where a mistake would be costly. Check the user's requirements, evidence, completeness, consistency and unsupported claims without repeating the main agent's work. |
| `vestigium-routing:engineering-reviewer` | Specialist for reviewing software changes, plugin design, architecture, tests and technical quality after implementation. |
| `vestigium-routing:research-analyst` | Specialist for current web research, source comparison and evidence synthesis. Delegate research questions with several sources or technical uncertainty. |
| `vestigium-routing:source-scout` | Locate the project files and notes needed for a focused VESTIGIUM task. |
| `vestigium-routing:vault-librarian` | Specialist for searching, checking, classifying and proposing improvements to the VESTIGIUM Obsidian vault. Delegate read-only vault audits or memory retrieval when a separate context helps. |

Every pack includes `nucleus`. It holds the VESTIGIUM operating method and approval rules that the other skills refer to.

Version 1.2.0, generated from the full plugin by `tools/build_packs.py`. Do not edit these files by hand.

## License

VESTIGIUM Personal Use License: free to use and change for yourself; no re-uploading, selling or claiming it as your own. See [LICENSE.md](LICENSE.md).
