# Security

VESTIGIUM gives an AI agent instructions and access to a folder of notes. Treat it like any tool that can read and change files.

- **Never store secrets in a vault.** Passwords, 2FA codes, API keys and tokens do not belong in notes. The filing protocol tells agents to refuse them.
- **Grant the narrowest access.** Give your AI host access to the vault folder, not your whole drive.
- **Read the approval rules** in `VAULTS/Vestigium/06_TUTELA/PERMISSIONS/Autonomy and Approval Rules.md` and adjust them before giving an agent more freedom.
- **Review third-party plugins and connectors** before you add them. The `security-reviewer` agent can help.

## Reporting a problem

If you find a security issue in VESTIGIUM itself (for example an instruction that could lead an agent to leak data or act without approval), email **extinxi@proton.me** with the details. Please don't open a public issue for it first.
