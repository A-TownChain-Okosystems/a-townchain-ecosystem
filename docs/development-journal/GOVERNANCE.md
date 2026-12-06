# KAI Developer Journal — Governance

## 1. Authority and ownership

The KAI Developer Journal is a central governance record maintained in `a-townchain-ecosystem`. The repository owner is accountable for policy, schema changes, migration acceptance and release of the journal capability. Component owners remain accountable for the accuracy of source events and technical claims in their repositories.

The policy direction has been accepted by the requesting owner. This document becomes repository-enforceable only after reviewed merge.

## 2. Non-destructive migration

Migration means centralizing a traceable copy/representation of historical information. It does not mean deleting, rewriting, renaming or force-pushing the source history.

For each migrated source, retain:

- original repository and path;
- original branch/ref and commit SHA;
- source blob SHA when a Git blob exists;
- source URL;
- source type and original date range;
- migration timestamp and tool/version;
- content hash (SHA-256) of the imported payload;
- classification and migration result;
- duplicate/conflict links and reviewer decision.

Original files remain in their owning repository or Git history unless a separate, explicit cleanup decision is approved after successful migration and retention review.

## 3. Evidence and status integrity

- A commit proves that a change was recorded, not that it works.
- A merged PR proves merge state, not runtime correctness.
- A passing CI run proves only the checks actually executed at the exact tested SHA.
- `VERIFIED` requires explicit acceptance criteria, current evidence for every criterion and authorized review.
- Unknown or missing data is represented as unknown; automation must not infer completion.
- Evidence URLs and IDs are immutable references; retained artifacts are content-hashed where possible.

## 4. Append-only lifecycle

Canonical entries are append-oriented. Corrections, reclassifications and changed conclusions create a new version or superseding entry linked to the prior record. Historical source payloads are not silently replaced.

Allowed lifecycle states are defined by the schema. A state transition must preserve the previous state, timestamp, actor/process and reason.

## 5. Privacy and security

Capture only information necessary for engineering traceability. Do not copy secrets, access tokens, private keys, credentials, personal contact data, or sensitive issue/comment content into journal records. For comments and reviews, store metadata and a source link by default; content ingestion requires a separate approved retention and privacy rule.

Use least-privilege GitHub App permissions. Credentials are never stored in repository files or journal records. Access to the journal repository follows the repository's existing access and review controls.

## 6. Automation controls

Automation MUST:

- validate the event envelope and journal schema;
- use deterministic IDs and idempotent upserts;
- preserve source SHA and timestamps;
- retain raw event provenance or a verifiable payload digest;
- retry transient failures and expose permanent failures;
- avoid overwriting hand-authored records;
- produce machine-readable ingestion and reconciliation reports.

Automation MUST NOT:

- infer tests or acceptance from commit/PR metadata;
- upgrade verification states without exact-SHA evidence;
- delete historical records during re-indexing;
- silently resolve conflicting source records;
- create a report that claims complete coverage when any repository or event window is missing.

## 7. Change control

Changes to the journal schema, event contract, retention, permissions, migration rules or status semantics require a reviewed PR. Breaking schema changes require a version increment and a migration plan. Normative standards remain governed by `atc-standards`; this journal does not supersede them.

## 8. Audit metrics

The operating dashboard MUST report:

- repository coverage and last successful event timestamp;
- event ingestion success/failure and retry/dead-letter counts;
- duplicate and conflict counts;
- migration coverage by source type and repository;
- records with missing or stale evidence;
- percentage of verification claims bound to exact full SHA;
- unresolved migration and reconciliation findings.
