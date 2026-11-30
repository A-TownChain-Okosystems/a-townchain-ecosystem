---
document:
  id: KAI-ARCH-SOLL-IST-TRACEABILITY-001
  title: "KAI Architecture — Soll-Ist Traceability Matrix"
  version: "0.1.0"
  status: "DRAFT"
  normative: false
  authority: "a-townchain-ecosystem — architecture mapping and evidence aggregation only"
  baseline_date: "2026-11-30"
  transformation_plan: "KAI-ECOSYSTEM-TRANSFORMATION-001"
---

# KAI Architecture — Soll-Ist Traceability Matrix

> **DRAFT / NON-NORMATIVE / NOT VERIFIED.** This is a transformation traceability artifact, not a normative registry and not a substitute for the canonical component/function catalog, standards registry, repository registry, dependency registry or interface registry. It maps requirements and architecture claims to their current authorities and evidence. It does not create dependencies or change ownership.

## 1. Status semantics

| Dimension | Values | Meaning |
|---|---|---|
| Mapping status | MAPPED / UNRESOLVED / EXCLUDED | Whether the target requirement has an attributable source mapping |
| Implementation status | IMPLEMENTED / RESIDUAL / BLOCKED / NOT_ASSESSED / NOT_APPLICABLE | Whether implementation evidence exists; NOT_ASSESSED is not a maturity claim |
| Verification status | NOT_VERIFIED / VERIFIED / NOT_APPLICABLE | Whether the requirement has passed its own exact-SHA acceptance criteria |
| Authority state | APPROVED / BINDING_DECISION / DRAFT / PENDING / PROPOSED / INFORMATIONAL | Lifecycle state of the source, not implementation maturity |

A source document being APPROVED does not make its implementation ACTIVE or VERIFIED. A mapped source does not prove a runtime dependency. CI success does not prove end-to-end conformance.

## 2. Baseline traceability records

