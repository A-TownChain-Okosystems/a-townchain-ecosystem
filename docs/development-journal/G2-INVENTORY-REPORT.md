# G2 Inventory Revalidation — 2026-12-15

## Result

**HEAD/TREE REVALIDATED — CANDIDATE DISCOVERY OPEN**

Live revalidation was performed against the default branch `main` of all 33 repositories in the organization scope.

| Control | Result |
|---|---:|
| Repositories | 33 / 33 |
| Active / archived | 26 / 7 |
| Recursive Git trees fetched | 33 / 33 |
| Truncated trees | 0 |
| Total tree entries | 43,051 |
| Existing candidate paths rechecked | 708 |
| Candidate paths unchanged | 705 |
| Candidate blobs modified | 2 |
| Candidate path absent from current main but retained as PR source | 1 |
| Candidate content reviews completed | 0 |

All 33 repository HEADs and root tree SHAs are recorded in `registry/migration-manifest.json` and the five inventory batch files. All trees returned `truncated=false`.

## Current baseline

- Central repository `main`: `68dca501df7f76696535e074c04efe53d8b54c5a`
- Journal PR base: `68dca501df7f76696535e074c04efe53d8b54c5a`
- Inventory generated: `2026-12-15`
- Candidate entries: 708
- Unique candidate blobs: 224
- Duplicate blob groups: 146
- Duplicate path occurrences: 630
- Duplicate extra copies: 484

## Candidate delta against current recursive trees

| Repository | Path | Result | Current blob SHA |
|---|---|---|---|
| `a-townchain-os-docs` | `MILESTONES.md` | MODIFIED | `40db80d136e9e5ed7d0496d908aefe08cbedd722` |
| `a-townchain-ecosystem` | `components/aurora-ai/CHANGELOG.md` | MODIFIED | `2addb00420245ee25961f41dd022b02759acb268` |
| `a-townchain-ecosystem` | `docs/reports/ENTWICKLER_TAGEBUCH_2026.md` | NOT ON MAIN — SUPPLEMENTAL PR SOURCE | PR #267 head `bca5998778bfb6bc639e37951ffbfa722f9b3aa0` |

The PR #267 yearly report is intentionally retained as a supplemental, unmerged source. It is not counted as a current-main file and must not be treated as merged project history.

The two changed blobs have been updated in the consolidated manifest and their respective inventory batches. Duplicate groups and summary counts were recomputed from the refreshed 708-entry manifest. Batch blob SHAs are rebound in the manifest.


## Batch-integrity correction

