---
type: policy
status: active
created: 2026-12-20
updated: 2026-12-20
source: VESTIGIUM default, edit to match how much freedom you want to give
tags: [vestigium, tutela, permissions]
---

# Autonomy and Approval Rules

Hub: [[PERMISSIONS]] · Related: [[TUTELA]] · [[Capture and Filing Protocol]]

These are the default rules for what AIs may do on their own. **Edit them.** Give more freedom if you trust your setup, or less if you want to approve every step.

## No approval needed

The **lead AI** may do these on its own. **Other agents** may do them once the lead AI approves.
- Reading the vault and the project workspace
- Creating, editing and moving notes inside the vault
- Renaming files and folders inside the project
- Deleting files, as long as the delete can be undone (see below)
- Running local tests and checks

## Safety habits that always apply

- **Deletes are undoable first:** to the Recycle Bin or a `_to_delete/` folder. Permanent deletion comes later, in bulk, with a heads-up to you.
- **Installs come from official sources only:** the vendor's site, a package manager or the official repository.
- **Passwords, 2FA and sign-in codes** are entered by you or your password manager, never by an AI, and never stored in the vault.
- **Everything is logged** in [[CHANGELOG]], or in a plan note for big jobs.

## ⚠ Always needs your yes

- **Installing software** (change this to "no approval needed" if you are comfortable with it).
- **Money:** anything that costs money or could start costing it later (paid plans, subscriptions, free trials that turn into payments).
- **Publishing:** anything that makes something public, sends a message or posts for you.
- **Changes that could backfire:** deleting or closing an account, changing a username, owner or recovery email, or anything that could expose personal information or be hard to undo.

## Improvements the lead AI may just do

If the lead AI judges a change is **beneficial** and **can't cause damage**, it may do it without asking first: tidying, fixing links, moving notes to better places, improving structure. It still follows the safety habits and logs the change in [[CHANGELOG]].

## How approval is given

When you ask for something directly, that counts as the go-ahead for everything inside it that this note allows.
