---
document:
  id: KAI-ECOSYSTEM-TRANSFORMATION-001
  title: "KAI Ecosystem — Complete Architecture Transformation Plan"
  version: "0.1.0"
  status: "DRAFT"
  authority: "a-townchain-ecosystem — architecture mapping and evidence aggregation only"
  normative: false
  baseline_main_sha: "efafee46e03a58b64d4a7c64d9290f3ab206354b"
  date: "2026-11-30"
  related:
    - "ATC-ARCH-001"
    - "ATC-ARCH-002"
    - "ATC-STD-000"
    - "ATC-STD-202"
    - "ATC-STD-204"
    - "SCR-0141"
    - "AD-026"
---

# KAI Ecosystem — Complete Architecture Transformation Plan

> **Status: DRAFT / NON-NORMATIVE / NOT APPROVED.**
>
> This document consolidates the transformation target and its execution method. It is not a new normative architecture authority, does not amend any approved standard or decision, and does not authorize implementation changes. Normative requirements remain owned by `atc-standards`; component implementation remains in each canonical implementation repository; this repository owns cross-repository architecture mapping, integration planning and evidence aggregation.

## 1. Purpose and transformation outcome

Establish one coherent, auditable KAI System-of-Systems architecture by reconciling existing architecture models, product boundaries, repository ownership, actual dependency contracts, runtime flows, deployment models and evidence gates.

The transformation must produce:

1. a stable product and technology-domain taxonomy;
2. a system responsibility model that does not imply unsupported runtime dependencies;
3. a repository and implementation-SSOT ownership map;
4. a typed, contract-backed dependency and interface graph;
5. separate platform, blockchain, AI, Genesis and application runtime flows;
6. cross-cutting security/trust, integration/runtime and governance/evidence control planes;
7. a complete Soll-Ist traceability matrix with source and evidence provenance;
8. phased work packages, acceptance gates, migration controls and residual blockers.

The target is a **System of Systems**, not one monolithic product, one universal runtime chain or a second implementation authority.

## 2. Binding transformation principles

- **Standalone First · Native Implementation · Ecosystem Second.**
- **Single Source of Truth:** one canonical implementation owner per capability.
- **Catalog First, Implementation Second:** inventory and reconcile before creating or moving implementation.
- **Native Implementation First:** use the canonical native implementation and contract; adapters are explicit and justified.
- **No duplicate kernel, VM, chain, wallet, consensus algorithm, capability authority or runtime.**
- **Architecture ≠ implementation ≠ testing ≠ CI verification ≠ E2E verification.**
- **A green CI run is not, by itself, VERIFIED.**
- **No implied dependency:** a layer assignment, product relationship or diagram arrow does not create a repository dependency.
- **Fail closed:** unknown ownership, missing interface, stale SHA, unresolved authority or failed required gate remains RESIDUAL or BLOCKED.
- **No normative migration by documentation drift:** standards, registries, schemas, validators and generated views must remain mutually consistent.

## 3. Authority and SSOT boundaries

| Concern | Canonical authority | Transformation rule |
|---|---|---|
| Normative standards, protocol/API/ABI requirements, SCR lifecycle | `atc-standards` | This plan may reference but cannot replace or silently revise it |
| Product implementation | Each canonical component repository | No implementation is moved into the ecosystem control plane |
| ShivaCore kernel implementation | `globus-os/modules/atc-shivacore/kernel/` | `atc-shivacore` is not a second kernel implementation |
| GlobusOS | `globus-os` | Owns OS implementation and its native build/test/release evidence |
| A-TownChain L1 | `a-townchain` | Owns chain implementation; internal component SSOTs remain at their canonical paths |
| ATC-VM | `a-townchain/components/vm` | No parallel VM implementation in `atc-vm` or integration repository |
| Consensus/algorithm | `a-townchain/components/algorithm` | No duplicate consensus authority |
| Wallet | `a-townchain/components/wallet` | Signing and wallet authority remain in canonical wallet contracts |
| ATCLang | `atclang` | Owns language/compiler implementation and artifact contract |
| Aurora AI | `aurora-ai` | Owns AI runtime, model, memory, agent and tool implementation |
| Genesis Engine | `genesis-engine` | Owns engine, editor, graphics, simulation and game-development implementation |
| Ecosystem integration/build/deployment | `a-townchain-os` | Integration/build/deployment layer only; not a second kernel or component SSOT |
| System architecture mapping, catalog, integration evidence | `a-townchain-ecosystem` | Control plane only; derived mappings must cite their canonical sources |

This table is a baseline ownership map. Each entry must be revalidated against live repository manifests, ownership files, standards registries and exact default-branch SHAs before a capability is promoted to MAPPED or VERIFIED. It does not supersede a more specific approved ownership record.

## 4. Architecture model separation

The transformation explicitly separates five models. They are linked by identifiers and traceability, not collapsed into one diagram.

### 4.1 Product / technology-domain model

The seven independent technology pillars are:

1. **ShivaCore** — microkernel and security-critical enforcement boundary.
2. **GlobusOS** — operating system and userspace platform.
3. **A-TownChain** — blockchain protocol, state, transaction and consensus domain.
4. **ATC-VM** — deterministic virtual machine and execution boundary.
5. **ATCLang** — language, compiler and developer-facing source/artifact toolchain.
6. **Aurora AI** — AI models, inference, memory, agents, tools and orchestration.
7. **Genesis Engine** — game, simulation, world, editor and software/game creation domain.

KAI / KAI-OS is the umbrella architecture identity, not an eighth product, a second operating system or a second implementation repository. The seven pillars are independent product/technology domains; that independence does not mean they have no technical interfaces.

### 4.2 Proposed KAI responsibility-layer target (L0–L9)

The following is the requested target decomposition for evaluation. It is **proposed and non-normative** until reconciled with approved standards and the existing architecture registries.

| Target | Responsibility domain | Scope / boundary |
|---|---|---|
| L0 | Hardware & platform infrastructure | CPU, memory, firmware, boot chain, PCIe, NVMe, USB, NIC, TPM, Secure Boot, IOMMU, GPU/NPU/accelerators |
| L1 | ShivaCore microkernel | Privilege boundary, memory/process isolation, scheduling, IPC, capabilities, syscall enforcement |
| L2 | GlobusOS platform | Userspace, drivers, system services, filesystem, networking, desktop/session and native application hosting |
| L3 | KAI system services | Identity, security policy, service registry, configuration, orchestration, eventing, observability, update and recovery services |
| L4 | Native execution & language runtimes | ATC-VM, ATCLang toolchain/artifact boundary, native OS runtimes and execution adapters; no duplicate runtime |
| L5 | A-TownChain blockchain | Transaction ingress, validation, mempool, block processing, consensus, finality, canonical state and protocol economics |
| L6 | Aurora AI | Models, inference, training, memory, agents, tool execution, multimodal, knowledge and safety/runtime policy |
| L7 | Genesis Engine | Engine core, editor, rendering, physics, simulation, asset pipeline, world/game runtime and AI-assisted creation |
| L8 | Applications, products & digital economy | Wallet-facing products, explorer, marketplace, games, dApps, digital assets and user-facing services |
| L9 | Developer, integration & operations infrastructure | SDK/CLI/IDE, package/build systems, CI/CD, deployment, release, observability operations, backup and recovery orchestration |

**Interpretation constraints**

- L0–L9 are responsibility domains, not an automatic boot sequence, product hierarchy or universal dependency order.
- Product pillars may span multiple responsibility domains; each component still has one primary catalog assignment and may have explicit secondary mappings.
- A component's presence in a target layer does not prove implementation, support on a platform, runtime integration or verification.
- Cross-domain relationships require typed contracts and evidence.
- The L4 placement of ATC-VM and ATCLang describes execution/toolchain responsibilities; it does not make the blockchain a subordinate product of ATCLang or make ATCLang a VM.
- L5 identifies the chain authority domain; it does not make the chain an OS service.
- L6 and L7 remain independent product domains. Aurora is not a consensus authority; Genesis does not inherit kernel or chain authority.
- L9 is a logical responsibility domain, not authorization to create a new organization-wide implementation repository. Existing integration and engineering repositories retain their approved scopes.

### 4.3 Repository governance model

Repository type, compliance level, security classification, lifecycle and dependency direction remain governed by the normative repository standards and registries. A product pillar is not a repository type, and a layer is not a substitute for `registry/repositories.yaml`.

### 4.4 Runtime and operational flow model

Runtime flows are separate diagrams/contracts. At minimum, maintain distinct flows for:

- hardware boot → ShivaCore → GlobusOS → userspace;
- ATCLang source → compiler/validation → artifact/bytecode → ATC-VM;
- transaction authorization → chain validation → deterministic execution → consensus/finality → canonical state persistence;
- Aurora proposal/tool request → identity/capability/policy/approval → authorized executor → audit;
- Genesis authoring/build → asset/content validation → game/simulation runtime;
- application and wallet flows through registered APIs and authorization boundaries;
- build, package, update, rollback, backup and recovery operations.

These flows must be source-backed and must distinguish candidate state from committed/canonical state. They must not be inferred solely from layer numbers.

### 4.5 Cross-cutting control planes

Three cross-cutting planes are retained as separate views:

**A. Security & Trust Plane**
- identity and service identity;
- cryptography, key custody and signing policy;
- capability issuance, attenuation, revocation and enforcement;
- isolation, sandboxing and least privilege;
- Secure Boot, TPM/TEE and IOMMU where implemented;
- threat modeling, supply-chain integrity and security assurance.

**B. Integration & Runtime Plane**
- registered interfaces, IPC/RPC, events and message schemas;
- versioning, compatibility and adapters;
- service discovery and orchestration;
- runtime lifecycle, resource policy, failure handling and recovery;
- data ownership, provenance and synchronization.

**C. Governance & Evidence Plane**
- normative standards and decision records;
- repository ownership, dependency and interface registries;
- architecture/catalog traceability;
- CI, conformance, security and E2E evidence;
- release provenance, artifact hashes and residual/blocker tracking.

These planes are not additional execution layers and do not replace the implementation owner of their controls.

## 5. Existing architecture reconciliation baseline

Several architecture representations already exist. None may be silently overwritten by this target model.

