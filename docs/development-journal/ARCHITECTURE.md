# KAI Developer Journal — Architecture

## 1. System boundary

KAI-DJ is the centralized engineering-history domain in `a-townchain-ecosystem`, integrated with ATC-KMS. It is not a new implementation runtime and does not move source-code ownership into the ecosystem repository.

### Authority boundaries

| Concern | System of record |
|---|---|
| Source code and commit history | Owning implementation repository |
| Normative standards and IDs | `atc-standards` |
| PRs, issues, reviews and labels | GitHub source repository |
| CI runs, jobs, steps and artifacts | GitHub Actions source repository |
| Canonical journal event and migration records | `a-townchain-ecosystem/docs/development-journal/` |
| Knowledge discovery and cross-domain indexing | ATC-KMS |
| Release notes | Owning repository CHANGELOG |

No component may silently promote a summary, generated index, or copied source into a higher authority than its origin.

## 2. Logical architecture

```mermaid
flowchart TD
    A[Source repositories: 33-repo inventory] --> B[GitHub events and historical sources]
    B --> C[Event normalization and provenance validation]
    C --> D[Idempotency and duplicate/conflict detection]
    D --> E[Canonical KAI-DJ records]
    E --> F[ATC-KMS index and retrieval]
    E --> G[Daily / weekly / monthly / annual reports]
    H[Actions runs, jobs, steps, artifacts] --> C
    I[Historical changelogs, diaries, sprint logs] --> J[Migration adapter]
    J --> D
```

## 3. Event capture contract

The target capture set is:

- `push`: repository, ref, before/after SHA, compare URL, commit SHAs.
- `pull_request`: immutable PR number, action, base/head SHA, draft/merge state, changed-file reference.
- `issues`: issue number, action, labels and state transitions.
- `issue_comment` and `pull_request_review`: review/comment metadata and source URL; content capture is subject to privacy and retention policy.
- `release`: tag, release ID, draft/prerelease/published state.
- `workflow_run` / `check_run`: run ID, head SHA, conclusion, run URL, job/step evidence and artifact digests when available.

The event envelope MUST contain a stable source identity, event type, source repository, source URL, occurrence timestamp, ingestion timestamp and source revision where applicable. Event delivery is at-least-once; consumers MUST be idempotent.

## 4. Cross-repository transport

A central workflow does not automatically receive push, issue or workflow events from other repositories. The production design therefore requires an organization-authorized event transport, not an assumption that the central repository's default `GITHUB_TOKEN` can read every repository.

Preferred target: a narrowly scoped GitHub App installed on the explicitly approved repository set. It forwards signed event envelopes to the central ingestion endpoint or dispatch workflow. The implementation choice (webhook receiver versus source-side dispatch) is an G4 design gate and MUST be validated against available hosting, GitHub App permissions, event delivery guarantees and operational cost before rollout.

Minimum permissions are read-only for source metadata, contents, pull requests, issues and Actions evidence, plus write access only to the central journal repository. No personal access token or private key may be committed. Credentials are stored as protected GitHub App secrets and rotated under the security policy.

Until the transport is provisioned and tested, automatic cross-repository capture is **PLANNED**, not active.

## 5. Canonical record model

Each journal record has:

- immutable `journal_id` derived from source identity;
- `event_type`, `occurred_at`, `recorded_at`;
- `repository` identity and default-branch context;
- `source` kind, immutable source ID, URL and source SHA/ref;
- `actor` when supplied by GitHub;
- factual `summary` and optional structured details;
- lifecycle / verification status;
- evidence references and optional SHA-256 digests;
- migration provenance where imported.

The JSON Schema in `schemas/journal-entry.schema.json` is the structural contract. Additional semantic validation MUST check source URL/repository consistency, SHA formats, immutable IDs, timestamps, evidence completeness and allowed status transitions.

## 6. Evidence model

For CI and test claims, capture the strongest available identifiers:

1. repository full name;
2. full commit SHA (not a short SHA);
3. workflow run ID and URL;
4. job ID/name;
5. step name and exit result;
6. artifact name, immutable artifact ID and SHA-256 when retained;
7. test command, scope and outcome.

A journal entry may say `CI_VERIFIED` only when the successful run's head SHA equals the recorded source SHA. A run against an older or different SHA is historical evidence and MUST be labelled `HISTORICAL` or `RESIDUAL`, not current verification.

## 7. Idempotency, ordering and conflicts

- The source event identity is the deduplication key; replay MUST NOT create a second canonical record.
- Event timestamps and ingestion timestamps are separate fields.
- Late and out-of-order events are retained and linked; they are not discarded.
- Corrections append a superseding record and preserve the original.
- Conflicting sources are recorded with both provenance chains and an unresolved/resolved state.
- Generated reports are reproducible from a declared source range and journal revision.

## 8. ATC-KMS integration

KAI-DJ owns its domain schema and canonical journal records. ATC-KMS indexes journal IDs, categories, links and source metadata for retrieval. The KMS indexer MUST NOT rewrite or delete canonical KAI-DJ records.

The current `tools/knowledge_indexer.py` is not approved as the journal migration engine: it limits GitHub pagination, rebuilds only a bounded recent window, deletes all generated KMS JSON records before writing replacements, and does not preserve a complete event ledger. Its current behavior and the more permissive wording in `docs/knowledge-system/INDEXER.md` require a separate reconciliation before reuse.

## 9. Availability and failure handling

- Failed ingestion is retried with bounded exponential backoff and recorded dead-letter metadata.
- Event payloads are validated before persistence.
- Partial ingestion is visible as a gap; it is never reported as complete.
- Daily reports disclose missing repositories, missing event windows and unresolved ingestion failures.
- Backfills use immutable cursors and bounded batches; each batch is resumable and hash-verifiable.
