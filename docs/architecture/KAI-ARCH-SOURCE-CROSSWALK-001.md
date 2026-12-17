---
document:
  id: KAI-ARCH-SOURCE-CROSSWALK-001
  title: "KAI Architecture — Normative Source, Taxonomy and Ownership Crosswalk"
  version: "0.1.0"
  status: "DRAFT"
  normative: false
  authority: "Architecture transformation work package; normative authority remains in atc-standards and approved decision records"
  baseline:
    ecosystem_main: "efafee46e03a58b64d4a7c64d9290f3ab206354b"
    ecosystem_transformation_head: "b031fbb23fb89eee4121b9e064621aa07eff4c42"
    standards_main: "5ef28537b8d076dd9548b86ca53819d869a34d1a"
    decision_register_blob: "b36a41125c1940203236d7d7e4bbaffeaf5798f5"
  date: "2026-11-30"
  related:
    - "KAI-ECOSYSTEM-TRANSFORMATION-001"
    - "KAI-ARCH-SOLL-IST-TRACEABILITY-001"
    - "SCR-0141"
    - "AD-026"
    - "ATC-ARCH-001"
    - "ATC-ARCH-002"
    - "ATC-STD-000"
    - "ATC-STD-100"
    - "ATC-STD-202"
    - "ATC-STD-204"
---

# KAI Architecture — Normative Source, Taxonomy and Ownership Crosswalk

> **DRAFT / NON-NORMATIVE / NOT VERIFIED.** This is a source reconciliation and migration design artifact. It does not silently amend an approved standard, an Owner decision, a repository registry or an interface contract. The Owner has authorized the broad KAI architecture transformation, including necessary standards and governance changes; each normative change must still be represented in the correct SSOT, versioned, reviewed and approved under the currently applicable governance process.

## 1. Purpose and decision outcome

This crosswalk establishes the source-of-truth relationships required before normative migration. It replaces the ambiguous practice of using one numeric "layer" label for unrelated concepts.

**Architecture recommendation:** do not introduce a fourth numbered L0–L9 hierarchy. The target model should use independent taxonomies and typed mappings:

1. Product / technology pillar.
2. System responsibility domain.
3. Language / technology layer.
4. Repository identity, classification and ownership.
5. Actual dependency and runtime-flow graph.
6. Cross-cutting control plane.

A mapping between these dimensions may be one-to-many or many-to-many. It must not manufacture a dependency, transfer ownership or alter a build gate.

## 2. Source baseline and exact provenance

All source refs below are the audited main-branch baseline at the recorded commit, unless explicitly identified as an ecosystem file. Blob SHA identifies file content; the commit SHA identifies the repository snapshot.

| Source | Version / state | Repository path | Blob SHA | Authority and scope |
|---|---|---|---|---|
| AD-026 | RESOLVED / binding decision | a-townchain-os-docs/docs/DECISIONS_REGISTER.md | `b36a41125c1940203236d7d7e4bbaffeaf5798f5` | Owner decision; sequential build/dependency hierarchy L0–L7 |
| ATC-ARCH-001 | 1.0.0 APPROVED | atc-standards/standards/architecture/ATC-ARCH-001.md | `62f2fd44fc0db115ba30f5bc9f216b7c0a36d276` | KAI system architecture, six core technology inventory, role separation |
| ATC-ARCH-002 | 1.0.0 APPROVED; ACTIVE not declared | atc-standards/standards/architecture/ATC-ARCH-002.md | `e3e7f94846c92b47442464f38e0615d763496813` | Desktop architecture as GlobusOS profile; implementation coverage remains incomplete |
| ATC-STD-000 | 1.3.1 APPROVED | atc-standards/governance/ATC-STD-000.md | `a2487b18b76d93445d388fde1655c5681b2a2e51` | Governance constitution, review, approval, SCR, versioning and conflict resolution |
| ATC-STD-100 | 2.0.0 APPROVED | atc-standards/standards/architecture/ATC-STD-100.md | `b3cb0b5d9c26a96f11446c44d13a6e517a6e32ff` | Language and technology selection L0–L8 |
| ATC-STD-202 | 1.2.0 APPROVED | atc-standards/standards/repository/ATC-STD-202.md | `3e3cdd80109d9508cf7a8791f813965454c74972` | Repository naming, classification and AD-026 layer/dependency mapping |
| ATC-STD-204 | 1.0.0 APPROVED | atc-standards/standards/repository/ATC-STD-204.md | `912d80e3957213f9f6b930b188cd558e62f3a658` | Declared dependencies, interfaces, DAG and conformance testing |
| SCR-0141 | PENDING; identifier marked provisional in its own text | atc-standards/change-requests/SCR-0141.md | `4bf7367375d2f4d2cf27674af4200e9e3b34a6df` | Architecture taxonomy reconciliation request; not an approval |
| Repository registry | schema 1.0.0; generated 2026-09-17; count field 33 | atc-standards/registry/repositories.yaml | `81cb6898001804d9a1c774e302cf39248d7860fc` | Repository identity, classification and capability ownership |
| Dependency registry | repository-level section dated 2026-10-12 | atc-standards/registry/dependencies.yaml | `428e239ccba3e62a2f869c3eb8761ece61603cfa` | Declared dependency edges |
| Interface registry | all ten listed entries currently seed | atc-standards/registry/interfaces.yaml | `fa9c4dcd91389c7a7bffeb161d5704d232ed70c0` | Provider/consumer contracts and test paths |
| Standards registry | main baseline | atc-standards/registry/standards.yaml | `c6aa01e96b5c9779cdc49b325cd28bd41f166901` | Standard identity, version and lifecycle status |
| Ecosystem master architecture | ACTIVE label; authority still requires reconciliation | a-townchain-ecosystem/ARCHITECTURE.md | `ea3a93cdb6f66eb33caf8fd7715e184fd524b27e` | System-of-systems responsibility model L0–L7 and X control plane |

