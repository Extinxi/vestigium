---
name: verify
description: Use when the user asks for a check or second opinion, or before finishing work where a mistake would be costly or hard to notice, such as a release, a security change or a large deliverable.
---

# Verify

Current Claude models check their own work as they go, so this is not a step to repeat after every task. Use it when the user asks for a check, or when a mistake would be costly or would not show up in the normal output.

Pick the checks that could catch a real problem in this deliverable:

- **Request:** open the final file or result itself, not the draft, and compare it with what was asked.
- **Code:** run the tests, build and type checks that cover the change. Report which commands ran and what they returned.
- **Files and archives:** they exist in the right place and open, archives pass an integrity test, and links, references and any hashes match.
- **Research:** important claims have a current source that says so. Mark what is a vendor's claim or your own inference.
- **Memory notes:** source and date are there, and no newer note replaces them.
- **Side effects:** no exposed secrets, and nothing changed outside the task.

One pass is enough. If nothing has changed since a check passed, use that result. For high-stakes work (security, money, personal data, publishing), an independent reviewer can be worth its cost.

Say "verified" only about checks you ran, and name what was not tested. Passing an archive check or a test does not mean the feature is fully tested or that installation was tried.