| Existing source | Current observed role/state | Required transformation disposition |
|---|---|---|
| `ARCHITECTURE.md` | Existing system-of-systems model L0–L7 + X; responsibility domains and separate runtime flow | Preserve as current master architecture source until an approved consolidation supersedes it |
| `ATC-ECOSYSTEM-LAYER-ARCHITECTURE-001.md` | Draft L0–L10 + X1–X8 layer decomposition | Reconcile every layer, ID and component mapping; do not silently renumber |
| `ATC-7-SYSTEM-ARCHITECTURE-REVIEW-001.md` | Draft/residual two connected authority paths: platform/OS and blockchain/deterministic execution | Retain its boundary analysis and map it into the target product/runtime models |
| `ATC-ECOSYSTEM-TARGET-STATE-001.md` | Existing ecosystem target-state document | Reconcile its objectives, boundaries and maturity assumptions |
| `ATC-ECOSYSTEM-REPOSITORY-STRUCTURE-001.md` | Existing repository-structure proposal | Reconcile against normative repository registry and ownership |
| `ATC-CATALOG-TAXONOMY-001.json` | Existing machine-readable taxonomy | Treat as a candidate/derived catalog; validate schema, IDs and source bindings |
| `ATC-DEPENDENCY-GRAPH-001.json` | Derived dependency graph with explicit blockers and gate fields | Registry remains authoritative for edges; refresh from current registry and validate exact sources |
| PR #184 | Open draft for L1–L10 and X1–X36 catalog baseline | Reconcile; do not assume merged or approved |
| PR #236 | Open draft for seven technology-block boundaries | Reconcile; do not assume merged or approved |
| PR #257 | Open non-draft KAI-OS reverse-engineering dossier | Coordinate its seven-domain definition and audit workstreams; do not duplicate them |
| PR #240 | Open draft strategy baseline | Keep strategic objectives separate from architecture authority and implementation maturity |
| SCR-0141 / PR #119 | Pending architecture conflict reconciliation in `atc-standards` | Remains the governance vehicle for normative conflict resolution; this document does not resolve it |

### 5.1 Normative conflict register

| Conflict | Evidence / issue | Required treatment |
|---|---|---|
| AD-026 vs. non-linear product taxonomy | AD-026 and ATC-STD-202 describe a sequential L0–L7 build/dependency hierarchy; the target product model describes independent technology pillars | Owner/governance decision must define the exact scope of AD-026; until then no model may silently supersede it |
| ATC-STD-202 vs. proposed L0–L9 | ATC-STD-202 v1.2.0 contains repository classifications and dependency direction tied to AD-026 | Preserve its normative classification and edge rules until a governed change is approved |
| ATC-ARCH-001 vs. seven-pillar model | ATC-ARCH-001 v1.0.0 defines KAI-OS as architecture and lists six core technologies; Genesis Engine is not in that six-item list | Clarify scope and completeness through SCR/Owner review; do not claim v1.0.0 already defines the seven-pillar model |
| ATC-STD-204 dependency/interface requirements | All actual repository dependency edges must be declared and pass through registered interfaces; graph must be acyclic | Retain as binding control; layer remapping cannot bypass or fabricate dependency edges |
| Ecosystem L0–L7 + X vs. L0–L10/X1–X8 drafts | Different responsibility taxonomies and numbering coexist | Build a clause-level crosswalk and select one governed canonical representation; keep historical IDs traceable |
| L0–L9 user target vs. current catalog IDs | Existing catalogs and PRs use different IDs and boundaries | Proposed crosswalk only; no registry rewrite or ID reallocation until governance approval |

**Conflict rule:** SCR-0141 remains PENDING. Existing approved normative sources remain in force. Any unresolved interpretation that requires choosing between conflicting normative requirements is BLOCKED.

## 6. Dependency and interface semantics

Every claimed relationship must be classified before it is represented as an edge:

| Type | Meaning | Required evidence |
|---|---|---|
| Build-time | One artifact/package is required to build another | Manifest/workspace dependency and exact build evidence |
| Runtime/service | A running component invokes or requires another service | Runtime configuration, call path and integration test |
| Protocol/data contract | Components exchange a defined encoded message/artifact/state | Registered interface, schema/version and conformance vectors |
| Optional integration | Consumer can operate without provider | Feature/config contract and negative/offline test |
| Governance/specification reference | One document references a normative source | Exact document/version reference; not a runtime edge |
| Evidence/catalog reference | Control plane maps a source or result | Exact SHA/path/blob/run/artifact binding; not an implementation edge |
| Cross-cutting enforcement | Identity, policy or capability enforcement applies across domains | Enforcement owner, boundary, failure mode and security tests |

For every actual dependency, record provider, consumer, edge type, interface ID/version, owner, direction, compatibility policy, failure semantics, tests and evidence. The canonical dependency registry and interface registry remain the only authorities for repository edges and registered interfaces under ATC-STD-204.

The following relationships are architecture candidates, not automatically approved dependency edges:

- ATCLang ↔ ATC-VM: compiler artifact/bytecode and verifier compatibility.
- ShivaCore → GlobusOS: kernel syscall, IPC, capability and lifecycle contracts.
- A-TownChain ↔ ATC-VM: deterministic execution context, state transition and commit/finality contract.
- Aurora → authorized tools/services: capability-scoped requests, approval and audit; no direct canonical state authority.
- Genesis ↔ Aurora: optional AI-assisted authoring/runtime integration under explicit APIs.
- Applications ↔ chain/wallet: registered SDK/RPC/transaction interfaces and wallet policy.

No dependency is created or changed by this plan.

## 7. Soll-Ist traceability and evidence contract

Every target requirement receives a stable requirement key and a traceability record with these fields:

| Field | Required content |
|---|---|
| Requirement ID | Stable ID, e.g. `KAI-TGT-L1-001` |
| Target model | Product, layer, control plane, runtime flow or operational domain |
| Requirement | Observable, testable target behavior or boundary |
| Authority | Normative source and exact version/clause, or explicitly NON-NORMATIVE target |
| Canonical SSOT | Repository and canonical path |
| Current source | Exact default-branch commit SHA, path, symbol and blob SHA |
| Dependency/interface | Typed edge and registered interface ID/version, or NONE/UNRESOLVED |
| Current maturity | IMPLEMENTED / TESTED / CI_VERIFIED / E2E_VERIFIED / VERIFIED / RESIDUAL / BLOCKED / EXCLUDED |
| Evidence | Workflow run, job, step, exit code/log, artifact SHA-256, test vectors and environment |
| Gap | Missing behavior, contract, evidence, ownership or test |
| Work package | Remediation owner and sequence |
| Gate | Acceptance gate and objective pass criteria |

### 7.1 Status rules

- `IMPLEMENTED`: source-backed implementation exists at the canonical SSOT.
- `TESTED`: relevant test evidence exists for the exact source SHA.
- `CI_VERIFIED`: required CI checks passed for the exact source SHA.
- `E2E_VERIFIED`: the defined cross-component flow passed with endpoints and evidence.
- `VERIFIED`: all applicable technical, security, governance and evidence criteria are met.
- `RESIDUAL`: incomplete, partial, stale or ambiguous evidence/behavior.
- `BLOCKED`: required authority, contract, security property, source or gate is unresolved or failing.
- `EXCLUDED`: explicitly out of scope with rationale.

These are not interchangeable and are not an automatic linear lifecycle. No status is promoted because a document, catalog row, file, workflow badge or prior-head run exists.

## 8. Transformation work packages

| WP | Work package | Primary output | Exit condition |
|---|---|---|---|
| WP-00 | Governance and source baseline | Source authority register; exact HEAD/blob snapshot; SCR/AD/standard inventory | Every governing source and lifecycle state is attributable |
| WP-01 | Taxonomy reconciliation | Product, layer, repository, runtime and control-plane crosswalk | Conflicting IDs and semantics explicitly dispositioned |
| WP-02 | Product boundary contracts | Seven-pillar responsibility, authority and non-goal matrix | No duplicate authority or unsupported parent/child dependency |
| WP-03 | System layer target | L0–L9 candidate mapping and migration impact | Every layer has scope, owner, exclusions and evidence criteria |
| WP-04 | SSOT and repository census | Repository/component/path/symbol ownership matrix | Canonical implementation path verified; duplicates and unknowns classified |
| WP-05 | Dependency/interface reconciliation | Typed dependency graph and interface matrix | Registry/graph/interface consistency; no undeclared edge or cycle |
| WP-06 | Cross-cutting planes | Security/trust, integration/runtime, governance/evidence contracts | Enforcement owner, boundary and failure behavior defined |
| WP-07 | Runtime and operational flows | Platform, L1, AI, Genesis, application, build/deploy/recovery flows | Every flow has contract-backed steps and authority boundaries |
| WP-08 | Soll-Ist traceability and assurance | Requirement matrix, residual register, evidence pack | Every target requirement is mapped or explicitly blocked/excluded |
| WP-09 | Normative migration and implementation planning | SCR set, versioned change plan, consumer migration plan | Owner and Technical/Security/Architecture approvals obtained before change |
| WP-10 | Controlled execution and closure | Per-repository PRs, CI/E2E/security evidence, release closure report | Exact-SHA gates pass; no unresolved critical blocker |

Work packages may run in parallel only when they do not depend on unresolved authority decisions or source inventories. WP-09 and WP-10 are gated by approved decisions and cannot be inferred from this plan's acceptance.

## 9. Governance and execution gates

| Gate | Name | Required evidence | Failure disposition |
|---|---|---|---|
| G0 | Authority baseline | Source inventory, approval states, exact revisions | BLOCKED |
| G1 | Taxonomy decision | Owner-approved model semantics and crosswalk | BLOCKED |
| G2 | Product/authority boundaries | Component responsibility and authority matrix | RESIDUAL/BLOCKED |
| G3 | SSOT integrity | Exact repo/path/symbol/blob ownership and duplicate audit | BLOCKED |
| G4 | Dependency/interface conformance | Registry edges, registered interfaces, DAG and tests | BLOCKED |
| G5 | Security/trust assurance | Threat model, capability boundaries, negative tests | BLOCKED |
| G6 | Runtime/integration | Exact-SHA integration tests for each declared flow | RESIDUAL/BLOCKED |
| G7 | Operational readiness | Build, install, update, rollback, backup and recovery evidence | RESIDUAL/BLOCKED |
| G8 | Governance/release readiness | Standards/SCR approvals, version compatibility and provenance | BLOCKED |
| G9 | Final verification | Exact-SHA evidence bundle and accepted residual register | VERIFIED only if every applicable criterion passes |

A gate can be PASS only when all required evidence is attached to the exact candidate SHA. Pending, skipped, unavailable, stale or prior-head evidence is not PASS.

## 10. Migration strategy

