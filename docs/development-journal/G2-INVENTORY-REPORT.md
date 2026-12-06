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

Every repository entry includes its full HEAD SHA and recursive tree SHA. Every candidate file includes its Git blob SHA, path, source URL, classification and migration status in `registry/migration-manifest.json`.

## Candidate discovery

The discovery pass found **703 candidate file paths**. These are not 703 confirmed journal entries; filename/path matching is only the first stage.

| Classification | Path entries |
|---|---:|
| CHANGELOG | 398 |
| SPRINT_CLOSURE | 186 |
| MILESTONE | 34 |
| ROADMAP | 32 |
| STATUS_SNAPSHOT | 31 |
| HISTORICAL_LOG | 22 |
| **Total** | **703** |

## Exact Git blob deduplication

- Unique Git blob SHAs: **222**
- Exact duplicate blob groups: **144**
- Candidate path occurrences within duplicate groups: **625**
- Extra duplicate path copies beyond one per group: **481**

Identical Git blob SHA means byte-identical Git blob content. It does **not** by itself prove that two paths have the same historical authority or should be deleted. All duplicate locations are retained in the manifest; no canonical source has been selected automatically.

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
4. Calculate SHA-256 for content actually selected for migration; Git blob SHA is retained as a separate source identity.
5. Produce explicit IMPORT / LINK_ONLY / EXCLUDE / BLOCKED decisions with rationale.
6. Reconcile source counts against imported records with zero unexplained omissions.

## Limitations

This pass inventories documentation-like files by path and extension. It does not yet read all 703 candidate contents, inspect all Git histories, enumerate all PR/issue timelines, or hash source payloads with SHA-256. Therefore G2 is **partially complete** and G3 migration is **not authorized**.

No source repository or historical file was modified.
