# VESTIGIUM Builder

A skill pack from [VESTIGIUM](https://github.com/Extinxi/vestigium). Build and run projects: software work, project planning, consistent naming, safe app and MCP integrations, and prompt testing, with engineering and security reviewers.

## Install

```
/plugin marketplace add Extinxi/vestigium
/plugin install vestigium-builder@vestigium
```

Install the full `vestigium` plugin or the packs you want, but not both. The full plugin already has everything in the packs.

This pack works on its own. If a VESTIGIUM vault is open, its skills also use it for memory and filing.

## Skills

| Skill | Use |
| --- | --- |
| `/vestigium-builder:nucleus` | Use when the user asks to operate through VESTIGIUM, wants help that may involve their long-term memory, personal knowledge, projects, recurring workflows, or wants the VESTIGIUM operating approach applied. Also useful as the explicit VESTIGIUM entry point. |
| `/vestigium-builder:build` | Use when the user wants to build, change, debug, test or review software, tools, websites, plugins, games or technical projects using VESTIGIUM context. |
| `/vestigium-builder:project` | Use when the user asks to plan, organise, track, review or execute a personal project, school project, software project, game project, or related tasks in VESTIGIUM. |
| `/vestigium-builder:project-identity` | Use when naming or configuring VESTIGIUM accounts, projects, workspaces, repositories, task trackers or IDE workspaces, so names stay consistent everywhere. |
| `/vestigium-builder:app-integration` | Use when the user wants Claude, ChatGPT, Codex or VESTIGIUM to connect to a local desktop app, cloud service, MCP server, CLI or API. |
| `/vestigium-builder:integrations` | Use when the user asks to connect VESTIGIUM or an AI host to an external service, install a plugin, configure an MCP server, or automate an account. |
| `/vestigium-builder:prompt-audit` | Use when the user asks what instructions, skills, memory or tools are influencing a task, when a long prompt seems inefficient, or when improving a VESTIGIUM skill or workflow. |
| `/vestigium-builder:prompt-lab` | Use when a VESTIGIUM skill, instruction, prompt, agent definition or workflow needs to be improved because it produced weak, inconsistent, costly or incomplete results. |
| `/vestigium-builder:verify` | Use when the user asks for a check or second opinion, or before finishing work where a mistake would be costly or hard to notice, such as a release, a security change or a large deliverable. |

## Agents

| Agent | Use |
| --- | --- |
| `vestigium-builder:engineering-reviewer` | Specialist for reviewing software changes, plugin design, architecture, tests and technical quality after implementation. |
| `vestigium-builder:security-reviewer` | Specialist for reviewing permissions, plugins, local file access, prompt injection, secrets and destructive operations. |
| `vestigium-builder:project-operator` | Specialist for breaking a complex VESTIGIUM project into milestones, dependencies and verifiable next actions. |
| `vestigium-builder:app-operator` | Plans and audits safe integrations between VESTIGIUM, AI hosts and local or cloud applications. |
| `vestigium-builder:implementation-builder` | Implement a bounded VESTIGIUM project change with acceptance checks and a concise handoff. |

Every pack includes `nucleus`. It holds the VESTIGIUM operating method and approval rules that the other skills refer to.

Version 1.2.0, generated from the full plugin by `tools/build_packs.py`. Do not edit these files by hand.

## License

VESTIGIUM Personal Use License: free to use and change for yourself; no re-uploading, selling or claiming it as your own. See [LICENSE.md](LICENSE.md).