1. **Freeze interpretation, not implementation:** preserve current normative standards and repository ownership while the target model is reconciled.
2. **Inventory before edits:** capture live default branches, full SHAs, source trees, registries, manifests, contracts and current PR state.
3. **Build crosswalks:** map old IDs to target IDs with explicit one-to-one, one-to-many, many-to-one, deprecated and unresolved dispositions.
4. **Decide authority:** process all normative conflicts through the existing SCR/Owner review path; do not edit approved standards as a shortcut.
5. **Migrate catalogs and validators:** only after approval, update registries, schemas, generated views and CI validators atomically through reviewed PRs.
6. **Migrate implementations only where justified:** changes remain in the canonical component repository and require their own technical design, tests and release gates.
7. **Deprecate only after consumer closure:** retain historical identifiers and migration aliases; never reuse IDs or silently remove references.
8. **Verify exact final heads:** rerun all affected checks after the final commit; no evidence is inherited from an earlier SHA.

## 11. Explicit non-goals and prohibited shortcuts

This plan does not authorize:

- changing ATC-ARCH-001/002, ATC-STD-000/202/204 or AD-026;
- deciding or closing SCR-0141;
- creating a new kernel, VM, chain, wallet, consensus, capability or AI runtime implementation;
- moving implementation SSOTs between repositories;
- treating `a-townchain-os` or `a-townchain-ecosystem` as component implementation authorities;
- changing protocol, consensus, tokenomics, bytecode, ABI, syscall, cryptographic or runtime behavior;
- rewriting dependency/interface registries or generated views before approved scope and impact analysis;
- weakening branch protection, CI, security, evidence, release or review gates;
- asserting that any target layer, product or service is implemented or production-ready based on this document;
- merging existing architecture PRs solely because this plan references them.

## 12. Initial blocker register

| ID | Blocker | Current disposition | Closure evidence |
|---|---|---|---|
| KAI-BLK-001 | AD-026 sequential build/dependency semantics conflict with independent product taxonomy | BLOCKED pending Owner/governance interpretation | Attributable decision and approved normative change if needed |
| KAI-BLK-002 | ATC-ARCH-001 v1.0.0 six-core-technology scope vs. seven-pillar target | BLOCKED pending scope reconciliation | Clause-level matrix and approved disposition |
| KAI-BLK-003 | ATC-STD-202 repository layer assignments tied to AD-026 | BLOCKED for renumbering | Complete consumer/registry/validator impact and approval |
| KAI-BLK-004 | Ecosystem L0–L7+X and draft L0–L10/X1–X8 coexist | RESIDUAL | Approved canonical crosswalk; obsolete drafts explicitly superseded |
| KAI-BLK-005 | Proposed L0–L9 target has no approved normative status | NON-NORMATIVE | Owner decision and standards process where normative force is required |
| KAI-BLK-006 | Current dependency graph may be a derived snapshot and contains historical blockers/statuses | RESIDUAL | Rebuild from current canonical registries and bind exact SHA |
| KAI-BLK-007 | Full component/repository source census is not established by architecture prose | RESIDUAL | Live census across all in-scope repositories with path/blob evidence |
| KAI-BLK-008 | Cross-domain interfaces and runtime flows need current conformance evidence | RESIDUAL/BLOCKED per interface | Registered contracts, conformance tests and exact-SHA E2E evidence |
| KAI-BLK-009 | Existing open architecture PRs are not merged or normative approvals | OPEN | Review each PR on exact head; merge only through normal gates |

## 13. Acceptance criteria for this transformation plan

- [ ] Existing approved standards and decisions are preserved and cited at exact revisions.
- [ ] SCR-0141 remains the normative conflict-resolution vehicle unless governance explicitly directs otherwise.
- [ ] The seven product pillars are defined without implying a universal linear runtime chain.
- [ ] KAI/KAI-OS is not modeled as a separate OS, product or implementation repository.
- [ ] Proposed L0–L9 semantics are explicit and cross-mapped to all existing layer models.
- [ ] The two major authority paths (platform/OS and blockchain/deterministic execution) are represented separately.
- [ ] Aurora and Genesis retain independent domain boundaries and cannot acquire kernel, wallet or consensus authority implicitly.
- [ ] Canonical implementation SSOTs are verified against live repository sources.
- [ ] All dependencies are typed and tied to registered interfaces or remain unresolved.
- [ ] Security/trust, integration/runtime and governance/evidence planes have explicit owners and enforcement boundaries.
- [ ] Every target requirement has a Soll-Ist traceability record and evidence status.
- [ ] All work packages have outputs, owners, dependencies and measurable exit conditions.
- [ ] All G0–G9 gates have objective evidence requirements and fail-closed dispositions.
- [ ] Normative migration, registry changes and implementation changes occur only after applicable approval.
- [ ] No implementation maturity, E2E integration or production readiness is inferred from this document.

## 14. Current decision state

**Transformation direction:** authorized for architecture elaboration and controlled reconciliation.

**This document:** DRAFT / NON-NORMATIVE / NOT APPROVED.

**Normative architecture:** unchanged. ATC-ARCH-001 v1.0.0, ATC-ARCH-002, ATC-STD-000, ATC-STD-202, ATC-STD-204 and AD-026 remain subject to their existing authority and governance.

**Implementation:** unchanged. No component repository, runtime, registry, validator, CI policy or release configuration is modified by this document.

**Next execution step:** complete WP-00 and WP-01 against live source revisions, then submit the conflict/crosswalk package for Technical, Security, Architecture and Owner review. No normative migration begins before that decision.

## 15. Change log

- 2026-11-30 — Initial non-normative transformation plan prepared against ecosystem main baseline `efafee46e03a58b64d4a7c64d9290f3ab206354b` and standards main baseline `5ef28537b8d076dd9548b86ca53819d869a34d1aa`. Existing architecture artifacts and open PRs identified; no approved standard, implementation SSOT, registry, validator or CI policy modified.


## 16. Initial layer crosswalk (mapping only; no renumbering)

The following crosswalk makes the current model differences explicit. It is an analytical mapping, not a normative replacement and not proof that the mapped capabilities are implemented.

| Proposed target | Current Ecosystem ARCHITECTURE.md L0–L7 + X | Draft ATC-ECOSYSTEM-LAYER-ARCHITECTURE-001 L0–L10 / X1–X8 | Mapping disposition |
|---|---|---|---|
| Target L0 Hardware & platform | L0 System & Network (partial overlap; current L0 also includes OS/kernel/network runtime) | L0 Hardware & Compute + L1 Boot/Firmware/HAL | Split and narrow responsibility; boot/HAL boundary must be explicit |
| Target L1 ShivaCore | L0 System & Network (kernel included) | L2 ShivaCore Kernel & TCB | Extract kernel authority from the broader current L0 |
| Target L2 GlobusOS | L0 System & Network (OS included) | L3 GlobusOS + parts of L4 Desktop/UI | Separate OS services from kernel and desktop presentation |
| Target L3 KAI System Services | X cross-layer control plane; parts of L5 Protocol/Economic domains and L0 platform services | X2 Identity/Access, X5 Governance, X7 Observability, X8 Build/Release and selected L3/L10 service functions | Cross-cutting and service responsibilities must be separated; do not create a duplicate central service implementation |
| Target L4 Native execution & language runtimes | L3 Deterministic Execution / ATC-VM; parts of L7 developer-facing tooling | L6 ATC-VM/Smart Contracts + L7 Developer Platform/ATCLang | Split compiler/toolchain from VM execution and contract interfaces; preserve separate product identities |
| Target L5 A-TownChain | L2 Blockchain Core & Consensus | L5 A-TownChain Blockchain | Strong responsibility correspondence; state/finality/storage boundary remains explicit |
| Target L6 Aurora AI | L6 AI & Intelligence | L8 Aurora AI Platform | Strong responsibility correspondence; no consensus or canonical chain-state authority |
| Target L7 Genesis Engine | L7 Applications & User Experience (partial; current layer also includes other applications) | L9 Applications & Ecosystem (Genesis among several products) | Extract Genesis Engine as its own product domain; keep other applications separate |
| Target L8 Applications, products & digital economy | L5 Protocol/Economic domains + L7 Applications/UX | L5 Blockchain-adjacent services + L9 Applications & Ecosystem | Many-to-many mapping; assets, protocol services, marketplaces and user apps need distinct authority classification |
| Target L9 Developer, integration & operations | L7 integration is represented separately in ATC-STD-202/AD-026; X includes build/evidence controls | L7 Developer Platform + L10 Integration/Deployment/Ops + X6/X8 | Split developer toolchain from integration/deployment and governance evidence; no new implementation authority |

### 16.1 Required reconciliation rules

1. Preserve existing IDs and source revisions while the crosswalk is under review.
2. Do not automatically translate an old layer number into a new one; use explicit source-to-target mapping records.
3. A source component may map to multiple responsibility domains only where its distinct responsibilities are documented; the canonical implementation owner remains singular.
4. Distinguish product identity, repository classification, implementation path, runtime dependency and control-plane responsibility.
5. Where a current registry uses a normative layer field, do not change that field until the relevant standard and registry migration are approved.
6. Treat ambiguous mappings as UNRESOLVED; do not infer a mapping from repository name or diagram placement.
7. Recompute the crosswalk against live repository/registry sources before each approval gate; this table is anchored to the source revisions listed in this plan and can become stale.

### 16.2 Initial target-to-SSOT mapping disposition

| Target domain | Primary canonical source candidate | Current mapping confidence | Required next evidence |
|---|---|---|---|
| L0 Hardware/platform | `globus-os` platform/HAL and boot source; component-specific hardware drivers where separately owned | PARTIAL | Live source census of boot, firmware, HAL, drivers, Secure Boot, TPM, IOMMU and device support |
| L1 ShivaCore | `globus-os/modules/atc-shivacore/kernel/` | HIGH for ownership; implementation maturity not asserted | Exact source HEAD/tree/blob, syscall/IPC/capability contract and test evidence |
| L2 GlobusOS | `globus-os` | HIGH for ownership; implementation maturity not asserted | Exact source HEAD, userspace/service/driver inventory, boot and device matrix |
| L3 KAI system services | Distributed across existing canonical domains; no single new repository presumed | UNRESOLVED | Service catalog, owner per service, interface registry and deployment boundary |
| L4 ATC-VM | `a-townchain/components/vm` | HIGH for ownership | Exact VM source and ATCLang artifact/verifier contract; conformance vectors |
| L4 ATCLang | `atclang` | HIGH for ownership | Compiler/artifact formats, compatibility and source-to-bytecode conformance |
| L5 A-TownChain | `a-townchain` | HIGH for ownership | Exact chain/node/algorithm/VM composition and deterministic state/finality evidence |
| L6 Aurora AI | `aurora-ai` | HIGH for ownership | Runtime/tool/memory authority and safety contracts; exact model/runtime evidence |
| L7 Genesis Engine | `genesis-engine` | HIGH for ownership | Engine/editor/runtime source census, asset pipeline and Aurora integration contract |
| L8 Applications/economy | Existing application and product repositories, each retaining its own SSOT | PARTIAL | Per-product ownership, state authority, API contracts and release maturity |
| L9 Developer/integration/ops | `a-townchain-os` for ecosystem build/deploy integration; native developer tools remain with their canonical owners | PARTIAL | Toolchain/package/CI/deployment/update/recovery ownership and interface inventory |