**Snapshot discipline:** the standards main commit used for this source set is `5ef28537b8d076dd9548b86ca53819d869a34d1a`; the ecosystem main baseline is `efafee46e03a58b64d4a7c64d9290f3ab206354b`. The AD-026 decision-register blob is recorded above. The containing commit and any separate signature/approval artifact must be attached to the formal decision package if required by the approval process. Do not treat blob provenance as signature evidence.

## 3. Taxonomy crosswalk

| Taxonomy | Source | Current meaning | Normative status | Required treatment |
|---|---|---|---|---|
| Product pillars | Owner-authorized KAI target architecture | Seven independent technology/product pillars | Target requirement; not itself a revision to the standards baseline | Preserve as product architecture; map to responsibility domains |
| Build/dependency hierarchy | AD-026 | L0 ATCLang → L1 ShivaCore → L2 Aurora → L3 A-TownChain → L4 GlobusOS → L5 services → L6 Genesis Engine / Genesis Chronicles → L7 a-townchain-os | Binding Owner decision | Do not reinterpret as a generic product taxonomy; Owner must decide whether to retain, scope or revise its sequential semantics |
| Repository classification | ATC-STD-202 | Repository type, maturity and AD-026 layer classification; higher layers may use lower layers, not vice versa | APPROVED | Reconcile repository rows and dependency direction only through a governed revision |
| Language / technology layers | ATC-STD-100 | L0–L8: Hardware, Kernel, Runtime, Blockchain, ATCLang, AI, SDK, Applications, Data | APPROVED | Keep separate from AD-026; correct stale cross-reference |
| System responsibility model | Ecosystem ARCHITECTURE.md | L0–L7 responsibility domains, X cross-cutting control plane; layer ordering conceptual | ACTIVE document, but normative authority not proven by its label alone | Establish authority, owner and relationship to standards before treating as normative |
| Desktop architecture | ATC-ARCH-002 | Desktop capability as a GlobusOS profile | APPROVED; ACTIVE not declared | Include in target and migration impact; do not infer completion from approval |
| Proposed KAI L0–L9 | Earlier transformation proposal | New responsibility-layer numbering | Not approved | Retire this as a competing numeric taxonomy; replace with named responsibility domains and typed mappings |

### 3.1 Confirmed taxonomy defect in ATC-STD-100

ATC-STD-100 v2.0.0 defines language/technology layers L0–L8. Its migration note states that the AD-026 ecosystem model is L0–L12. The live AD-026 decision register instead records L0–L7.

This is a concrete source inconsistency. It must not be silently "fixed" by extending AD-026, changing its meaning, or assuming that the reference is harmless. Proposed correction: amend the ATC-STD-100 cross-reference to identify the actual AD-026 version/scope and explicitly state that the AD-026 hierarchy is separate. The exact wording and version bump must be approved in the standards repository.

### 3.2 Product pillar target

The target product architecture contains seven independent pillars:

- ATCLang — programming language and compiler/toolchain.
- ShivaCore — microkernel and security/capability boundary.
- Aurora AI — AI system and intelligence domain.
- A-TownChain — blockchain protocol and network.
- ATC-VM — deterministic virtual machine.
- GlobusOS — operating system.
- Genesis Engine — AI-assisted game/software creation domain.

KAI is the overarching architecture name; KAI-OS is an alias for the architecture, not a second operating system. GlobusOS remains the OS. a-townchain-os remains integration/build/deployment, not a second kernel or independent authority.

ATC-ARCH-001 currently lists six core technologies and uses "Aurora OS" in its diagram and component table. The six-item inventory and the seven-pillar target must be reconciled explicitly. The standard must define whether its six entries are a bounded system-core inventory or a non-exhaustive set of components; it must also use the canonical Aurora AI identity. No wording change is made by this crosswalk.

## 4. Normative authority and change responsibility

| Authority / artifact | Owns | Does not own |
|---|---|---|
| atc-standards | Normative standards, schemas, standards registry, repository/dependency/interface registries and formal SCR lifecycle | Runtime implementation |
| a-townchain-os-docs | Owner decision register and architecture decision history | Runtime implementation and standards registry |
| a-townchain-ecosystem | Cross-repository architecture mapping, transformation program, integration/evidence aggregation | Independent normative authority or duplicate component implementations |
| Component implementation repositories | Their canonical runtime/source implementation and local tests | Independent reinterpretation of normative standards |
| a-townchain monorepo | Canonical runtime implementations migrated into its component tree, as supported by repository/ownership records | A second copy in frozen source repositories |
| globus-os | OS integration and physical ShivaCore kernel implementation path currently documented under `modules/atc-shivacore/kernel/` | A second standalone kernel implementation in `atc-shivacore` |

The repository registry must distinguish four separate identities:
1. Product/component identity.
2. Specification/catalog authority.
3. Canonical runtime implementation repository and path.
4. Historical source repository / migration provenance.

A single `canonical_repo` field is insufficient where specification and runtime are intentionally separate. The registry schema should evolve to typed ownership fields rather than forcing multiple meanings into one field.

## 5. Repository ownership findings requiring correction

### 5.1 ShivaCore

The registry currently lists capability `kernel.canonical_repo: atc-shivacore`, and the repository row classifies `atc-shivacore` as canonical L1 kernel. The implementation path currently identified as the physical kernel SSOT is `globus-os/modules/atc-shivacore/kernel/`.

**Required registry distinction:** `atc-shivacore` may remain the logical component/specification identity; `globus-os` must be identified as the physical implementation host/path if current source audit confirms that no second kernel tree exists. Do not create a second kernel to satisfy the old repository classification.

### 5.2 ATC-VM

The capability registry distinguishes `vm_specification` (atc-vm) from `vm_runtime` (a-townchain). The repository row for `atc-vm` says frozen and migrated to `a-townchain/components/vm`. ATC-STD-202 also includes legacy repository and layer references that need review.

**Required registry distinction:** retain `atc-vm` as specification/catalog authority only if its current contents and governance mandate support that role; runtime SSOT remains `a-townchain/components/vm`. Do not treat a specification repository as a second VM runtime.

### 5.3 Consensus / algorithm

The capability section names `atc-algorithm` as canonical for `consensus_algorithm`, while another capability entry states that the consensus implementation is canonical under `a-townchain/components/algorithm` following SCR-0127. These statements may represent specification identity versus runtime location, but the schema does not make that distinction explicit.

**Required correction:** introduce separate specification authority and runtime implementation fields, with exact path and migration provenance. Preserve one runtime implementation SSOT.

### 5.4 Blockchain monorepo migration and inventory drift

The repository registry header says 31 repositories, while its `count` field says 33. It records 13 migrated components and a mixture of frozen and archived source repositories. The current row set must be reconciled against live organization inventory and migration evidence before any count or status is changed.

The registry and interface registry still contain consumer names such as atc-wallet, atc-indexer, atc-interop, atc-oracle, atc-mining, atc-node and atc-storage in contexts where repository rows indicate archived/frozen or migrated status. These may be historical source identifiers or stale active consumers. They cannot be treated as live consumers without current manifests and code evidence.

## 6. Dependency and interface registry findings

ATC-STD-204 remains the required enforcement standard. It requires declared dependencies, registered interfaces, directionality, an acyclic graph and integration tests. A product pillar mapping is not a dependency edge.