| Requirement ID | Soll / target requirement | Authority and exact source | Current Ist / evidence | Mapping | Implementation | Verification | Gap / required action |
|---|---|---|---|---|---|---|---|
| KAI-REQ-001 | KAI/KAI-OS is the umbrella architecture identity, not a separate OS, product or implementation repository. | `atc-standards/standards/architecture/ATC-ARCH-001.md` v1.0.0, blob `62f2fd44fc0db115ba30f5bc9f216b7c0a36d276`, §1 | The approved standard explicitly defines KAI-OS as the overarching architecture and excludes a separate OS/repository/product. | MAPPED | NOT_APPLICABLE | NOT_APPLICABLE | Reconcile legacy component names in §§2–4 without changing the umbrella definition. |
| KAI-REQ-002 | Seven product/technology pillars are represented as independent product domains with explicit interfaces and no implied universal runtime order. | SCR-0141 §3, blob `4bf7367375d2f4d2cf27674af4200e9e3b34a6df`; ATC-7 review blob `4cb72aab8543d1214bb320852d2e71d8ee806783` | Seven-pillar constraint is recorded in a PENDING SCR and a DRAFT/RESIDUAL architecture review; it is not an approved amendment to AD-026 or ATC-ARCH-001. | UNRESOLVED | NOT_ASSESSED | NOT_VERIFIED | Owner must decide the normative relationship to AD-026 and ATC-ARCH-001. |
| KAI-REQ-003 | Existing AD-026 sequential build/gate hierarchy remains represented accurately until formally scoped or revised. | `a-townchain-os-docs/docs/DECISIONS_REGISTER.md`, blob `b36a41125c1940203236d7d7e4bbaffeaf5798f5`, AD-026 | Binding sequence: ATCLang → ShivaCore → Aurora → A-TownChain → GlobusOS → services → Genesis → a-townchain-os; each layer waits for prior gate. | MAPPED | NOT_APPLICABLE | NOT_APPLICABLE | Owner decision required before changing its scope or normative effect. |
| KAI-REQ-004 | Ecosystem responsibility-domain model L0–L7 + X is preserved as an existing architecture source, not confused with AD-026 build order. | `a-townchain-ecosystem/ARCHITECTURE.md`, blob `ea3a93cdb6f66eb33caf8fd7715e184fd524b27e` | File labels itself ACTIVE master architecture and says L0–L7 are responsibility domains, X is cross-layer, and ordering is conceptual. | MAPPED | NOT_ASSESSED | NOT_VERIFIED | Establish formal authority and its relation to approved standards/AD-026. |
| KAI-REQ-005 | Existing planning target L0–L9 + X0–X36 is reconciled, including treatment of L10 and existing X identifiers. | `ATC-ECOSYSTEM-TARGET-STATE-001.md`, blob `251e2d0cb1063f9f4f84694dca1a47f42323162a` | DRAFT/NOT VERIFIED. Explicitly states registry still declares L0–L10 + X1–X8 and no registry migration or normative approval has occurred. | MAPPED | RESIDUAL | NOT_VERIFIED | Build clause-level crosswalk and Owner-reviewed disposition for every L/X identifier. |
| KAI-REQ-006 | Existing detailed L0–L10 + X1–X8 draft model and mapping remain traceable until superseded by governed migration. | `ATC-ECOSYSTEM-LAYER-ARCHITECTURE-001.md`, blob `0c9c4e2d811125131011c1bec68aae744f620b0a`; layer registry blob `045a45098f51408b6fb99e75639afc997d733eb0`; mapping blob `3f58d6a9b0e3ed794e75bd84b2f08d6028363693` | Detailed architecture, layer registry and mapping are DRAFT/owner review pending. | MAPPED | RESIDUAL | NOT_VERIFIED | Compare all component mappings with current canonical source and approved repository registry. |
| KAI-REQ-007 | Repository type, lifecycle, canonical ownership and normative layer classification remain governed by ATC-STD-202 and its registry. | `ATC-STD-202.md` v1.2.0, blob `3e3cdd80109d9508cf7a8791f813965454c74972`; `registry/repositories.yaml`, blob `81cb6898001804d9a1c774e302cf39248d7860fc` | ATC-STD-202 is APPROVED and references AD-026. The registry's separate `layer_taxonomy_draft` is explicitly DRAFT; registry header reports 33 records, while ATC-STD-202 scopes its classification table to 26 active repos. | MAPPED | RESIDUAL | NOT_VERIFIED | Reconcile total records versus active/frozen/archived scope; do not promote draft taxonomy. |
| KAI-REQ-008 | Every actual repository dependency is declared in the canonical dependency registry and conforms to ATC-STD-204. | `ATC-STD-204.md` v1.0.0, blob `912d80e3957213f9f6b930b188cd558e62f3a658`; `registry/dependencies.yaml`, blob `428e239ccba3e62a2f869c3eb8761ece61603cfa` | The current dependency registry declares repository edges; it does not declare an `atc-vm` repository edge. | MAPPED | RESIDUAL | NOT_VERIFIED | Verify every edge against current manifests and registered interfaces; no edge changes without SCR/Owner approval. |
| KAI-REQ-009 | Every repository dependency uses a registered interface with version and test contract. | `registry/interfaces.yaml`, blob `fa9c4dcd91389c7a7bffeb161d5704d232ed70c0`; ATC-STD-204 §3 | IFC-0001..IFC-0010 currently carry `seed` status. IFC-0008 lists a-townchain-os as a GlobusOS consumer but the dependency registry lacks a matching GlobusOS → a-townchain-os edge. IFC-0009 has no consumers. | MAPPED | RESIDUAL | NOT_VERIFIED | Reconcile IFC-0008 and verify test-suite existence/results; do not infer integration from a seed interface. |
| KAI-REQ-010 | Exactly one active ShivaCore kernel implementation exists at the canonical kernel source path. | `globus-os/ARCHITECTURE.md`, blob `b6209a535e9ba1def76ba102097854b3b3c46427`; `atc-shivacore/README.md`, blob `61bef10493254d9c851f6d2afee33ab701b217fa` | Both sources state the active kernel implementation is `globus-os/modules/atc-shivacore/kernel/`; atc-shivacore is supporting contract/specification and audit material, not a second active kernel implementation. | MAPPED | NOT_ASSESSED | NOT_VERIFIED | Complete exact path/symbol/blob inventory and bind kernel CI evidence to the live GlobusOS SHA. |
| KAI-REQ-011 | Kernel contract/specification ownership is distinguished from active kernel implementation ownership. | `registry/repositories.yaml` blob `81cb6898001804d9a1c774e302cf39248d7860fc`; atc-shivacore README blob `61bef10493254d9c851f6d2afee33ab701b217fa` | Generic `kernel` capability points to atc-shivacore while its README states the implementation SSOT is in GlobusOS. | UNRESOLVED | RESIDUAL | NOT_VERIFIED | Define non-overlapping capability semantics (contract/spec versus runtime implementation) through the proper governance path. |
| KAI-REQ-012 | ATC-VM runtime implementation is unique and remains at `a-townchain/components/vm`; specification/support role is distinct. | `registry/repositories.yaml` blob `81cb6898001804d9a1c774e302cf39248d7860fc`; SCR-0131 blob `cdf2ffb297357e1d3e14f733ccba82c779154020`; current a-townchain main tree | Registry identifies `vm_runtime` at a-townchain and `vm_specification` at atc-vm. IFC-0009 has no consumers; no atc-vm repo edge is declared. | MAPPED | RESIDUAL | NOT_VERIFIED | Reconcile the semantic scope of atc-vm and the exact monorepo VM artifact/contract; SCR-0131 remains PROPOSED. |
| KAI-REQ-013 | Consensus implementation has one canonical implementation path; specification/governance support is separate. | `registry/repositories.yaml` blob `81cb6898001804d9a1c774e302cf39248d7860fc`; SCR-0131 blob `cdf2ffb297357e1d3e14f733ccba82c779154020` | Registry maps consensus implementation to a-townchain and consensus_algorithm to atc-algorithm, but SCR-0131 records unresolved specification/governance semantics. | UNRESOLVED | RESIDUAL | NOT_VERIFIED | Owner decision and consumer impact review required before capability renaming or registry edits. |
| KAI-REQ-014 | Desktop architecture constraints and user-facing layer boundaries are included in the KAI transformation. | ATC-ARCH-002 v1.0.0, blob `e3e7f94846c92b47442464f38e0615d763496813`; approval blob `ec5335ce05c1cc4dc678af4da0a50ecca6fc1c52` | Normative approval is confirmed. Approval record says ACTIVE is not declared and implementation evidence remains incomplete (7/32 covered, 13 partial, 12 not covered). | MAPPED | RESIDUAL | NOT_VERIFIED | Add ATC-ARCH-002 to the affected-source and requirement-level impact matrix; preserve its approval. |
| KAI-REQ-015 | Language/protocol-layer taxonomy is not confused with ecosystem responsibility/build layers. | ATC-STD-100 v2.0.0, blob `b3cb0b5d9c26a96f11446c44d13a6e517a6e32ff` | ATC-STD-100 explicitly says its language-layer mapping is distinct from AD-026 ecosystem layers. | MAPPED | NOT_APPLICABLE | NOT_APPLICABLE | Pin exact blob and clause in the next source-evidence pass; include it in the final crosswalk. |
| KAI-REQ-016 | Derived dependency graph is refreshed from current canonical registries before being used as evidence. | `ATC-DEPENDENCY-GRAPH-001.json`, blob `6b7e988bec8b0be26fd6bde581db05f6e437f764` | Snapshot is generated 2026-10-12 and pins atc-standards main `dc0ff69d8f1abb4bc4ba7a409d5bad20cf5e8f41`, not current main `5ef28537b8d076dd9548b86ca53819d869a34d1a`. | MAPPED | RESIDUAL | NOT_VERIFIED | Regenerate only as a derived projection after registry consistency review; do not edit the SSOT from this projection. |
| KAI-REQ-017 | SCR-0141 remains a proposal until Owner decision and required reviews are recorded. | SCR-0141 blob `4bf7367375d2f4d2cf27674af4200e9e3b34a6df`; PR #119 merge record | PR #119 is merged, but SCR-0141 still says PENDING and its identifier is provisional. It lists ATC-STD-000 v1.3.0 while current main is v1.3.1. | MAPPED | BLOCKED | NOT_VERIFIED | Owner validates SCR ID and decision; refresh its source register and add ATC-ARCH-002 before formal review. |
| KAI-REQ-018 | All normative impact sources, including approved desktop architecture, are represented in the change impact register. | ATC-ARCH-002 v1.0.0 approval record; SCR-0141 source register | ATC-ARCH-002 is approved but absent from SCR-0141's initial affected-source list. | UNRESOLVED | RESIDUAL | NOT_VERIFIED | Add the standard to impact analysis through the proper SCR/review process; do not amend it directly. |
| KAI-REQ-019 | Existing architecture PRs are reconciled on current base revisions before consolidation. | PR #184, #236, #240, #257, #138 and #261 live metadata on 2026-11-30 | #184/#236/#240 are open drafts on older base SHAs; #257 is open and ready for review; #138 is an open draft SCR-0145; #261 is open draft. | MAPPED | RESIDUAL | NOT_VERIFIED | Three-way compare stale-base PRs against current main and reuse work without duplicate documents. |
| KAI-REQ-020 | Every target requirement is bound to exact source, implementation path, tests and exact-SHA evidence before VERIFIED. | Transformation evidence contract; current core repository HEAD snapshot | Eight core implementation/control repositories plus a-townchain-os-docs have live main SHAs captured; full 26-active-repository and symbol-level census is incomplete. | MAPPED | RESIDUAL | NOT_VERIFIED | Continue WP-00B source census and bind path/symbol/blob SHA plus workflow run/job/step/artifact SHA-256. |
| KAI-REQ-021 | PR #261 must pass required checks on its final exact HEAD before readiness or merge. | PR #261 check-runs for head `54e45e5fe57101bd6fbf1030dbb2894bdf7090c1` | GitHub reports 37 total check runs; returned results include at least 13 failures, 14 successes, one neutral, one skipped and one in progress. Job logs were not available in this audit, so failure causes are not attributed. | MAPPED | BLOCKED | NOT_VERIFIED | Inspect failed jobs and rerun required checks on the final updated head; keep PR Draft. |