“HIGH for ownership” means only that the canonical source assignment is established in the current project architecture baseline; it does not mean implemented, tested, CI_VERIFIED, E2E_VERIFIED or VERIFIED.


## 17. WP-00 live source audit — 2026-11-30

This section supersedes any earlier source-version assumptions in this draft. All refs below were re-read from the current default branches on 2026-11-30. Blob SHAs identify file contents; repository HEAD SHAs identify the inspected commit.

### 17.1 Core repository HEAD snapshot

| Repository | Default branch | Inspected main HEAD | Branch protection |
|---|---|---|---|
| `atc-standards` | main | `5ef28537b8d076dd9548b86ca53819d869a34d1aa` | enabled |
| `a-townchain-ecosystem` | main | `efafee46e03a58b64d4a7c64d9290f3ab206354b` | enabled |
| `globus-os` | main | `9ef59263216dc0fc54f0383fb6cc09b719e0e57c` | enabled |
| `a-townchain` | main | `bd79758a6045bef09472e2dc1fce98551f15fb04` | enabled |
| `atclang` | main | `516482abbfa93196ed44ed4c718d63ca43654d5f` | enabled |
| `aurora-ai` | main | `e05b172b9fe65a5fd7b5e27f8c77558422e67cf6` | enabled |
| `genesis-engine` | main | `3c2be8c11c00bf5b6a1a4de87760004e9c5d35ef` | enabled |
| `a-townchain-os` | main | `8dbbb5ddfad1c170b30f3307fd9a646426d05b97` | enabled |
| `a-townchain-os-docs` | main | `35aa1492f947249ff680b4e0a42f6c1105c7467e` | enabled |

This is an eight-core-repository plus governance-docs snapshot, not yet the complete organization-wide 26-active-repository source census. All listed repositories were readable and the connected account had push/admin permissions; no branch protection was changed.

### 17.2 Normative authority register — exact current files

| Authority | Current main revision | Exact file blob | Live finding |
|---|---|---|---|
| ATC-ARCH-001 | `atc-standards@5ef28537...` | `62f2fd44fc0db115ba30f5bc9f216b7c0a36d276` | APPROVED v1.0.0. Defines KAI-OS as the umbrella architecture, not a separate OS/repository/product. Its six-item core-technology list and legacy repository labels require reconciliation with the seven-pillar model and migrated implementation SSOTs. |
| ATC-ARCH-002 | `atc-standards@5ef28537...` | `e3e7f94846c92b47442464f38e0615d763496813` | APPROVED v1.0.0, effective 2026-11-17. Desktop-layer architecture is normative. Its own approval record says ACTIVE is not declared and implementation evidence remains incomplete. |
| ATC-ARCH-002 approval | `atc-standards@5ef28537...` | `ec5335ce05c1cc4dc678af4da0a50ecca6fc1c52` | Owner approval plus Technical, Security and Architecture PASS evidence; explicitly says approval is not implementation readiness. |
| ATC-STD-000 | `atc-standards@5ef28537...` | `a2487b18b76d93445d388fde1655c5681b2a2e51` | Live file is APPROVED v1.3.1. SCR-0141's source register still states v1.3.0; the SCR evidence register is stale and must be reconciled before its review. |
| ATC-STD-202 | `atc-standards@5ef28537...` | `3e3cdd80109d9508cf7a8791f813965454c74972` | APPROVED v1.2.0. Normative repository classification refers to AD-026 L0–L7. |
| ATC-STD-204 | `atc-standards@5ef28537...` | `912d80e3957213f9f6b930b188cd558e62f3a658` | APPROVED v1.0.0. `dependencies.yaml` and `interfaces.yaml` are the canonical repository-edge and interface registries. |
| SCR-0141 | `atc-standards@5ef28537...` | `4bf7367375d2f4d2cf27674af4200e9e3b34a6df` | File decision remains PENDING. It explicitly marks SCR-0141's identifier provisional pending Owner validation; the absence of an identifier collision is not allocation proof. |
| AD-026 | `a-townchain-os-docs@35aa1492...` | `b36a41125c1940203236d7d7e4bbaffeaf5798f5` | RESOLVED/VERBINDLICH Owner decision dated 2026-09-07. It specifies a sequential build/gate hierarchy, not merely a diagram. |

**Critical SCR clarification:** Standards PR #119 is MERGED (merge commit `af98f5e3766db99f33497c1044b0521dea8c7593`), but the merged SCR-0141 file still records PENDING and a provisional identifier. PR merge status is not the Owner decision and does not approve the proposed reconciliation. SCR-0141 must not be represented as decided.

### 17.3 Existing target models — corrected inventory

The initial crosswalk in §16 was incomplete because it did not explicitly include the target-state model already documented in the repository. The following models coexist and must all be reconciled:

| Source | Exact blob SHA | Current model / state | Authority treatment |
|---|---|---|---|
| `ARCHITECTURE.md` | `ea3a93cdb6f66eb33caf8fd7715e184fd524b27e` | ACTIVE master architecture; L0–L7 responsibility domains + X; explicitly not a mandatory runtime order | Existing ecosystem master architecture; its relationship to normative AD-026 and ATC-ARCH standards requires an authority decision |
| `ATC-ECOSYSTEM-LAYER-ARCHITECTURE-001.md` | `0c9c4e2d811125131011c1bec68aae744f620b0a` | v0.4.0 DRAFT; L0–L10 + X1–X8 | Proposed detailed layer registry model, not normative |
| `ATC-LAYER-REGISTRY-001.yaml` | `045a45098f51408b6fb99e75639afc997d733eb0` | DRAFT; L0–L10 + X1–X8 | Current registry draft; not an approved taxonomy |
| `ATC-LAYER-MAPPING-001.yaml` | `3f58d6a9b0e3ed794e75bd84b2f08d6028363693` | DRAFT component-to-layer mapping | Mapping projection; not normative |
| `ATC-ECOSYSTEM-TARGET-STATE-001.md` | `251e2d0cb1063f9f4f84694dca1a47f42323162a` | DRAFT / NOT VERIFIED; target L0–L9 + X0–X36 | Existing planning target. It explicitly says registry remains L0–L10 + X1–X8 and migration/approval are pending |
| `ATC-ECOSYSTEM-REPOSITORY-STRUCTURE-001.md` | `0fe2de33098e089aa28ca20c266d89fc24b2ca3a` | PROPOSED / NOT VERIFIED; preserves L0–L7 + X master model | Repository organization proposal, not authority to change SSOTs |
| `ATC-CATALOG-TAXONOMY-001.json` | `62eb918896b09bac414c8d9bda0b7bc53c7131f5` | PROPOSED_NOT_SOURCE_VERIFIED | Taxonomy metadata only; explicitly separate from layer and implementation ownership |
| `ATC-DEPENDENCY-GRAPH-001.json` | `6b7e988bec8b0be26fd6bde581db05f6e437f764` | DRAFT, generated 2026-10-12 | Historical derived graph; its provenance pins standards main `dc0ff69d8f1abb4bc4ba7a409d5bad20cf5e8f41`, not current main `5ef28537b8d076dd9548b86ca53819d869a34d1aa`. It must be regenerated from current registries before use. |
| `ATC-7-SYSTEM-ARCHITECTURE-REVIEW-001.md` | `4cb72aab8543d1214bb320852d2e71d8ee806783` | DRAFT / RESIDUAL; two connected authority paths | Platform/OS and blockchain/deterministic execution are modeled separately; this is a useful candidate reconciliation, not an approval |

**Correction to §16:** L0–L9 + X0–X36 is not a newly invented target of this transformation. It already exists in ATC-ECOSYSTEM-TARGET-STATE-001 and is itself explicitly DRAFT / NOT VERIFIED. The target model in this document must be reconciled against it, including treatment of L10 and all existing X1–X8/X0–X36 identifiers. No layer registry is changed by this correction.

### 17.4 AD-026 — exact decision semantics

The live `a-townchain-os-docs/docs/DECISIONS_REGISTER.md` source records AD-026 as RESOLVED/VERBINDLICH. Its explicit order is:

`L0 atclang → L1 atc-shivacore → L2 aurora-ai → L3 a-townchain → L4 globus-os → L5 blockchain services → L6 genesis-engine/genesis-chronicles → L7 a-townchain-os`.

Each layer starts only after the previous layer reaches its gate. This is a binding build/gate decision in the current decision register. The seven independent product-pillar requirement and the layer responsibility taxonomies must therefore be represented as distinct models until the Owner decides the exact scope or revision of AD-026. Product independence does not, by itself, cancel the existing build/gate decision.

### 17.5 Registry and canonical ownership findings

| Item | Exact current source | Observed state | Transformation implication |
|---|---|---|---|
| Repository inventory/capabilities | `atc-standards/registry/repositories.yaml`, blob `81cb6898001804d9a1c774e302cf39248d7860fc` | Registry header reports 33 records; `layer_taxonomy_draft` is L0 language, L1 kernel, L2 AI, L3 blockchain, L4 OS, L5 services, L6 applications, L7 integration. | This taxonomy is explicitly DRAFT; do not treat it as approved merely because the repository inventory is canonical. Distinguish total registry records from the 26 active-repository scope stated in ATC-STD-202. |
| Repository dependency SSOT | `atc-standards/registry/dependencies.yaml`, blob `428e239ccba3e62a2f869c3eb8761ece61603cfa` | Current repository edges include `a-townchain` uses `atclang` and `atc-shivacore`; `globus-os` uses `atc-shivacore`; `aurora-ai` uses `atc-shivacore`; `a-townchain-os` uses `atclang`, `atc-shivacore`, `a-townchain`, `aurora-ai`. No `atc-vm` repository edge is declared. | This is the current repository-edge source, not the October derived graph. Do not invent a cross-repository ATC-VM edge where the VM implementation is inside the A-TownChain monorepo. |
| Interface SSOT | `atc-standards/registry/interfaces.yaml`, blob `fa9c4dcd91389c7a7bffeb161d5704d232ed70c0` | IFC-0001..IFC-0010 are present with status `seed`. IFC-0009 (ATVM) has no consumers. IFC-0008 lists `a-townchain-os` as a GlobusOS consumer, while the current dependency registry does not declare a matching GlobusOS → a-townchain-os repository edge. | Interface readiness is not established by registry presence. Reconcile the IFC-0008 consumer/edge mismatch and test-suite evidence under ATC-STD-204 before declaring integration verified. |
| ATC-VM runtime | `repositories.yaml` capability `vm_runtime`; current `a-townchain` tree | Runtime SSOT is `a-townchain/components/vm`; legacy `atc-vm` is a distinct specification/support capability and has no current consumer edge. | Separate VM runtime implementation ownership from VM specification/support ownership. The VM repository name must not create a duplicate runtime. |
| Consensus implementation | `repositories.yaml` capability `consensus`; SCR-0131 | Implementation is `a-townchain/components/algorithm`; `atc-algorithm` is a distinct capability candidate whose specification/governance meaning remains under SCR-0131 proposal. | Separate implementation authority from specification/governance authority; SCR-0131 remains PROPOSED and registry mutation is not authorized by this plan. |
| ShivaCore kernel implementation | `globus-os/ARCHITECTURE.md`, blob `b6209a535e9ba1def76ba102097854b3b3c46427`; `atc-shivacore/README.md`, blob `61bef10493254d9c851f6d2afee33ab701b217fa` | Active kernel source is `globus-os/modules/atc-shivacore/kernel/`; `atc-shivacore` describes itself as the kernel contract/specification and support repository, not a second active kernel implementation. | Keep one kernel implementation. Explicitly distinguish kernel contract/specification authority from kernel runtime implementation ownership in the capability/ownership mapping. The current generic `kernel` capability in repositories.yaml needs semantic review; do not silently rewrite it. |

