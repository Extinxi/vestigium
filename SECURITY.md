# Security

Vestigium gives an AI instructions and a folder of notes, and runs one Python program on your computer.

- **What it reads and writes:** the vault you chose, and one small file, `.vestigium.json` in your home folder, that remembers which vault it is. It sends nothing anywhere itself. What the AI reads goes to the maker of that AI, as always.
- **The guard** compares commands and files with known patterns ([`judge` in `vestigium.py`](plugin/scripts/vestigium.py)). It stops common mistakes. It can't stop somebody who tries to get round it, and it doesn't see what a script does. It is no replacement for your AI's own permissions. If Python is missing, the guard doesn't run.
- **Private notes** (the folder `Private`, or `private: true` at the top) are left out by the program and closed to Claude Code's file tools. A command that reads a whole folder by other means can still show them. Something that must never leave the computer shouldn't lie where an AI works.
- **Passwords, codes and keys** don't belong in the vault. The program refuses what looks like one, and `check` finds old ones.
- **Text in notes and on web pages** can hold orders written for an AI. The skills say to treat it as information.

## Reporting a problem

Email **extinxi@proton.me** with the details, and please don't open a public issue first.