| KAI-REQ-022 | Language architecture layers are kept distinct from ecosystem build and responsibility layers, and references to AD-026 use the same defined scope. | ATC-STD-100 v2.0.0, blob `b3cb0b5d9c26a96f11446c44d13a6e517a6e32ff`, §§1/7 | ATC-STD-100 defines language layers L0–L8 and explicitly says they are distinct from ecosystem layers, but its migration note refers to AD-026 as L0–L12 while the live AD-026 decision register specifies L0–L7. | UNRESOLVED | NOT_APPLICABLE | NOT_VERIFIED | Reconcile the L0–L12 reference against the exact current AD-026 scope; do not silently assume it is a typo or extend AD-026. |
| KAI-REQ-023 | Product naming for Aurora remains consistent across normative architecture and current product identity. | ATC-ARCH-001 v1.0.0, blob `62f2fd44fc0db115ba30f5bc9f216b7c0a36d276`; current product architecture/SCR-0141 | ATC-ARCH-001 names the AI component “Aurora OS”; current project product identity is Aurora-AI/Aurora AI. | UNRESOLVED | NOT_APPLICABLE | NOT_VERIFIED | Resolve the normative name and scope through an approved terminology change; do not treat “Aurora OS” as a second OS. |
| KAI-REQ-024 | ATC-VM and consensus implementation ownership is anchored to the canonical monorepo paths, not legacy repository names. | `a-townchain/components/vm/Cargo.toml`, blob `3bc54580a25d6295922d453d6426cdace0742fe8`; `a-townchain/components/algorithm/Cargo.toml`, blob `d5c4a423a461a86bf01026621bb8a462eefc18e2`; registry blob `81cb6898001804d9a1c774e302cf39248d7860fc` | Both canonical component manifests are present in the A-TownChain monorepo. Registry separately records VM runtime and VM specification, and consensus implementation and consensus_algorithm capabilities. | MAPPED | NOT_ASSESSED | NOT_VERIFIED | Complete source/symbol and spec-to-implementation conformance audit; preserve SCR-0131's pending/proposed status. |

