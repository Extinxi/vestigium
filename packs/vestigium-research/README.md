# VESTIGIUM Research

A skill pack from [VESTIGIUM](https://github.com/Extinxi/vestigium). Evidence-led research: quick checks, multi-source deep research, and council reviews that compare independent answers from Claude and other models.

## Install

```
/plugin marketplace add Extinxi/vestigium
/plugin install vestigium-research@vestigium
```

Install the full `vestigium` plugin or the packs you want, but not both. The full plugin already has everything in the packs.

This pack works on its own. If a VESTIGIUM vault is open, its skills also use it for memory and filing.

## Skills

| Skill | Use |
| --- | --- |
| `/vestigium-research:nucleus` | Use when the user asks to operate through VESTIGIUM, wants help that may involve their long-term memory, personal knowledge, projects, recurring workflows, or wants the VESTIGIUM operating approach applied. Also useful as the explicit VESTIGIUM entry point. |
| `/vestigium-research:research` | Use when the user asks for research, current information, comparisons, technical verification, or wants external findings preserved in VESTIGIUM's SCIENTIA knowledge base. |
| `/vestigium-research:deep-research` | Plan and execute multi-source research with source strategy, iterative investigation, evidence tracking and a useful final report. |
| `/vestigium-research:council-review` | Compare independent Claude and OpenAI answers using evidence and shared criteria. |
| `/vestigium-research:multi-ai-coordination` | Coordinate Claude and ChatGPT/OpenAI as equal leads in VESTIGIUM. |
| `/vestigium-research:verify` | Use when the user asks for a check or second opinion, or before finishing work where a mistake would be costly or hard to notice, such as a release, a security change or a large deliverable. |

## Agents

| Agent | Use |
| --- | --- |
| `vestigium-research:research-analyst` | Specialist for current web research, source comparison and evidence synthesis. Delegate research questions with several sources or technical uncertainty. |
| `vestigium-research:council-reviewer` | Critically evaluate candidate model outputs against evidence and explicit acceptance criteria. |
| `vestigium-research:cross-model-coordinator` | Coordinate equal Claude and ChatGPT/OpenAI leads and reconcile their proposals. |

Every pack includes `nucleus`. It holds the VESTIGIUM operating method and approval rules that the other skills refer to.

Version 1.2.0, generated from the full plugin by `tools/build_packs.py`. Do not edit these files by hand.

## License

VESTIGIUM Personal Use License: free to use and change for yourself; no re-uploading, selling or claiming it as your own. See [LICENSE.md](LICENSE.md).
