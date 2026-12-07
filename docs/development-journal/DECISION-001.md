# KAI Developer Journal — DECISION-001

**Decision ID:** KAI-DJ-DEC-001  
**Title:** Central storage, historical migration and automatic capture  
**Status:** ACCEPTED BY REQUESTING OWNER — repository ratification pending  
**Decision date:** 2026-12-06  
**Scope:** A-TownChain / KAI development-history system

## Decision

The KAI Developer Journal SHALL use:

1. **Central storage** in `A-TownChain-Okosystems/a-townchain-ecosystem`, under `docs/development-journal/`.
2. **Historical migration** of existing journals, daily reports, changelogs, sprint registers, engineering logs and verifiable development evidence into canonical journal records.
3. **Automatic capture** of supported GitHub engineering events and exact-SHA verification evidence after the event transport and credential model are approved and validated.

The journal SHALL integrate with ATC-KMS as a bounded domain. It SHALL NOT create a parallel knowledge registry or replace implementation repositories, `atc-standards`, Git history, PRs, issues, Actions evidence, ADRs or CHANGELOGs.

## Rationale

The organization already has distributed historical material and an active central knowledge system. A second standalone journal system would duplicate identity, indexing and retention concerns. Centralized records improve cross-repository chronology and auditability, while source links and hashes preserve original authority.

Automatic capture reduces manual reporting gaps, but cross-repository event delivery requires explicit authorization and a least-privilege transport. The existing KMS indexer is not safe to reuse unchanged as a historical migration engine because its current implementation is bounded and deletes/rebuilds generated records.

## Consequences

- Central journal records become the canonical consolidated development-history representation after migration acceptance.
- Source repositories retain their original files and history.
- Reports are derived views, not independent ledgers.
- The migration and automation rollouts are gated; this decision does not claim either is operational.
- Existing PR #267 remains an independently reviewed annual report and is a migration input, not a substitute for event capture.

## Alternatives considered

| Alternative | Result | Reason |
|---|---|---|
| 33 independent daily journals | Rejected | Fragmented discovery and duplicate operating rules |
| New separate journal platform | Rejected | Duplicates ATC-KMS and central governance |
| Central journal without migration | Rejected | Leaves historical development context fragmented |
| Manual-only reporting | Rejected | Incomplete, delayed and non-reproducible event capture |
| Central KAI-DJ integrated with ATC-KMS | Selected | Single central history, preserved source provenance and automated ingestion path |

## Approval and supersession

This decision is proposed for review in the pull request that introduces it. It becomes binding only after the required owner approval and merge. Any change to storage authority, migration semantics or capture mode requires a superseding decision record.
