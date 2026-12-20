# Credits and third-party notices

VESTIGIUM's agents, skills, protocols, vault structure, tools and the Vestigium Universe plugin were written for this project. A line-by-line comparison against the public skill and agent collections that VESTIGIUM recommends (listed below) found no copied text. Ideas that VESTIGIUM builds on are credited here.

## Built on

| Project | Used for | License | Bundled? |
| --- | --- | --- | --- |
| [Claude Code](https://code.claude.com) and the Claude plugin format, by Anthropic | Host, subagents, skills and plugin/marketplace format | Anthropic terms | No |
| [Obsidian](https://obsidian.md) and its plugin API | Vault editor; the Universe plugin uses the Obsidian API | Obsidian terms | No |

## Recommended companions (not included)

These are mentioned in skills and agents as optional tools. VESTIGIUM does not contain their code or text; install them from their own sources if you want them.

| Project | Author | License |
| --- | --- | --- |
| [obsidian-skills](https://github.com/obsidianmd/obsidian-skills) | Steph Ango (Obsidian) | MIT |
| [Superpowers](https://github.com/obra/superpowers) | Jesse Vincent | MIT |

## Ideas and methods

- **PARA method** by Tiago Forte ([Forte Labs](https://fortelabs.com/blog/para/)) informs the split between active work, areas, resources and archives in the sorting guide.
- **LLM council**: collecting independent model answers and reviewing them against criteria is a widely used evaluation pattern; the `council-review` skill and `evaluate_panel.py` are an original implementation of it.
- **Architecture Decision Records**, **OpenAI agent and evaluation guidance**, **USGS metadata guidance** and **service success measurement** are cited as sources in `VAULTS/Vestigium/02_SCIENTIA/SOURCES/`.

## Trademarks

Claude and Anthropic are trademarks of Anthropic, PBC. Obsidian is a trademark of Dynalist Inc. ChatGPT, Codex and OpenAI are trademarks of OpenAI. GitHub is a trademark of GitHub, Inc. VESTIGIUM is an independent project and is not affiliated with, endorsed by or sponsored by any of them. Product names are used only to describe compatibility.

## Missing a credit?

If you believe something here is yours and isn't credited correctly, email extinxi@proton.me and it will be fixed.