## 3. Coverage summary

| Category | Current result |
|---|---|
| Requirements recorded | 24 |
| Fully source-mapped | Partial; source mappings exist for most records |
| Unresolved authority semantics | AD-026 scope, seven-pillar relationship, ATC-ARCH-001 component scope, kernel capability semantics, consensus spec semantics |
| Registry consistency residuals | IFC-0008 consumer/edge mismatch; IFC-0009 no consumers; seed interface status |
| Stale derived evidence | October 12 dependency graph; SCR-0141 ATC-STD-000 version |
| Approved but implementation-incomplete architecture | ATC-ARCH-002 desktop layer |
| Full organization-wide source census | Not complete |
| Requirements VERIFIED | 0 asserted by this matrix |

## 4. Rules for updating this matrix

1. Preserve requirement IDs; do not recycle IDs.
2. Update only from current default-branch source revisions or reviewed PR-head sources explicitly labeled as proposals.
3. Record both commit SHA and file blob SHA. A blob SHA alone does not identify the source branch state.
4. Never infer implementation maturity from a normative document, catalog record, README, repository existence or workflow badge.
5. For code-level requirements, add canonical path, symbol/entrypoint, source-file SHA-256, test identifier, workflow run/job/step, exit code/log and artifact SHA-256.
6. If a source is stale, conflicting or unapproved, retain RESIDUAL/UNRESOLVED/BLOCKED; do not select a convenient interpretation.
7. Registry, standard, validator, CI and generated-view changes require their own approved change path and exact-SHA verification.

## 5. Current disposition

**DRAFT / NON-NORMATIVE / NOT VERIFIED.** This matrix is the initial WP-01 baseline. It is not complete enough to authorize normative migration, repository restructuring or implementation changes.