The current interface registry contains ten entries, all marked `seed`. Examples:

- IFC-0001 declares ATCLang as provider and includes atc-shivacore, a-townchain, atc-contracts, atc-sdk and a-townchain-os as consumers.
- IFC-0002 declares ShivaCore as provider and includes aurora-ai, a-townchain, globus-os, atc-node, atc-storage, atc-compute and a-townchain-os.
- IFC-0003 declares a-townchain as provider and includes several legacy component repository names.
- IFC-0008 declares GlobusOS as provider and a-townchain-os as consumer.
- IFC-0009 declares atc-vm as provider with an empty consumer list.
- IFC-0010 declares a-townchain-os as provider with no consumers.

**No IFC entry is promoted to active by this audit.** `seed` explicitly indicates that the conformance test suite is not yet evidenced as complete. The test path string alone is not test evidence.

### Required edge-level verification

For every declared provider→consumer edge:

1. Resolve the current repository identity and lifecycle status.
2. Locate the provider contract/API definition and its version.
3. Locate the consumer manifest/import/call site.
4. Determine whether the edge is compile-time, runtime/service, protocol/data, optional integration, governance reference or evidence/catalog reference.
5. Confirm the edge direction against ATC-STD-204 and the selected normative layer model.
6. Verify the referenced test path exists and executes in CI for both sides where required.
7. Record exact source commit, blob, symbol/path, test run/job/step and artifact digest.
8. Remove or deprecate stale consumers only through the approved registry change path.

IFC-0008 and IFC-0009 remain explicit investigation items; no conclusion about their actual runtime consumer state is made without source-level inspection.

## 7. Desktop architecture impact

ATC-ARCH-002 v1.0.0 is APPROVED and normative, but its own changelog says ACTIVE is not declared until COM-ARCH-201 through COM-ARCH-210 are evidenced. The approval record reports 7/32 covered, 13 partial and 12 not covered.

The transformation must therefore:
- include ATC-ARCH-002 in the affected-standard set for any change to GlobusOS, desktop, application or session responsibility boundaries;
- preserve its decisions unless a separate amendment is approved;
- map COM-ARCH-201..210 to actual implementation and verification evidence;
- distinguish APPROVED from ACTIVE, IMPLEMENTED and VERIFIED;
- avoid treating the desktop target as implemented merely because the architecture standard is approved.

## 8. Required normative change package

The following changes are proposed for preparation in the canonical standards repository, not applied by this crosswalk:

| Change package | Target SSOT | Proposed work | Gate |
|---|---|---|---|
| KAI-NORM-01 | ATC-ARCH-001 | Clarify seven-pillar product boundary; canonical Aurora AI naming; distinguish product, system responsibility and runtime dependency | Owner + Technical + Security + Architecture review |
| KAI-NORM-02 | ATC-STD-100 | Correct stale AD-026 L0–L12 reference; preserve distinct L0–L8 language taxonomy | Standard version/review gate |
| KAI-NORM-03 | ATC-STD-202 | Reconcile repository rows, classification, migration lifecycle and typed ownership fields | SCR + schema/validator impact + review |
| KAI-NORM-04 | ATC-STD-204 | Define typed dependency classes and require edge evidence; retain DAG, interface and test controls | SCR + validator + integration tests |
| KAI-NORM-05 | ATC-STD-000 | Assess whether governance text needs clarification for multi-SSOT architecture migrations and cross-repository atomicity | Separate SCR only if a real procedural gap is proven |
| KAI-NORM-06 | AD-026 | Owner decision on whether its sequence governs build readiness, repository dependency, runtime dependency, or a scoped combination | Explicit Owner decision; preserve history |
| KAI-NORM-07 | Registry schemas | Add specification authority, implementation SSOT/path, historical origin and typed consumer edge fields | Schema migration + validator + rollback |
| KAI-NORM-08 | Ecosystem ARCHITECTURE.md | Align responsibility domains with approved normative taxonomy and remove any authority ambiguity | Owner of architecture document + standards references |

**No blanket ATC-STD-000 amendment is presumed necessary.** The current constitution is v1.3.1. First use its existing SCR, review, approval, versioning and conflict-resolution provisions. Amend the constitution only if a concrete procedural defect is demonstrated.

## 9. Proposed target architecture data model

Use stable named identifiers rather than a new universal numeric layer:

- `PILLAR-ATCLANG`
- `PILLAR-SHIVACORE`
- `PILLAR-AURORA`
- `PILLAR-ATC-CHAIN`
- `PILLAR-ATC-VM`
- `PILLAR-GLOBUSOS`
- `PILLAR-GENESIS`

Responsibility domains should also have stable non-ordinal identifiers, for example `DOMAIN-KERNEL`, `DOMAIN-OS`, `DOMAIN-CHAIN`, `DOMAIN-EXECUTION`, `DOMAIN-INTELLIGENCE`, `DOMAIN-CREATION`, `DOMAIN-INTEGRATION`, `DOMAIN-GOVERNANCE`.

Mappings should be explicit records with:
- source taxonomy and identifier;
- target taxonomy and identifier;
- relationship type (owns, implements, hosts, consumes, provides, governs, references);
- normative or informative status;
- source standard/decision and version;
- evidence path and exact commit/blob;
- effective date and deprecation state.

Dependencies must be stored separately from mappings. A `maps_to` relation is never implicitly a `depends_on` edge.

## 10. Execution order and acceptance gates

1. **WP-01A — Product and component map:** seven pillars, components, subdomains and explicit exclusions.
2. **WP-01B — Taxonomy crosswalk:** AD-026, ATC-STD-100, ATC-STD-202, ATC-ARCH-001 and Ecosystem responsibility model.
3. **WP-01C — Normative change proposals:** clause-level before/after, impact, version strategy, migration, rollback and tests for each affected SSOT.
4. **WP-01D — Desktop/GlobusOS impact:** ATC-ARCH-002 COM-ARCH-201..210 traceability and OS/kernel boundary.
5. **WP-01E — Repository ownership:** live inventory, canonical spec/runtime split, migrated/frozen/archived status and exact paths.
6. **WP-02 — Dependency evidence:** manifest/import/call-site graph, provider/consumer contract and interface test verification.
7. **WP-03 — Standards PRs:** separate branch/PR in atc-standards, preserving main protection and required review chain.
8. **WP-04 — Registry/schema/validator migration:** only after normative approval, with compatibility tests and rollback.
9. **WP-05 — Runtime implementation migration:** only after canonical ownership and contracts are approved.

Acceptance requires exact commit SHA, file blob SHA, affected requirement IDs, test identifiers, workflow run/job/step, logs and artifact SHA-256. A green CI result is necessary where required, but does not by itself establish E2E_VERIFIED or VERIFIED.

## 11. Open blockers

| ID | Severity | Blocker | Closure evidence |
|---|---|---|---|
| KAI-XW-001 | P0 | AD-026 scope and sequence semantics conflict with the seven-pillar target and other taxonomies | Explicit Owner decision and revised source crosswalk |
| KAI-XW-002 | P0 | ATC-STD-100 §6 refers to AD-026 L0–L12 while live AD-026 is L0–L7 | Approved correction and validator/source consistency |
| KAI-XW-003 | P0 | Registry conflates logical component/specification identity with runtime implementation host/path | Typed ownership schema and source evidence |
| KAI-XW-004 | P0 | Repository inventory header says 31 while count field says 33 | Live org census and reconciled registry |
| KAI-XW-005 | P1 | Consensus capability identity appears in both atc-algorithm and a-townchain/components/algorithm semantics | Explicit spec/runtime split |
| KAI-XW-006 | P1 | Interface registry consumers include frozen/archived/migrated repository names | Manifest/import/call-site reconciliation |
| KAI-XW-007 | P1 | All ten interface records remain seed | Contract and CI integration-test evidence |
| KAI-XW-008 | P1 | ATC-ARCH-002 is approved but not declared active; coverage remains incomplete | COM-ARCH-201..210 evidence |
| KAI-XW-009 | P1 | SCR-0141 lists ATC-STD-000 v1.3.0 while current main is v1.3.1; SCR ID itself is marked provisional | Corrected SCR source and Owner ID validation |
| KAI-XW-010 | P1 | Authority of Ecosystem ARCHITECTURE.md is not established by its ACTIVE label alone | Explicit authority declaration and normative references |

## 12. Current disposition

**WP-01A–WP-01E: SOURCE CROSSWALK DRAFTED; NOT CLOSED.** This document establishes the source-level model and the required normative work packages. It does not assert that every repository, manifest, interface or implementation has been audited.

No normative source or runtime implementation has been changed in this work package. The next controlled step is a standards-repository change branch containing the proposed clause edits and their SCR/approval package. Existing approved rules remain binding until their replacements are approved and effective.