The first manifest-to-batch comparison exposed five candidate records present in the consolidated manifest but absent from the five inventory batches. These were not silently discarded: all five records were restored to their owning batches (one legacy-mirror provenance record, one Genesis Engine history log, two byte-identical ecosystem mirror records, and the supplemental PR #267 report). The manifest batch blob references were then refreshed.

A subsequent structural comparison passed: 33/33 repositories represented, 708/708 candidate tuples matched between manifest and batches, all five batch blob SHAs matched, zero truncated trees, and no duplicate candidate IDs. This validates registry/batch consistency, not candidate-discovery completeness or content suitability.

## Candidate discovery probe — blocking finding

A diagnostic basename-pattern probe was run against three complete current trees using patterns inferred from the existing classification labels. It is intentionally **not** treated as the final discovery algorithm and its results were not added to the inventory.

| Repository | Registered candidates | Broad probe matches | Difference |
|---|---:|---:|---:|
| `a-townchain-os-docs` | 116 | 341 | +225 |
| `a-townchain` | 224 | 637 | +413 |
| `atc-shivacore` | 5 | 9 | +4 |

This over-selection demonstrates that the current manifest's statement "path/name-based candidate discovery" is insufficient to reproduce the 708-entry selection. The present exclusions do not explain why many similarly named archive, wiki, legacy and module documents are omitted. These additional matches are **unclassified scope candidates**, not automatically approved journal entries.

**Blocking decision:** do not bulk-add these matches. Define and ratify exact inclusion/exclusion rules (including archive, wiki, legacy mirror, nested module, issue, release-note and supplemental-PR handling), then rerun the deterministic scanner across all 33 complete trees. G2 cannot close until the scanner reproduces an explainable candidate set and every delta is reviewed.

## Scope limitation — G2 remains OPEN

This pass verifies the current repository HEADs, recursive root trees, and all previously registered candidate paths. It does **not** yet prove that the original path/name discovery rules were rerun across all 43,051 tree entries and that no newly eligible candidate path was missed. The discovery rule implementation must be made reproducible and executed before G2 can close.

No candidate content has been reviewed for migration suitability. No migration, automatic capture, or source-repository modification was performed.

## Required next actions

1. Reproduce the path/name-based candidate discovery rules against all 33 complete recursive trees.
2. Emit a complete new candidate set and compare it with the 708 registered entries.
3. Classify any NEW or REMOVED paths and validate all blob SHA references.
4. Review the two modified documents and the supplemental PR #267 report.
5. Run the journal validator and required CI against the final PR HEAD.
6. Keep G3 migration and G4 automatic capture blocked until separate authorization.

## Decision

**G2 status: DISCOVERY RULESET BLOCKED — OPEN.** HEAD/tree evidence is refreshed and existing candidate references are reconciled. Candidate discovery completeness and content review remain outstanding.

---

> **Revalidation notice — 2026-12-15:** This report is a historical inventory snapshot generated on 2026-12-06. Its central-repository baseline (`e62731060eb784238e6a244ec0e2a866d8e1a45d`) is no longer current; `main` is now `68dca501df7f76696535e074c04efe53d8b54c5a`. The 33 repository HEADs, recursive tree SHAs and candidate blob references have not yet been re-fetched as one current G2 snapshot. Therefore the counts below remain historical observations, **not current G2 evidence**. G2 revalidation is required before content classification or any G3 migration authorization.

# KAI Developer Journal — G2 Repository Inventory

**Inventory:** `KAI-DJ-G2-2026-12-06`  
**Generated:** 2026-12-06  
**Status:** INVENTORY_CAPTURED — CONTENT CLASSIFICATION PENDING

## Scope and baseline

- Organization repositories inventoried: **33/33**
- Active repositories: **26**
- Archived repositories: **7**
- Default branch: `main` for all 33 repositories
- Recursive Git trees: **33/33 successful**, **0 truncated**, **0 failed**
- Central repository `main` baseline: `e62731060eb784238e6a244ec0e2a866d8e1a45d`
- Journal architecture PR: [#268](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/pull/268)

Each repository entry includes full HEAD SHA and recursive tree SHA. Each candidate contains Git blob SHA, path, source URL, classification and migration status in `registry/migration-manifest.json`.

## Candidate discovery

The inventory contains **708 candidate source locations**. This count includes exact duplicate copies and contextual documents; it is not the number of unique journal entries.

| Classification | Path entries |
|---|---:|
| CHANGELOG | 398 |
| SPRINT_CLOSURE | 186 |
| MILESTONE | 34 |
| ROADMAP | 32 |
| STATUS_SNAPSHOT | 31 |
| HISTORICAL_LOG | 25 |
| LEGACY_MIRROR | 1 |
| YEARLY_REPORT | 1 |
| **Total** | **708** |

- Candidate identifiers: **708 unique IDs**, **0 collisions**.

## Exact Git blob deduplication

- Unique Git blob SHAs: **224**
- Exact duplicate blob groups: **145**
- Candidate path occurrences in duplicate groups: **629**
- Extra duplicate path copies beyond one per group: **484**

A matching Git blob SHA proves byte-identical Git object content. It does not determine source authority, canonical ownership, or whether a historical copy may be removed. All locations remain registered; no canonical duplicate is selected automatically.

## Important supplemental sources

- `genesis-engine/modules/atc-genesis-engine/VISION_EVOLUTION_LOG.md` is an explicit historical archive, not an implementation-status record. It has three byte-identical copies across the current source, central mirrors and a legacy mirror; all are retained in the duplicate register.
- [PR #267](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/pull/267) contains `docs/reports/ENTWICKLER_TAGEBUCH_2026.md`. The PR is open and unmerged; the file's front matter labels it a non-normative draft report. It is inventoried as a PR-only source and is not represented as a file on `main`.

## High-volume repositories

| Repository | Lifecycle | Candidate paths | Full HEAD |
|---|---|---:|---|
| `a-townchain-ecosystem` | active | 236 | `e62731060eb784238e6a244ec0e2a866d8e1a45d` |
| `a-townchain` | active | 224 | `bd79758a6045bef09472e2dc1fce98551f15fb04` |
| `a-townchain-os-docs` | active | 116 | `35aa1492f947249ff680b4e0a42f6c1105c7467e` |
| `globus-os` | active | 14 | `b4d506cbff0c0d370fe0ef5507114b66159f175f` |
| `atc-standards` | active | 10 | `5ef28537b8d076dd9548b86ca53819d869a34d1a` |
| `aurora-ai` | active | 9 | `e05b172b9fe65a5fd7b5e27f8c77558422e67cf6` |
| `genesis-engine` | active | 9 | `3c2be8c11c00bf5b6a1a4de87760004e9c5d35ef` |
| `atc-sdk` | active | 6 | `11e18587a4c2ada631af88f99e74c7582bccb92b` |
| `atclang` | active | 5 | `516482abbfa93196ed44ed4c718d63ca43654d5f` |
| `atc-shivacore` | active | 5 | `d817de2deccb348f7f3bc82eb13ec015992aa7b8` |

## Required G2 follow-up

1. Read each candidate's actual content and classify it as journal, changelog, sprint/closure, decision, milestone, status snapshot, roadmap, duplicate copy, or out of scope.
2. Identify historical dates, author/actor, claimed status, commit/PR/issue references and exact source revision.
3. Compare exact-blob duplicates and semantically similar but non-identical copies. Do not discard either without owner/source authority review.
4. Calculate SHA-256 for content selected for migration; Git blob SHA remains a separate source identity.
5. Produce explicit IMPORT / LINK_ONLY / EXCLUDE / BLOCKED decisions with rationale.
6. Reconcile source counts against imported records with zero unexplained omissions.

## Limitations

This pass inventories documentation-like files by path and extension. It does not yet read all candidate contents, inspect all Git histories, enumerate all PR/issue timelines, or hash source payloads with SHA-256. Thus G2 is **partially complete** and G3 migration is **not authorized**.

No source repository or historical file was modified.
