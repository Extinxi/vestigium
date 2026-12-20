---
name: memory-maintenance
description: Use when the user asks to improve long-term memory quality, consolidate notes, resolve conflicting facts, review old project knowledge or maintain the VESTIGIUM memory system.
---

# MEMORIA — maintain useful, trustworthy memory

## Layered memory model
- **L0 — stable operating rules:** short identity, durable preferences, safety limits and the NUCLEUS charter. Keep this very small.
- **L1 — active continuity:** current project brief, current status, current decisions, blockers and next actions. This is the first memory layer to retrieve for ongoing work.
- **L2 — durable knowledge:** focused semantic, episodic, procedural and project notes with source and time metadata.
- **L3 — archive and source material:** old session handoffs, historical records, raw source notes and superseded material. Search or open only when the current layers need evidence.

Do not put the full archive into every prompt. L0 is stable; L1 is routinely refreshed; L2 is retrieved selectively; L3 is consulted when needed.

## Memory lifecycle
1. **Capture:** identify a durable fact, preference, decision, event or reusable procedure.
2. **Classify:** profile/preference, semantic knowledge, episodic event, procedural method, project state, decision or review candidate.
3. **Check:** search for existing related notes before creating a new one.
4. **Reconcile:** compare source, date, scope and current validity. Do not treat a newer statement as globally replacing an older fact if the scope differs.
5. **Distil:** write the smallest self-contained statement that preserves meaning and useful context. Keep original source/provenance linked.
6. **Review:** mark uncertain inferences as candidates; request confirmation where needed.
7. **Maintain:** merge duplicates carefully, mark superseded information, add review/expiry dates when appropriate, and archive rather than silently delete.

## Memory quality fields
Where useful, record:
- `type` — preference, fact, event, procedure, project-state, decision, candidate.
- `created` and `updated` dates.
- `source` — user statement, file, URL or other evidence.
- `confidence` — confirmed, high, medium, low, or unverified.
- `status` — current, candidate, superseded, archived.
- `valid_from` / `valid_until` or `review_after` for time-sensitive facts.
- `project` and wikilinks to related notes.

Do not invent values for missing fields. Prefer concise frontmatter over rigid bureaucracy.

## Memory retrieval lessons
Use more than one retrieval signal when available: exact terms/filenames for precise names and IDs; tags/properties and dates for scope; semantic related-note search when Smart Connections is installed; graph/relationship links when Obsidian links reveal useful context. Retrieve a compact result list first, then expand only the best matches.

## Boundaries
- The Obsidian vault is the canonical human-readable knowledge base.
- Claude's own memory, session history and any optional Claude-Mem store are convenience/context layers, not silently merged sources of truth.
- Never store passwords, keys, session tokens or unnecessary sensitive details.
- Never auto-delete or overwrite conflicting history. Show the proposed merge or archive action first.
