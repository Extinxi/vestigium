<p align="center"><img src="docs/assets/vestigium-mark-gold.png" alt="Vestigium's mark" width="110"></p>
<h1 align="center">Vestigium</h1>
<p align="center"><b>A second brain for Claude Code and Codex, in plain notes on your own computer.</b></p>

Vestigium is a plugin. It makes a folder of notes for you, answers from them, saves what should be known next time, and hands large work to helpers on cheaper models. A small program checks the steps that can do harm, so those rules don't depend on the model remembering them.

It is the early, small version of [Corvigilium](https://github.com/Extinxi/corvigilium-open), a personal assistant with a window, a voice and local models. Vestigium does the part of it that fits inside an AI you already use.

## What you can say

| You say | What happens |
| --- | --- |
| "Make me a vault called My notes" | A folder with a few subfolders and a note that explains them. Open it in Obsidian or any editor |
| "Remember that my exam is on 2027-01-20" | One line in the memory note, with its date and source. A line about the same thing is shown, so you can say which counts |
| "What did I decide about the engine?" | An answer with the note it came from. When your notes don't say, it tells you so |
| "What should I do today?" | Late and coming tasks, active projects and their next step |
| "Go through these eight reports and compare them" | One helper for each part when the parts don't need each other. Easy work and step-by-step work stay with one |
| "Is this really finished?" | It looks at the result, and says what was checked and what wasn't |
| "Tidy my notes" | Broken links, doubles and facts that don't fit together. Nothing is deleted |

## Install

You need [Python](https://www.python.org/downloads/) 3.11 or newer, and on Windows also [Git for Windows](https://git-scm.com/downloads/win), because the guard runs in its shell.

**Claude Code**

```
/plugin marketplace add Extinxi/vestigium
/plugin install vestigium@vestigium
```

**Codex**

```
codex plugin marketplace add Extinxi/vestigium
```

Then install Vestigium from the plugin list, and look through its hooks when Codex asks whether you trust them.

Start a new session and say "make me a vault", or "use my notes in ..." and the folder you have.

## What is in it

**Eight skills.** They load when they are needed. `start` makes or connects a vault, `remember`, `recall`, `today` and `tidy` work with the notes, `work` divides large tasks, `research` weighs sources, and `check` looks at the result.

**Four helpers.** `scout` (Haiku) finds and reads, `researcher` (Sonnet) uses the web, `builder` (Sonnet) makes one bounded thing, and `reviewer` (the model you chose) looks for faults in what others made. Codex has helpers of its own, so there only the skills are used.

**One program**, [`vestigium.py`](plugin/scripts/vestigium.py), with nothing to install beside it. The skills use it, and you can too:

```
python vestigium.py find boat engine
python vestigium.py show "Projects/Boat.md"
python vestigium.py today
python vestigium.py check
```

**A galaxy of your notes**, if you want it. "Make me a vault with the universe" adds a plugin for Obsidian where each note is a star.

<p align="center"><img src="docs/assets/universe-galaxy-view.jpg" alt="The notes of a vault as a galaxy of stars" width="720"></p>

## The guard

Before Claude Code runs a command, or opens or changes a file, the program looks at it:

- **Stopped:** opening files that hold keys and passwords, opening your private notes, and writing a password or key into the vault.
- **Asks you first:** deleting whole folders, throwing away unsaved work in Git, force pushes, and making something public.

A note is private when it lies in the folder `Private` or has `private: true` at the top. Private notes are left out of every search, and you are told that they were.

It looks for known patterns. It can't see what a script does once it runs, so it is a seat belt and not a locked room. Keep Claude Code's own permissions on, and see [SECURITY.md](SECURITY.md).

## How well does it work?

- The program has its own tests, which run on Windows, macOS and Linux for each change.
- Six requests in the real Claude Code (2.1.358, Sonnet, 27 December 2026) with invented notes: finding a decision that replaced an older plan, a question the notes couldn't answer, saving two facts, an overview of the day, a deletion and a private note. All six went right, and the deletion and the private note were stopped.
- The rule for when to use helpers follows [a study of multi-agent systems](https://arxiv.org/abs/2512.08296), which found them much better on work with separate parts and worse on work where each step needs the one before.

**Not tried:** the plugin in Codex itself, and vaults with many thousands of notes. The search compares words, so it doesn't know that two different words mean the same. The skills tell the AI to try other words.

## From version 1

Version 2 is new from the ground up: eight skills in place of 23, four helpers in place of twelve, and no skill packs. If you had a pack, remove it and install `vestigium`. Your vault still works: say "use my notes in ..." and its folder. Everything from version 1, with its large vault template, is in [version 1.2.0](https://github.com/Extinxi/vestigium/releases/tag/v1.2.0). The [changelog](CHANGELOG.md) has the details.

To update later: `claude plugin marketplace update vestigium`, then `claude plugin update vestigium@vestigium`, and start a new session.

## License

Free to use, change and fill with your own notes. Not to be sold, uploaded elsewhere or shown as your own work. The terms are in [LICENSE.md](LICENSE.md), and credits in [CREDITS.md](CREDITS.md).

Made by **Extinxi** · extinxi@proton.me
