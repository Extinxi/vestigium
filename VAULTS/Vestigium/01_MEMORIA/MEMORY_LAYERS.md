---
type: architecture
status: active
created: 2026-12-18
updated: 2026-12-18
tags: [memoria, memory, context]
---

# MEMORIA — layered memory architecture

The vault can hold much more information than Claude should load into one task. Store durable knowledge in Obsidian and retrieve only the layers relevant to the current request.

## L0 — stable operating rules

Short and rarely changing: NUCLEUS charter, durable preferences, language/style constraints, safety boundaries and project-wide rules. Keep these small. Do not repeat them in every project note.

## L1 — active continuity

The current project/session packet: goal, status, accepted decisions, last verified result, blockers, next actions and relevant paths. This is the first layer to retrieve for an ongoing project.

## L2 — durable knowledge

Focused semantic facts, preferences, events, procedures, project notes, sources and decision records. Include provenance, created/updated dates, confidence and validity where useful.

## L3 — archive and raw source

Historical handoffs, old session records, source material, previous project states and superseded notes. Do not load by default. Search or open when current notes need evidence or historical context.

## Retrieval sequence

1. Read the active task contract.
2. Find the relevant L1 project/session note.
3. Search L2 by exact names/IDs, properties, tags and links.
4. Use one optional semantic retrieval layer only if exact/linked search is not enough.
5. Read L3 only to establish provenance, history or resolve conflict.
6. Return a small context packet with paths and dates.

## Maintenance

- Refresh L1 when project state materially changes.
- Keep L2 focused and source-linked.
- Move obsolete active summaries to L3 rather than silently deleting.
- Resolve conflicting claims with dates, scope and sources; do not erase historical truth.
- Never store API keys, passwords, authentication tokens or unnecessary sensitive details.