## 13. SCR identity registry proposal — additional evidence (not yet authoritative)

A separate open Draft PR exists in `atc-standards`:

- PR #120, title `[Draft][SCR-0142] SCR registry implementation`
- Head: `019e0fa71ed804932ce224913d4eef0b6ed94d60`
- Base: `af98f5e3766db99f33497c1044b0521dea8c7593`
- Proposed registry file blob: `68ea41bfea388580df6c8b1fe813cdb7570892e6`
- Proposed SCR-0142 file blob: `bc86eb6c1c2035a7c0ada90748bbdfab6c309591`
- PR status at inspection: OPEN / DRAFT / NOT MERGED.

The proposed (not yet canonical) `registry/scr-registry.yaml` records:
- SCR-0140 as RESERVED by open Draft PR #116;
- SCR-0141 as CONFLICT / PROVISIONAL / decision PENDING, because its own file says the identity awaits Owner validation;
- SCR-0142 as RESERVED by the open Draft PR #120;
- no unresolved numeric ranges in that proposal snapshot.

This is strong evidence that the SCR identifier cannot be treated as finally allocated. It is **not** a canonical registry decision until PR #120 is approved and merged. The SCR-0142 proposal itself states that automatic assignment is disabled, reuse is forbidden and unknown identity is blocked.

PR #119, which introduced SCR-0141, was merged on 2026-10-31 (merge timestamp recorded by GitHub), but its merge did not decide the SCR. Its current main file remains `decision: PENDING` and explicitly provisional. File merge and identifier allocation/Owner decision are separate lifecycle events.

**Required next action:** do not allocate a new SCR identifier for KAI-NORM-01..08 and do not silently reuse SCR-0141. Prepare the normative clause package against the existing SCR-0141 context, label its identifier status PROVISIONAL/CONFLICT until the registry proposal and Owner validation establish otherwise, and keep the standards PR Draft. If the Owner validates SCR-0141, record that decision as an explicit evidence artifact; otherwise use the canonical allocation process once SCR-0142 is effective.


## 14. Code-level source-to-implementation crosswalk

The first exact-manifest and source audit is recorded in `KAI-CODE-DEPENDENCY-AUDIT-001.md`. It confirms that source ownership cannot be resolved from repository labels alone: Node lacks an ATC-VM dependency, node-local consensus selection overlaps with atc-algorithm, the integration package is excluded from the workspace it is tested through, and ATCLang/Genesis Chronicles subtree copies have diverged. These are implementation/manifest findings and must be reconciled before the proposed normative ownership fields are finalized.


## 15. Umbrella snapshot governance and CI authority

The umbrella repository's root `MIGRATION_MANIFEST.yaml`, `Cargo.toml`, `README.md` and subtree-sync workflow show that imported trees are snapshots, not implementation SSOTs. Exact snapshot/source blob comparisons and the conflict between archived/frozen workspace members and migrated monorepo components are recorded in `KAI-CODE-DEPENDENCY-AUDIT-001.md` §16. Normative ownership and CI evidence must bind to canonical source HEADs, not assume the umbrella snapshot is current.


## 16. Node ownership resolution required

The standalone `atc-node` README claims canonical runtime ownership while the a-townchain migration manifest marks the standalone repository frozen and migrated to `components/node`. The monorepo component README, monorepo root README and Cargo manifests use different ownership/dependency semantics. The umbrella CI matrix tests the frozen `components/atc-node` snapshot rather than the migrated `components/a-townchain/components/node` path. This conflict must be resolved by explicit Owner decision before repository ownership or Node→VM implementation changes are made; see `KAI-CODE-DEPENDENCY-AUDIT-001` §18.


## 17. Repository census result

The live GitHub metadata census confirms all 33 rows in `registry/repositories.yaml` exist and use `main` as default branch. The `count: 33` value is correct; the header comment stating 31 repositories is stale. GitHub reports 26 repositories not archived and seven archived: atc-wallet, atc-indexer, atc-explorer, atc-interop, atc-oracle, atc-mining and atc-storage. The six frozen records remain unarchived on GitHub. See `KAI-CODE-DEPENDENCY-AUDIT-001.md` §19.

The count discrepancy is therefore resolved as a stale header, not a missing or extra registry row. The lifecycle distinction remains important: GitHub archived flag, governance frozen status and runtime migration status are separate properties.