**ATC-STD-204 interface note:** IFC-0008's consumer list and the repository dependency graph do not currently agree. This is an observed registry consistency issue, not permission to add an edge. The proper disposition is a separately reviewed registry/SCR correction with exact consumer and test evidence.

### 17.6 Additional normative impact discovered

ATC-ARCH-002 v1.0.0 was approved on 2026-11-17 and was not included in SCR-0141's initial affected-source list. Because the proposed transformation includes GlobusOS, desktop, session, package, update and user-facing application boundaries, ATC-ARCH-002 must be added to the impact assessment before any normative migration. Its approval record states that ACTIVE is not declared; it documents an approved architecture target, not completed desktop implementation.

ATC-STD-100 also maintains a separate language/protocol-layer taxonomy and explicitly says that its layer mapping does not rename the ecosystem layer model (AD-026). Language/compiler layers, repository build layers and system responsibility domains must therefore remain distinct axes in the crosswalk.

### 17.7 Related pull-request state — live on 2026-11-30

| PR | Repository | State | Head | Base | Disposition |
|---|---|---|---|---|---|
| #119 | atc-standards | MERGED | `84fe586d63fca02d4842513a26825d7632d2d4ef` | historical main | Merged SCR-0141 proposal text; does not decide the SCR |
| #120 | atc-standards | OPEN / DRAFT | `019e0fa71ed804932ce224913d4eef0b6ed94d60` | `af98f5e3766db99f33497c1044b0521dea8c7593` | SCR registry implementation proposal; no approval assumed |
| #138 | atc-standards | OPEN / DRAFT | `1da5e88162e196a021ef10aa59f70ac0e32d75d1` | `5ef28537b8d076dd9548b86ca53819d869a34d1aa` | SCR-0145 unified build proposal; must be reconciled with AD-026 and this transformation |
| #184 | a-townchain-ecosystem | OPEN / DRAFT | `538c8d9567897f821d3f541aad0b94d133e5f597` | `c83bf4e581f121f374f5d6619ceab20f97f9d1a1` | Layer/catalog work; base is behind current main and must be reconciled before reuse |
| #236 | a-townchain-ecosystem | OPEN / DRAFT | `3f700eaf860f5bd9e7d718eb9454b4d2874862c9` | `08df784788932df3f4392440b33b711a100c7a1f` | Seven building-block boundaries; base is behind current main |
| #240 | a-townchain-ecosystem | OPEN / DRAFT | `cdad6edbb1071ae6ec1c075e564ab9f604ad340e` | `40cf00e9620cc5c19b80e25a728c06a9afc5e42b` | Strategy baseline; base is behind current main |
| #257 | a-townchain-ecosystem | OPEN / READY FOR REVIEW | `611c3cfe21a5aab232bf5facf6e77373c634fb81` | `efafee46e03a58b64d4a7c64d9290f3ab206354b` | Strategic reverse-engineering dossier; coordinate and reuse after review, do not duplicate |
| #261 | a-townchain-ecosystem | OPEN / DRAFT | `54e45e5fe57101bd6fbf1030dbb2894bdf7090c1` | `efafee46e03a58b64d4a7c64d9290f3ab206354b` | This transformation plan |

PRs #184, #236 and #240 were created against earlier base commits. Their contents must be reviewed as candidate changes, not merged into the current target without a three-way reconciliation against current main.

### 17.8 PR #261 exact-HEAD CI observation

For PR #261 head `54e45e5fe57101bd6fbf1030dbb2894bdf7090c1`, GitHub reports 37 total check runs. The returned check-run page includes at least 13 failures, 14 successes, one neutral, one skipped and one in progress. Failures include Ecosystem contract tests, several Rust component jobs, Python/JavaScript project jobs, Rust manifests, A-TownChain Rust and Aurora tests. The connector did not expose the corresponding job logs in this audit, so no root cause is attributed to the documentation change.

**Disposition:** CI is not green and PR #261 remains Draft. Do not promote the PR to ready-for-review or claim CI_VERIFIED until all required checks are completed and failures have been inspected on the exact final HEAD.

## 18. WP-00 / WP-01 audit conclusions and corrective actions

1. **AD-026 is binding and sequential.** The product-pillar model must not be used to erase its build/gate semantics. Owner decision is required to narrow or revise AD-026.
2. **There are three materially different ecosystem layer models already documented:** L0–L7+X (ACTIVE master document), L0–L10+X1–X8 (DRAFT registry), and L0–L9+X0–X36 (DRAFT target state). The proposed L0–L9 model in this plan must be reconciled against all three, not treated as a fresh or approved model.
3. **ATC-ARCH-001 is normatively approved but its component labels are stale against migrated SSOT ownership.** KAI-OS umbrella terminology is consistent; the six-core list, Aurora OS naming and legacy ATC-VM/ShivaCore repository references need clause-level reconciliation.
4. **ATC-ARCH-002 is an additional approved architecture authority** and must be included in the impact matrix.
5. **Current dependency/interface registries are authoritative.** The derived October graph is stale. IFC-0008 has an observed consumer/edge mismatch; IFC-0009 has no consumers; all interfaces currently carry seed status in the inspected registry.
6. **Kernel, VM and consensus require separate contract/specification versus implementation ownership fields.** Existing repository names and generic capability labels are not enough to determine runtime ownership.
7. **SCR-0141 is not decided.** PR #119 merge does not approve it; its ID remains provisional and its source register has an outdated ATC-STD-000 version.
8. **The organization-wide source census is not complete.** The current evidence covers eight core repositories plus the standards-docs repository and a set of architecture/registry sources; it does not yet include all active repositories, all symbols, all dependency consumers or all runtime contracts.

### Required next actions

- WP-00A: obtain/record Owner validation of SCR-0141 identifier and decision authority; update its source authority register to current ATC-STD-000 v1.3.1 and include ATC-ARCH-002.
- WP-00B: inspect current repository registry entries and all 26 active repository HEADs; distinguish active, frozen, archived and specification-only repositories.
- WP-01A: build a stable crosswalk across AD-026 build levels, ATC-STD-202 repository classifications, ATC-ARCH-001/002 normative system architecture, ecosystem L0–L7+X, L0–L10+X1–X8, L0–L9+X0–X36 and the seven product pillars.
- WP-01B: define contract/specification authority separately from runtime implementation SSOT for ShivaCore, ATC-VM and consensus, subject to existing SCRs and Owner approval.
- WP-01C: reconcile `dependencies.yaml` with `interfaces.yaml` and registered test suites; do not add or remove any edge before an approved SCR.
- WP-01D: inspect PR #138 SCR-0145 and PR #257 reverse-engineering dossier for overlapping work; coordinate rather than duplicate.
- WP-01E: inspect the failed PR #261 checks and update this PR only after the root causes and exact-HEAD rerun evidence are available.

No normative, registry, implementation, CI-policy or branch-protection change is authorized by these audit findings.


## 19. Traceability artifact and additional normative discrepancy

The requirement-level WP-01 baseline is maintained separately at:

- `docs/architecture/KAI-ARCH-SOLL-IST-TRACEABILITY-001.md`
- Document ID: `KAI-ARCH-SOLL-IST-TRACEABILITY-001`
- Version: `0.1.0`, DRAFT / NON-NORMATIVE / NOT VERIFIED
- Current blob after the 2026-11-30 update: `6b90cfe3fdc48dab941d855758a8af9ff236440c`
- Coverage: 48 current requirement records, expanded through WP-01 and WP-02

This matrix does not replace the canonical component/function catalog. It records architecture-level requirements, exact source authorities, current mapping/implementation/verification dimensions and required next actions.

### 19.1 ATC-STD-100 cross-taxonomy discrepancy

The live `ATC-STD-100 v2.0.0` source (blob `b3cb0b5d9c26a96f11446c44d13a6e517a6e32ff`) defines a mandatory Language Architecture L0–L8. It explicitly states that language layers are distinct from ecosystem layers, which is the correct separation of taxonomy axes. However, its migration note refers to the ecosystem model under AD-026 as L0–L12, while the current AD-026 decision-register entry defines L0–L7.

This is a further source-level inconsistency. It must be reconciled by clause-level review; this plan does not assume whether the L0–L12 reference is historical, superseded or erroneous. The language-layer model must not be used to renumber the ecosystem build or responsibility model.

### 19.2 Canonical monorepo source anchors

At the inspected A-TownChain main HEAD `bd79758a6045bef09472e2dc1fce98551f15fb04`:

- `components/vm/Cargo.toml` blob `3bc54580a25d6295922d453d6426cdace0742fe8` declares package `atc-vm`.
- `components/algorithm/Cargo.toml` blob `d5c4a423a461a86bf01026621bb8a462eefc18e2` declares package `atc-algorithm`.

These source anchors corroborate the monorepo implementation paths recorded in the repository registry. They do not prove full protocol conformance or VERIFIED maturity. The separate `atc-vm` and `atc-algorithm` repositories must be reconciled as specification/support authorities, not presumed to be competing runtime implementations.

### 19.3 Current PR branch after WP-00/WP-01 additions

The transformation PR now contains two controlled architecture artifacts:

1. This transformation plan.
2. The separate 24-record Soll-Ist traceability matrix.

Both remain DRAFT and non-normative. Their exact final commit and blob SHAs must be re-read after the last update; CI status must be checked against that exact branch head. The PR remains Draft until CI failures have been inspected and the crosswalk/Owner review package is complete.


## 17. WP-00 live source audit — exact evidence snapshot (2026-11-30)

This section supersedes any earlier coarse ownership inference where the live registry, migration record or source tree provides more specific evidence. Blob SHAs below identify file content; repository HEADs identify the inspected tree revision. Neither is an approval signature.

### 17.1 Inspected default-branch HEADs

| Repository | Default branch | Inspected HEAD |
|---|---|---|
| atc-standards | main | `5ef28537b8d076dd9548b86ca53819d869a34d1aa` |
| a-townchain-ecosystem | main | `efafee46e03a58b64d4a7c64d9290f3ab206354b` |
| globus-os | main | `9ef59263216dc0fc54f0383fb6cc09b719e0e57c` |
| a-townchain | main | `bd79758a6045bef09472e2dc1fce98551f15fb04` |
| atclang | main | `516482abbfa93196ed44ed4c718d63ca43654d5f` |
| aurora-ai | main | `e05b172b9fe65a5fd7b5e27f8c77558422e67cf6` |
| genesis-engine | main | `3c2be8c11c00bf5b6a1a4de87760004e9c5d35ef` |
| a-townchain-os | main | `8dbbb5ddfad1c170b30f3307fd9a646426d05b97` |
| atc-shivacore | main | `d817de2deccb348f7f3bc82eb13ec015992aa7b8` |

All eight originally scoped repositories and the additionally inspected `atc-shivacore` repository reported protected main branches in the live branch checks. This is a revision snapshot only; it is not an implementation maturity statement.

### 17.2 Normative and registry source fingerprints

| Source | Main blob SHA | Current observed meaning |
|---|---|---|
| ATC-ARCH-001 v1.0.0 | `62f2fd44fc0db115ba30f5bc9f216b7c0a36d276` | Normative KAI-OS architecture; six core technologies; ShivaCore, ATC-VM, ATCLang and other role definitions |
| ATC-ARCH-002 v1.0.0 | `e3e7f94846c92b47442464f38e0615d763496813` | Normative GlobusOS desktop profile and single-authority rules |
| ATC-STD-202 v1.2.0 | `3e3cdd80109d9508cf7a8791f813965454c74972` | Normative repository classification and AD-026 dependency direction |
| ATC-STD-204 v1.0.0 | `912d80e3957213f9f6b930b188cd558e62f3a658` | Normative dependency/interface registry, declared edges, registered interfaces and DAG requirement |
| registry/repositories.yaml | `81cb6898001804d9a1c774e302cf39248d7860fc` | Repository identity, classification, canonical mapping and migration annotations |
| registry/dependencies.yaml | `428e239ccba3e62a2f869c3eb8761ece61603cfa` | Declared repository-level `uses:` edges |
| registry/interfaces.yaml | `fa9c4dcd91389c7a7bffeb161d5704d232ed70c0` | Interface IDs and provider/consumer records; observed entries are still `seed` |
| SCR-0141.md | `4bf7367375d2f4d2cf27674af4200e9e3b34a6df` | PENDING reconciliation proposal; SCR identifier explicitly provisional pending Owner validation |
| a-townchain-os-docs/docs/DECISIONS_REGISTER.md | `b36a41125c1940203236d7d7e4bbaffeaf5798f5` | AD-026 recorded RESOLVED/VERBINDLICH with explicit sequential order |

### 17.3 ShivaCore identity, specification repository and physical implementation path

The source evidence requires three separate concepts to be recorded; the previous one-line ownership mapping was insufficient.

1. **Normative role identity:** ATC-ARCH-001 §3 names ShivaCore as the kernel and lists `atc-shivacore` as its repository. ATC-STD-202 classifies `atc-shivacore` as CORE/OS, R4, L1.
2. **Repository content observed at inspected HEAD:** `atc-shivacore` (`d817de2deccb348f7f3bc82eb13ec015992aa7b8`) contains architecture/specification documents, a security module, tools and an SDK. Its recursive tree did not show a kernel crate or kernel source tree. Its `ARCHITECTURE.md` blob is `1bfa4d066af43a036ac726a3b24f2939cc739cd8` and describes a reusable, OS-neutral microkernel contract.
3. **Physical active kernel implementation observed:** `globus-os` at `9ef59263216dc0fc54f0383fb6cc09b719e0e57c` contains `modules/atc-shivacore/kernel/Cargo.toml` (blob `9043f13a948d55e9e039524b6cdb97b7801d69c7`) and `modules/atc-shivacore/kernel/src/lib.rs` (blob `4752af44d3552e49ba60b3cf7870642257124687`). The GlobusOS migration inventory explicitly labels `modules/atc-shivacore/kernel/` as Kernel-Source-of-Truth; its own blob is `f2ba4276e5d965bd2c885caf92345e139a4f197d`.

**Disposition:** the architecture identity/specification owner and the physical implementation path must not be collapsed into a single repository-name field. The current registry/standard classification and the observed source placement are not fully aligned. Until an authoritative ownership/migration record resolves this, record:
- component identity/specification owner: `atc-shivacore` (subject to registry/ownership validation);
- observed active kernel implementation path: `globus-os/modules/atc-shivacore/kernel/`;
- implementation SSOT status: source-backed in GlobusOS; cross-repository ownership alignment remains RESIDUAL;
- no kernel implementation in `atc-shivacore` is inferred from its name or architecture specification;
- archived copies in `a-townchain/docs/archive/` are historical evidence, not active implementation SSOTs.

This distinction preserves the existing source-of-truth implementation path without silently rewriting the normative repository classification.

### 17.4 Blockchain monorepo migration — specification versus runtime implementation

The live `registry/repositories.yaml` distinguishes a named VM specification domain from the VM runtime implementation:
- `vm_specification` references `atc-vm`;
- `vm_runtime` maps to `a-townchain`, with canonical path `a-townchain/components/vm` and the old `atc-vm` source repository frozen/reference-only after SCR-0127;
- `consensus_algorithm` references the `atc-algorithm` domain;
- `consensus` runtime maps to `a-townchain/components/algorithm`;
- wallet maps to `a-townchain/components/wallet`, with `atc-wallet` recorded archived.

The current `a-townchain/main` recursive tree confirms active paths `components/vm`, `components/algorithm` and `components/wallet`, including Cargo manifests and Rust source files. For example:
- VM architecture blob: `6d0d4bd41a0034cf3dfcbb5a63239861ab76e876`;
- algorithm architecture blob: `938e34c7f79c5e9d5e518ecb081ea1d23a029980`;
- wallet architecture blob: `2c6f605b9066168307db8d3c2c46106bf7361db8`.

The monorepo migration PR #22 is MERGED at merge commit `1056601ed8bf068077934d46d8da1229cbac8e04`, and reports a 13-component subtree import. However, the PR title/body references SCR-0126 while the current repository registry annotations reference SCR-0127. That identifier discrepancy must be reconciled against the actual approved SCR and migration manifest; do not silently normalize it.

**Disposition:** retain the user's existing monorepo SSOT paths for VM runtime, consensus runtime and wallet. Treat old source repositories, specification identities and runtime implementation paths as distinct records. Verify exact source/consumer dependencies before promoting any edge.

### 17.5 AD-026 and the repository registry are different authority dimensions

The live AD-026 entry in `a-townchain-os-docs/docs/DECISIONS_REGISTER.md` records this binding sequence:

`L0 atclang → L1 atc-shivacore → L2 aurora-ai → L3 a-townchain → L4 globus-os → L5 services → L6 genesis-engine/genesis-chronicles → L7 a-townchain-os`.

Each layer starts only after the previous layer reaches its gate. This is an explicit Owner decision dated 2026-09-07, not merely an inferred graph.

The current `registry/repositories.yaml` also labels `layer_taxonomy_draft` as DRAFT pending ATC-STD-LAYER-001, while ATC-STD-202 §6 and AD-026 still state binding L0–L7 directionality. This creates a semantic governance distinction:
- AD-026 sequence is a binding build-readiness / gate sequence unless the Owner changes its scope.
- `registry/repositories.yaml` is the canonical repository mapping and includes migration/status details.
- the `layer_taxonomy_draft` field is explicitly not a finalized replacement layer taxonomy.
- a responsibility-layer or product-pillar map cannot replace the AD-026 sequence or create dependency edges.

The reconciliation must explicitly determine whether the layer number in each registry row means build gate, repository classification, responsibility domain or runtime dependency. Until then, layer-number-based automated transformations are BLOCKED.

### 17.6 Dependency/interface registry readiness findings

The current dependency registry declares, among other edges:
- `atclang` → `atc-shivacore`;
- `atc-shivacore` → `a-townchain`, `aurora-ai`, `globus-os` and other consumers;
- `a-townchain` → contract/SDK/node consumers;
- `genesis-engine` → SDK;
- `a-townchain-os` → ATCLang, ShivaCore, A-TownChain and Aurora.

The current interface registry marks IFC-0001 through IFC-0010 as `seed`; its header says the required interface test suites are still to be supplied before promotion to active. ATC-STD-204 requires registered interfaces and integration tests for provider→consumer edges.

**Finding:** the existence of registry entries does not establish operational interface conformance. The graph also still lists legacy repository identities such as `atc-vm` and `atc-algorithm` as frozen references while runtime implementation has migrated into `a-townchain/components/*`. The next audit must validate the registry-to-manifest-to-code path and establish whether the current graph edges are semantically correct for the migrated monorepo.

No dependency edge or interface entry is changed by this plan.

### 17.7 Corrected source-of-truth mapping status

| Capability | Normative / registry identity | Observed physical implementation path | Current disposition |
|---|---|---|---|
| ShivaCore kernel | `atc-shivacore` component identity in ATC-ARCH-001 / ATC-STD-202 / registry | `globus-os/modules/atc-shivacore/kernel/` | RESIDUAL: identity/specification owner vs implementation location must be reconciled |
| GlobusOS | `globus-os` | `globus-os/` | Ownership mapping established; runtime maturity assessed separately |
| ATC-VM specification | `atc-vm` domain | specification repository and references | Separate from runtime SSOT |
| ATC-VM runtime | registry maps canonical runtime to `a-townchain` | `a-townchain/components/vm/` | Ownership/path confirmed by registry and live tree |
| Consensus specification/domain | `atc-algorithm` identity | specification/domain repository | Separate from migrated runtime implementation |
| Consensus runtime | registry maps canonical runtime to `a-townchain` | `a-townchain/components/algorithm/` | Ownership/path confirmed by registry and live tree |
| Wallet | `a-townchain` canonical monorepo | `a-townchain/components/wallet/` | Ownership/path confirmed; old `atc-wallet` recorded archived |
| ATCLang | `atclang` | `atclang/` | Normative identity and repository align |
| Aurora AI | `aurora-ai` | `aurora-ai/` | Normative identity and repository align |
| Genesis Engine | `genesis-engine` | `genesis-engine/` | Normative/registry identity and repository align |
| Ecosystem integration | `a-townchain-os` | `a-townchain-os/` | Build/integration role; not a component implementation authority |
| Ecosystem control plane | `a-townchain-ecosystem` | `a-townchain-ecosystem/` | Audit/catalog/evidence aggregation; not normative or component SSOT |

