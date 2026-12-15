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
