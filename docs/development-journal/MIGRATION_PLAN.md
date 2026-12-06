# KAI Developer Journal — Historical Migration Plan

**Migration mode:** central, additive, provenance-preserving  
**Execution status:** NOT STARTED — inventory and architecture review required

## 1. Objective

Migrate existing development histories into the central KAI Developer Journal without loss of source context, chronology, authorship where available, or verification limitations.

A migration is complete only when every in-scope source is inventoried, classified, imported or explicitly excluded with rationale, hash-checked, deduplicated, and reconciled against its source.

## 2. Source classes

| Source class | Examples | Migration treatment |
|---|---|---|
| Daily / weekly reports | Daily reports, weekly summaries | Import as historical report records; preserve original dates and source refs |
| Changelogs | Root and module CHANGELOG.md | Import release/change entries with original version and date |
| Sprint / closure registers | Sprint plans, closure registers | Import work items and closure claims as historical claims; do not promote to VERIFIED |
| Engineering journals | Dev logs, progress logs, implementation diaries | Preserve chronological entries and original author/source |
| Architecture decisions | ADRs, decision registers | Link as decision records; normative authority remains with approved decision source |
| Bug / incident records | Issues, incident reports, root-cause records | Link issue, affected SHA, fix SHA and regression evidence |
| Git history | Commits, tags, merges | Index source identities and metadata; do not duplicate full Git object history |
| CI / test evidence | Actions runs, test reports, artifacts | Import exact run/job/step/SHA evidence and artifact digests when available |
| Annual / milestone reports | PR #267 annual report | Retain as derived historical report; preserve draft/approval status |

## 3. Migration phases

### M0 — Freeze and baseline
- Record exact source repository default branch, HEAD SHA and inventory timestamp.
- Snapshot candidate paths and blob SHAs.
- Record repository lifecycle (active, frozen, archived) from the authoritative repository registry.
- No source file is modified.

### M1 — Classification
- Classify each candidate as canonical source, derived report, duplicate, superseded, incomplete, or out of scope.
- Identify duplicate copies and subtree/vendor snapshots.
- Preserve conflicting records separately until an owner resolves them.
- Mark unsupported dates/authors/statuses as unknown.

### M2 — Extraction
- Extract structured entries without rewriting original claims.
- Preserve source text or a content-addressed source snapshot where legally and technically permitted.
- Record original path, ref, blob SHA, source URL and SHA-256.
- Normalize dates only into a separate field; retain the original date string.

### M3 — Import and deduplication
- Assign deterministic journal IDs from source repository + source object identity + entry identity.
- Use exact source identity first; content hashes only as a secondary duplicate signal.
- Keep one canonical imported record with links to every duplicate source location.
- Do not merge records solely because their text is similar.

### M4 — Reconciliation
- Compare source candidate counts, imported counts, exclusions, duplicates and unresolved conflicts.
- Require zero unexplained omissions.
- Validate all records against the schema and semantic rules.
- Generate per-repository and per-source-class reconciliation reports.

### M5 — Acceptance
- Owner review of migration exceptions and conflicts.
- Current-SHA CI evidence for migration validators.
- Publish migration completion only after all in-scope repositories pass reconciliation.

## 4. Initial candidate sources already observed

The previous 33-repository tree inventory identified recurring root and module CHANGELOGs across the organization; historical candidates include:

- `atclang/docs/history/SPRINTS-2026-09-16.md`
- `atclang/docs/history/CLOSURE-REGISTER-2026-09-16.md`
- `genesis-engine/modules/atc-genesis-engine/VISION_EVOLUTION_LOG.md`
- `a-townchain-os-docs/docs/monorepo-legacy/docs/CLEANUP_LOG.md`
- `a-townchain-os-docs/docs/AGENT_COORDINATION.md`
- `genesis-chronicles/STATUS.md`
- `a-townchain-ecosystem/docs/reports/ENTWICKLER_TAGEBUCH_2026.md` (proposed by PR #267; draft review, not yet canonical on main at the architecture baseline)

These are candidate source references, not a completed migration inventory. Their content, exact source refs and blob hashes must be revalidated against current repository HEADs during M0/M1.

## 5. Migration acceptance criteria

- 100% of in-scope repositories have a recorded default branch and full HEAD SHA.
- 100% of candidate source files have a path, source ref and blob SHA or a documented reason why no blob exists.
- Every candidate is imported, explicitly excluded with rationale, or tracked as blocked.
- Zero unexplained source-to-import count differences.
- Zero duplicate canonical IDs.
- 100% of imported entries validate against the schema.
- 100% of imported records preserve source provenance and original status.
- Zero source files or Git history deleted or rewritten by migration.
- All unsupported verification claims remain historical/unverified.

## 6. Explicit non-goals

- Do not rewrite or consolidate all repository CHANGELOGs in the migration phase.
- Do not delete historical files after import.
- Do not treat generated annual/monthly summaries as raw source events.
- Do not claim that migration is complete based only on the previous filename inventory.