### 17.8 WP-00 closure state

WP-00 is **PARTIALLY COMPLETE**, not closed:
- [x] Current default-branch HEADs captured for the nine repositories listed above.
- [x] Primary normative architecture and repository standards re-read.
- [x] Repository, dependency and interface registries re-read.
- [x] AD-026 source text and merge evidence for the blockchain monorepo migration inspected.
- [x] Physical kernel and blockchain component paths confirmed from recursive source trees.
- [ ] SCR-0141 identifier allocation and Owner validation resolved.
- [ ] AD-026 containing commit provenance and separate Owner approval/signature artifact captured if required by the approval package.
- [ ] All repository `.atc/ownership.yaml`, `.atc/repository.yaml`, manifests and Cargo/workspace dependencies reconciled against registry records.
- [ ] All registry edges traced to actual provider/consumer imports and registered interface test suites.
- [ ] SCR-0126 vs SCR-0127 migration reference discrepancy resolved.
- [ ] Full 26-active-repository inventory and archive/freeze state independently verified against current organization data.

### 17.9 New residual/blocker records

| ID | Finding | Severity | State | Closure evidence |
|---|---|---|---|---|
| KAI-WP00-001 | ATC-ARCH-001/ATC-STD-202 classify ShivaCore under `atc-shivacore`, but active kernel source is physically in GlobusOS | P0 architecture/ownership | RESIDUAL / migration blocked | Owner-approved identity-vs-implementation mapping, ownership files and exact-SHA evidence |
| KAI-WP00-002 | `atc-shivacore` repository tree has specs/SDK/tools/security modules but no kernel crate; repository name alone cannot establish implementation SSOT | P0 source-of-truth | RESIDUAL | Component/path census and approved source ownership record |
| KAI-WP00-003 | AD-026 sequence, ATC-STD-202 directionality and draft registry layer taxonomy have distinct semantics | P0 governance | BLOCKED for layer renumbering | Owner decision and governed semantic crosswalk |
| KAI-WP00-004 | Interface registry IFC-0001..IFC-0010 remains `seed`; required integration test suites not evidenced as active | P0 integration | BLOCKED for interface conformance claim | Test suites, provider/consumer CI evidence and approved status transition |
| KAI-WP00-005 | Dependency registry still contains migrated/frozen legacy repository identities and may not model actual monorepo consumer edges completely | P0 dependency governance | RESIDUAL | Exact registry-to-manifest-to-code edge audit and approved SCR |
| KAI-WP00-006 | Monorepo migration is merged, but PR #22 title references SCR-0126 while registry references SCR-0127 | P1 governance traceability | RESIDUAL | Approved migration SCR and manifest/decision record cross-reference |
| KAI-WP00-007 | SCR-0141 is PENDING and explicitly provisional pending Owner validation of identifier allocation | P0 governance | BLOCKED for normative progression | Owner validation and authoritative SCR allocation evidence |



## 18. WP-01 traceability artifact and current PR validation

The companion requirement-level matrix is maintained separately so the transformation plan remains the governance/execution framework and the matrix remains the row-level evidence register.

**Companion artifact:** `docs/architecture/KAI-ARCH-SOLL-IST-TRACEABILITY-001.md`  
**Status:** DRAFT / NON-NORMATIVE / NOT VERIFIED.  
**Current matrix blob:** `332fa8ada8ff0c1a5fb4a27784546851ac856ce7`.

The matrix currently records 28 requirement rows. Its scope is an initial baseline, not a complete organization-wide census. It distinguishes mapping, implementation, verification and authority lifecycle so that a normative approval is never misreported as implementation maturity.

### 18.1 PR #261 current exact-HEAD validation snapshot

At the latest check-run inspection for PR #261 head `6c5f0a9c5ec74ddb87c37bf126131881599db1a8`, GitHub returned 37 check runs:

| Result | Count |
|---|---:|
| Failure | 12 |
| Success | 13 |
| Neutral | 1 |
| Skipped | 1 |
| In progress | 3 |
| Queued / not yet completed | 7 |
| Total | 37 |

The PR remains OPEN / DRAFT / NOT MERGED. The PR contains two documentation files: this transformation plan and the companion traceability matrix. No component implementation, normative standard, registry, workflow or branch-protection policy was modified by these documentation commits.

### 18.2 Failure evidence inspected

The following failure causes are directly visible in job logs. They are reported as observed failures on the PR merge commit, not automatically attributed as regressions introduced by the documentation-only diff.

| Gate / job | Observed failure | Classification |
|---|---|---|
| `repository-integrity` | Fixed component loop fails on `MISSING components/globus-os` | Workflow expectation / component inventory mismatch; intended layout contract unresolved |
| `python-projects` | Ruff reports multiple project findings, including 183 errors in one scanned project and 22 in another | Existing Python quality findings; exact ownership/remediation must be assigned |
| `a-townchain-rust` | Determinism gate reports five non-allowlisted clock/non-determinism findings across kernel security, engineering tools and Genesis tooling | Determinism policy/scope finding; classify each path before any allowlist or code change |
| `a-townchain-python` | Determinism gate reports 43 wall-clock/random findings in Genesis Chronicles contracts and engine | Determinism policy/scope finding; consensus/contract path classification required |
| `rust-components (atc-indexer)` | `cargo metadata` cannot find `components/atc-indexer/Cargo.toml` | Stale or mismatched component path in workflow matrix after migration |
| `rust-components (a-townchain-vm)` | Rustfmt reports formatting diffs in VM E2E tests | Component-owned formatting residual |
| `rust-components (atc-mining)` | Rustfmt reports formatting diffs in mining reward code | Component-owned formatting residual |
| `rust-components (atc-node)` | Rustfmt reports formatting diffs in node integration tests | Component-owned formatting residual |
| `rust-components (atc-governance)` | Rustfmt reports formatting diffs across governance source files | Component-owned formatting residual |
| `aurora-tests` | Vitest cannot start multiple fork workers in atc-aistudio tests | Test-runner/worker execution failure; root cause not yet isolated |
| `Ecosystem contract tests` | Job exits with code 101; captured excerpt does not yet isolate the failing assertion/panic | Unresolved; full failure context and exact failing test required |

The failed gates are not repaired by changing the architecture document. The appropriate owning repositories and CI workflow definitions must be audited separately. No automatic formatting, allowlist, workflow-matrix or test-runner edits are authorized by WP-01.

### 18.3 Immediate CI and evidence actions

1. Preserve the current failing logs as evidence tied to the exact PR merge/head SHA.
2. Obtain the full failing test output for `Ecosystem contract tests` and the remaining failed `a-townchain-python` job before assigning a root cause.
3. Compare the component-path inventory consumed by `repository-integrity` and Rust workflow matrices with the canonical repository and monorepo registries.
4. Route code formatting and Python lint findings to their canonical component owners; do not make cross-repository cleanup commits in this architecture PR.
5. Review determinism findings against the actual deterministic TCB/consensus/contract scope; do not blanket-allow wall-clock or randomness.
6. Re-run all affected checks only after the relevant owners resolve their findings. Every result must bind to the new exact head.
7. Keep PR #261 in Draft until Technical, Security and Architecture reviews, WP-00 closure and the source-to-source crosswalk are complete.

### 18.4 Updated WP-01 disposition

- [x] Initial 28-row requirement-level matrix created and linked as a companion artifact.
- [x] Normative source and exact blob references added for the primary architecture and repository standards.
- [x] AD-026 binding sequence represented separately from product and responsibility taxonomies.
- [x] Kernel specification identity and physical implementation path separated.
- [x] VM/consensus specification and runtime implementation roles separated.
- [x] Current PR #261 check-run state refreshed on the latest observed head.
- [x] Representative failed job logs inspected and root-cause categories recorded.
- [ ] Complete requirement decomposition across all ten target responsibility domains.
- [ ] Verify every matrix source commit SHA in addition to its blob SHA.
- [ ] Close all 12 failed check runs or formally disposition non-blocking checks with owner-approved evidence.
- [ ] Complete registry-to-manifest-to-code trace for every declared repository dependency.
- [ ] Resolve SCR-0141 identifier and normative decision state.
- [ ] Obtain Technical, Security, Architecture and Owner decisions before normative migration.

**Current WP-01 state: PARTIALLY COMPLETE / RESIDUAL.** The traceability baseline exists, but complete coverage, exact-SHA implementation evidence, owner decisions and passing applicable gates are not yet established.


## 19. Latest PR-head refresh (2026-11-30)

The PR head advanced after the previous validation snapshot. The following values describe the immediately preceding head before this two-file evidence refresh; all prior failures remain historical evidence for their exact prior heads only.

| Field | Latest observed value |
|---|---|
| PR | #261 — OPEN / DRAFT / NOT MERGED |
| Base branch / SHA | `main` / `efafee46e03a58b64d4a7c64d9290f3ab206354b` |
| Pre-refresh head SHA | `ec91930d1329921c559283834bf37fafa0c61510` |
| Changed files | 2 |
| Additions / deletions | 887 / 0 |
| Pre-refresh check-run count | 28 |
| Queued | 28 |
| In progress | 0 |
| Completed conclusions | 0 at the pre-refresh poll |

The pre-refresh check-run poll did not yet contain a completed result. This evidence refresh itself creates a new PR head and triggers a new check-run set. Therefore:
- do not mark the latest head CI_VERIFIED;
- do not treat prior-head failures as failures of the latest head until its own checks complete;
- do not treat the absence of completed failures as PASS;
- keep the PR Draft and unmerged.

The traceability matrix is refreshed to 28 requirement rows in the same atomic documentation update as this section. Its new blob SHA is captured in the post-commit verification record.

**Current state:** WP-00 PARTIALLY COMPLETE; WP-01 PARTIALLY COMPLETE; normative transformation BLOCKED pending owner/governance decisions and exact-SHA evidence closure.


## 20. Additional cross-standard taxonomy and product-identity conflicts

