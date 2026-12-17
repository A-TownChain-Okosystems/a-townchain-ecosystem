> **Status notice — 2026-12-15:** PR #268 remains OPEN / DRAFT. All 33 repository HEADs and recursive trees have been refreshed; 708 registered candidates reconcile across the manifest and five batches. G2 is BLOCKED because the candidate inclusion/exclusion rules are not reproducible: a diagnostic scan materially over-selects archive/wiki/module documents. The scope policy must be defined and ratified before a full deterministic candidate scan; content review is also outstanding. Current central `main`: `68dca501df7f76696535e074c04efe53d8b54c5a`. No historical migration or automatic event capture is authorized.

# KAI Developer Journal

**System ID:** KAI-DJ  
**Architecture status:** DECIDED — repository ratification pending  
**Storage authority:** `a-townchain-ecosystem`  
**Knowledge integration:** ATC-KMS  
**Decision:** Central storage · Historical migration · Automatic capture

## 1. Purpose

KAI Developer Journal is the canonical, evidence-oriented development history for the A-TownChain/KAI ecosystem. It records what changed, why it changed, who or what produced the event, what evidence exists, and whether the result was actually verified.

The journal is a governance and engineering record. It is not a replacement for Git history, source repositories, issues, pull requests, CI logs, test artifacts, ADRs, standards, or technical documentation.

## 2. Binding architecture decision

1. **Central storage:** canonical journal records are stored in this repository under `docs/development-journal/`.
2. **Historical migration:** existing development histories are migrated as traceable records. Source files and original Git history are retained; migration is additive and non-destructive.
3. **Automatic capture:** supported GitHub events and verification evidence are captured automatically after the event transport and least-privilege credentials pass their own security gate.
4. **ATC-KMS integration:** KAI-DJ is a bounded journal domain integrated with ATC-KMS. It does not create a second registry, identity system, or knowledge-management platform.
5. **Source authority:** the originating repository, commit, PR, issue, workflow run, or artifact remains the authoritative source for the underlying event or result.

## 3. Canonical directory

```text
docs/development-journal/
├── README.md
├── ARCHITECTURE.md
├── GOVERNANCE.md
├── MIGRATION_PLAN.md
├── DECISION-001.md
├── schemas/
│   └── journal-entry.schema.json
├── registry/
│   ├── repositories.yaml
│   └── migration-manifest.yaml
├── records/
│   ├── events/YYYY/MM/
│   ├── decisions/
│   ├── defects/
│   └── verification/
├── reports/
│   ├── daily/
│   ├── weekly/
│   ├── monthly/
│   └── annual/
└── evidence/
    └── migration/
```

The registry and records are canonical inputs. Reports are generated views and MUST NOT become a second source of truth.

## 4. Record classes

| Class | Purpose | Authority |
|---|---|---|
| Event | Commit, PR, issue, release, workflow or material change | Original GitHub object |
| Decision | Accepted/rejected architecture or governance decision | Approved ADR / decision record |
| Defect | Root cause, impact, fix and regression coverage | Issue + source change + tests |
| Verification | Exact CI/test evidence and its freshness | Workflow run, job, step, artifact |
| Migration | Imported historical record with provenance and hash | Original source + migration manifest |
| Report | Daily/weekly/monthly/annual synthesis | Derived from canonical records |

## 5. Status semantics

The journal distinguishes activity from proof:

- `RECORDED`: source event captured.
- `IMPLEMENTED`: source change exists; no test claim implied.
- `TESTED`: named tests executed with result evidence.
- `CI_VERIFIED`: CI evidence is bound to the exact commit.
- `E2E_VERIFIED`: end-to-end acceptance evidence exists.
- `VERIFIED`: all explicitly declared acceptance criteria have current evidence and authorized review.
- `RESIDUAL`, `BLOCKED`, `SUPERSEDED`, `HISTORICAL`: non-success or lifecycle states.

A green workflow alone MUST NOT imply system integration or `VERIFIED`. Missing evidence remains missing; the journal never upgrades status by inference.

## 6. Relationship to existing systems

- `atc-standards` remains the normative standards SSOT.
- Component repositories remain implementation SSOTs.
- `a-townchain-ecosystem` hosts central integration, governance evidence and this journal.
- ATC-KMS remains the central knowledge index and retrieval model.
- `CHANGELOG.md` remains a release-oriented summary, not a daily event stream.
- PR #267 (`docs/reports/ENTWICKLER_TAGEBUCH_2026.md`) is an annual historical report in draft review, not the operational journal. It is retained as a migration source and is not modified by this architecture change.

## 7. Rollout gates

- **G0 — HEAD baseline:** exact main SHA and existing systems inventoried.
- **G1 — Architecture:** this decision, data model, ownership and boundaries reviewed.
- **G2 — Source inventory:** all in-scope repositories and history sources classified with exact refs and hashes.
- **G3 — Migration:** historical records imported, deduplicated and reconciled; originals preserved.
- **G4 — Automation:** event transport, permissions, idempotency, retries and audit trail implemented.
- **G5 — Validation:** schema, migration, event replay, evidence freshness and no-loss tests pass.
- **G6 — Acceptance:** owner review, current-SHA CI evidence and explicit acceptance.

This PR establishes G1. It does not claim G2–G6 complete.


## G2 — Repository inventory

The current SHA-bound inventory is maintained in the registry:

- [G2 inventory report](G2-INVENTORY-REPORT.md)
- [Consolidated migration manifest](registry/migration-manifest.json)
- [Repository inventory batch 01](registry/inventory-batch-01.json)
- [Repository inventory batch 02](registry/inventory-batch-02.json)
- [Repository inventory batch 03](registry/inventory-batch-03.json)
- [Repository inventory batch 04](registry/inventory-batch-04.json)
- [Repository inventory batch 05](registry/inventory-batch-05.json)

The manifest currently records 33 repositories and 708 candidate source locations with unique candidate IDs, full repository HEAD SHAs, tree SHAs and Git blob SHAs. Exact duplicate blob groups are recorded without deleting or selecting a canonical copy. Candidate discovery is path-based; content-level classification and SHA-256 payload hashing remain required before migration. G3 is not authorized by inventory completion alone.