Two further conflicts are confirmed directly from the current approved standards and decision register. They are semantic conflicts, not permission to change product naming or layer identifiers unilaterally.

### 20.1 ATC-STD-100 language layers versus AD-026 ecosystem layers

- ATC-STD-100 v2.0.0 (APPROVED), blob `b3cb0b5d9c26a96f11446c44d13a6e517a6e32ff`, defines language/technology layers L0–L8.
- Its §6 migration note explicitly says the ecosystem layer model in AD-026 is L0–L12 and that the two layer systems are distinct.
- The current AD-026 decision register, blob `b36a41125c1940203236d7d7e4bbaffeaf5798f5`, records a binding ecosystem sequence L0–L7.

**Finding:** the statement “AD-026, L0–L12” in ATC-STD-100 does not match the live AD-026 decision register's L0–L7 sequence. It must not be assumed to be a harmless typo or used to extend AD-026. The language-layer L0–L8 model remains distinct from ecosystem build gates and proposed responsibility domains.

Disposition: `KAI-WP00-008` — P0 governance/terminology residual; Owner and Standards Governance must decide whether ATC-STD-100 contains a stale reference and whether a governed correction is required.

### 20.2 Aurora OS versus Aurora-AI product identity

ATC-ARCH-001 v1.0.0, blob `62f2fd44fc0db115ba30f5bc9f216b7c0a36d276`, names the AI platform “Aurora OS” in its component table and diagrams, while the current product repository and KAI target use the product identity “Aurora AI” / `aurora-ai`.

This is a naming/scope reconciliation issue. It does not create a second operating system and does not change Aurora's independence from ShivaCore, GlobusOS or A-TownChain.

Disposition: `KAI-WP00-009` — P1 normative terminology residual; record the intended canonical display name and scope through the existing standards/Owner change process. Until approved, quote the normative source name when describing ATC-ARCH-001 and use Aurora AI only as the current product identity label.

### 20.3 SCR-0141 affected-source completeness

The live SCR-0141 source list does not include the separately approved ATC-ARCH-002 v1.0.0, despite its normative desktop architecture requirements affecting the proposed GlobusOS/application responsibility boundaries. SCR-0141 also records ATC-STD-000 v1.3.0, while current standards main is v1.3.1.

The ATC-ARCH-002 Owner approval record (`approval/APPROVAL-DECISION-2026-11-17-001-ATC-ARCH-002.md`, blob `ec5335ce05c1cc4dc678af4da0a50ecca6fc1c52`) confirms APPROVED / normative and explicitly says ACTIVE is not declared; it records 7/32 covered, 13 partial and 12 not covered.

Disposition: `KAI-WP00-010` — P0 change-impact completeness residual; add ATC-ARCH-002 and refresh ATC-STD-000 version references through the existing SCR review process. Do not edit the approved desktop standard directly.

### 20.4 Pull-request identity correction

The traceability record's PR #138 reference belongs to `A-TownChain-Okosystems/atc-standards`, not `a-townchain-ecosystem`. It is open, Draft, titled “docs(SCR-0145): KAI-OS unified build proposal”, with head `1da5e88162e196a021ef10aa59f70ac0e32d75d1` and base `5ef28537b8d076dd9548b86ca53819d869a34d1aa`. All PR references in the matrix must include repository identity, not only a PR number.

### 20.5 Latest pre-refresh check observation

Immediately before this two-file update, PR #261 head `9ab79051b19db239c51ac980485f25ccd2ffddb7` had three queued check runs and no completed conclusions. The update below advances the head and will trigger another check set; only the post-commit exact-head results can determine current CI status.



## 21. Expanded source crosswalk and normative migration authorization

The Owner has explicitly authorized the transformation scope to include changes to standards, governance, decision records, repository ownership and interface contracts where evidence demonstrates necessity. This authorizes preparation and execution of governed change packages; it does not convert an unapproved proposal into a normative standard or bypass the approval process defined by current ATC-STD-000 v1.3.1.

The detailed source authority, exact blob references, taxonomy crosswalk, ownership findings, registry discrepancies, proposed normative change packages and acceptance gates are recorded in:

- `docs/architecture/KAI-ARCH-SOURCE-CROSSWALK-001.md`
- Document ID: `KAI-ARCH-SOURCE-CROSSWALK-001`
- Status: DRAFT / NON-NORMATIVE / NOT VERIFIED

**Architecture decision for the transformation design:** do not introduce a fourth numbered L0–L9 taxonomy. Use independent product, responsibility, language/technology, repository-ownership and runtime-dependency models with typed mappings. A mapping must never imply a runtime dependency.

The crosswalk identifies ten open blockers KAI-XW-001..010. In particular:
- AD-026 is a binding L0–L7 sequential build/dependency decision; it cannot be silently reinterpreted as a responsibility-only taxonomy.
- ATC-STD-100 v2.0.0 defines language/technology L0–L8 but refers to AD-026 as L0–L12, inconsistent with the live decision register.
- The repository registry has a 31-versus-33 inventory inconsistency and conflates specification/component identity with runtime implementation locations.
- The interface registry has ten `seed` records and legacy/frozen/archived consumer names requiring code-level reconciliation.
- ATC-ARCH-002 is APPROVED but its own source says ACTIVE is not declared pending COM-ARCH-201..210 evidence.
- SCR-0141 is PENDING and its own content marks its identifier provisional; its ATC-STD-000 version reference is v1.3.0 while current standards main is v1.3.1.

**Disposition:** WP-01A–WP-01E are drafted at source-crosswalk level but remain open until the product map, live repository census, exact code dependency graph, owner decisions and standards change package are independently evidenced. No claim of normative or implementation verification is made.


## 22. SCR identity allocation constraint

The follow-up inspection of atc-standards PR #120 (SCR-0142 registry implementation) found that its proposed, not-yet-merged registry marks SCR-0141 as `CONFLICT / PROVISIONAL / PENDING`, SCR-0140 as reserved by open Draft PR #116, and SCR-0142 as reserved by open Draft PR #120. PR #119's merge introduced the SCR-0141 file but did not decide the request or validate its identifier.

Therefore no new SCR number is allocated by this transformation. KAI-NORM-01..08 remain change-package workstream identifiers, not SCR IDs. Any normative package using SCR-0141 must preserve its PROVISIONAL/CONFLICT state until explicit Owner validation is recorded and the canonical SCR registry is effective.


## 23. WP-02 code and workspace audit

The first read-only code/manifest pass is recorded in `docs/architecture/KAI-CODE-DEPENDENCY-AUDIT-001.md` (DRAFT / NOT VERIFIED).

Critical new findings:
- `components/node/Cargo.toml` has no ATC-VM dependency; its main loop runs a local `ConsensusEngine::devnet(3)` and `TxLedger`.
- Node-local validator/proposer/quorum code overlaps and diverges from `components/algorithm/src/selection.rs`.
- `ecosystem/integration` and `modules/atc-blockchain/kernel` are explicitly excluded from the root workspace; the integration test job invokes the excluded package by workspace package ID, explaining the current package-resolution failure.
- ATCLang subtree comparison: 141 shared files, 127 identical blobs, 14 changed blobs, plus 10 monorepo-only files.
- Genesis Chronicles subtree comparison: 92 shared files, 86 identical blobs, six changed blobs.
- apps/atc-node versus components/node: 44 shared paths, 32 identical blobs, 12 changed blobs; apps copy is excluded from the root workspace.
- ShivaCore's active kernel path is confirmed in GlobusOS; a-townchain-os StateStore/Snapshot remains distinct from canonical L1 state authority.

Disposition: WP-02 PARTIALLY COMPLETE. No code or manifest was changed. Ownership, dependency and FV-002 remediation require normative decisions and exact-SHA conformance work.


## 24. Umbrella snapshot freshness and CI authority

The read-only comparison of `a-townchain-ecosystem/components/*` against canonical source `main` shows measurable subtree drift. The full results are in `KAI-CODE-DEPENDENCY-AUDIT-001.md` §16.

Critical additions:
- a-townchain umbrella subtree: 4,101 files versus 11,444 in source; 4,034 identical, 67 changed shared blobs, 7,343 source-only.
- ATCLang, Aurora AI and Genesis Engine subtrees also contain changed/missing files; ShivaCore subtree is byte-identical in the compared tree.
- The umbrella root workspace still builds `components/atc-node`, `components/atc-mining` and `components/atc-wallet`, while the monorepo migration manifest marks atc-node frozen and atc-mining/atc-wallet archived.
- The subtree sync workflow is manual-dispatch and pushes directly to main; no per-component current sync SHA is recorded.
- CI runs on umbrella snapshot paths. Until freshness is verified, umbrella CI does not establish conformance of the current canonical implementation.

Disposition: CI evidence must be split into canonical-source tests and snapshot integration tests, with source HEAD and snapshot commit/blob relationship attached to every component result.


## 25. Node ownership conflict and CI coverage

The code audit now includes a direct conflict between:
- standalone atc-node README claiming canonical Node runtime ownership;
- a-townchain migration manifest marking atc-node FROZEN and migrated to `components/node`;
- a-townchain README saying imported standalone components remain SSOT;
- monorepo `components/node` README describing Node as a monorepo component.

The umbrella CI format matrix runs `components/atc-node` (the frozen standalone snapshot), not the migrated `components/a-townchain/components/node` package. Neither inspected Node Cargo manifest declares ATC-VM despite the Node README integration contract. Resolve one Node runtime SSOT and align CI before implementation migration.


## 26. Repository census reconciliation

The live GitHub census confirms 33 registry entries exist with default branch `main`: 26 are not GitHub-archived and seven are GitHub-archived. The registry `count: 33` is correct; its header comment "31 repositories" is stale. The seven archived flags match the seven ARCHIVE entries in the a-townchain migration manifest. Six FROZEN repositories remain unarchived on GitHub, so hosting archive state and governance lifecycle must remain separate fields.

The inventory count issue is therefore narrowed from an unknown repository-set mismatch to a stale header comment. Typed lifecycle/ownership and workspace membership reconciliation remain open.


## 27. PR #261 current CI disposition

At head `02272f40b37c91fa34d69dc8752c2224daf38176`, Repository Governance and Security Assurance are successful. Determinism Gate, Blockchain Core Integration, ATC Test Suite and Ecosystem Integration are failed; Ecosystem Release Readiness and CodeQL were still running at last observation. Exact run/job IDs and failure causes are in `KAI-CODE-DEPENDENCY-AUDIT-001.md` §20.

This PR is documentation-only; these failures are existing ecosystem snapshot/runtime gates and do not result from a code modification in this PR. They remain blockers for any readiness or verification claim.
