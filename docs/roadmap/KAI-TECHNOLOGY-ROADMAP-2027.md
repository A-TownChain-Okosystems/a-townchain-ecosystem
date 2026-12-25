---
document_id: ATC-KAI-TECH-ROADMAP-2027
title: KAI Technology Roadmap 2027
version: 1.2.0
status: PROPOSED
type: Non-normative planning document
normative_authority: atc-standards
implementation_authority: Canonical component repositories
planning_year: 2027
created: 2026-12-23
updated: 2026-12-23
---

# KAI Technology Roadmap 2027

> **Status: PROPOSED — planning targets, not delivery commitments.**
>
> This roadmap defines proposed 2027 sequencing and acceptance outcomes for the KAI technology ecosystem. Quarter assignments are planning windows, not guaranteed delivery dates or claims of current implementation status. Every milestone remains `PLANNED` until its acceptance criteria are demonstrated with current, exact-SHA evidence.

## 1. Purpose and governance boundary

The objective for 2027 is to move the KAI ecosystem from component-level development toward a coherent, testable and reproducible system with explicit security boundaries and end-to-end evidence.

This document is a planning view. It does not create normative technical requirements, change component ownership, authorize implementation work, or certify readiness.

The repository boundaries remain:

- `atc-standards` is the normative source of truth for standards and approved cross-component contracts.
- `a-townchain-ecosystem` is the integration, governance and evidence control plane. It is not a second implementation repository.
- Product implementation changes belong in their canonical source repositories.
- Imported subtree content is an integration snapshot, not an independent source of truth.
- The existing `control-plane/DELIVERY_REGISTRY.json` remains the machine-readable SSOT for delivery plans, milestone status, checkpoints and evidence references. This document must not become a competing status registry.
- The existing [KAI Ecosystem Master Completion Roadmap](../architecture/KAI-OS-MASTER-DEVELOPMENT-ROADMAP.md) remains the broader system completion and architecture-control document. This 2027 roadmap is its annual planning view, not a replacement.

## 2. Architecture and canonical ownership

| Domain | Responsibility | Canonical implementation repository |
|---|---|---|
| ShivaCore | Microkernel, TCB, memory, interrupts, SMP, syscall and capability boundaries | `globus-os/modules/atc-shivacore/kernel/` in `globus-os` |
| GlobusOS | Drivers, userspace, services, storage, networking, desktop and installer | `globus-os` |
| A-TownChain L1 | Node, consensus, ledger, RPC, wallet/SDK contracts and chain state | `a-townchain` |
| ATC-VM | Deterministic contract execution | `a-townchain/components/vm` |
| ATCLang | Language, compiler, standard library and toolchain | `atclang` |
| Aurora-AI | Model architecture, training, inference and agent/tool runtime | `aurora-ai` |
| Genesis Engine | Engine core, runtime, editor and creation tooling | `genesis-engine` |
| Genesis Franchise Factory | Production franchise/factory workflows | `genesis-franchise-factory` |

The canonical VM is `a-townchain/components/vm`; standalone `atc-vm` is not a second implementation target. The canonical wallet remains in `a-townchain/components/wallet`. No second kernel, VM, trainer, consensus engine, wallet or capability implementation is to be introduced through this roadmap.

**Architecture principle:** Standalone First · Native Implementation · Ecosystem Second. Catalog First, Implementation Second. CI-First Gate.

## 3. 2027 quarterly objectives

### Q1 — Stabilization and hardware foundations

- Complete and validate the existing ShivaCore MMIO mapping lifecycle and its resource ownership contract.
- Stabilize LAPIC/IOAPIC access, interrupt routing, SMP synchronization and cross-CPU TLB invalidation.
- Harden PCIe resource discovery, BAR validation, DMA ownership and the device-facing resource APIs.
- Establish repeatable QEMU regression coverage for mapping, unmapping, interrupt and device-resource lifecycle paths.

**Quarter exit target:** kernel/driver resource primitives have explicit lifecycle contracts, regression coverage and exact-SHA CI evidence. Real-hardware support is claimed only for configurations actually tested.

### Q2 — Storage, process model and language/runtime integration

- Advance NVMe and persistent storage through the canonical GlobusOS driver and storage layers.
- Integrate process and permission management with the existing ShivaCore syscall and capability model.
- Complete the ATCLang-to-canonical-ATC-VM execution path with versioned interfaces and conformance tests.
- Establish a native Aurora training pipeline and a controlled external GPU adapter path, subject to resource authorization.

**Quarter exit target:** persistent storage and process boundaries are testable; compiled ATCLang programs can be validated and executed by the canonical VM; the Aurora training path is reproducible at the pipeline level.

### Q3 — Platform integration

- Advance ATCFS, user/session management, package/service infrastructure and desktop integration.
- Demonstrate the wallet/SDK → node → consensus → canonical VM → state transition path.
- Execute controlled Aurora model training and evaluation runs when compute resources and approval are available.
- Integrate Genesis Engine and GFF workflows through explicit, versioned service boundaries.

**Quarter exit target:** selected cross-component workflows run end-to-end on pinned component SHAs, with partial coverage and residual gaps clearly reported.

### Q4 — Distribution, validation and release readiness

- Deliver an installer and reproducible boot/configuration workflow for supported targets.
- Validate Secure Boot/TPM integration design and implement only approved, testable scope.
- Expand the hardware compatibility matrix beyond emulation, where physical test systems are available.
- Complete ecosystem-wide security, recovery, reproducibility and end-to-end acceptance campaigns.

**Quarter exit target:** a release-readiness decision is supported by an evidence package. A release or production-ready claim is not implied by the quarter target itself.

## 4. Milestones

All milestone states below start as `PLANNED`. A quarter is a target window, not a due-date commitment.

### M01 — ShivaCore MMIO lifecycle

- **Target:** Q1
- **Owner:** `globus-os` (ShivaCore kernel path)
- **Dependencies:** canonical mapper contract; physical-address validation; page-table mutation and rollback semantics.
- **Scope:** registry-backed MMIO handles, mapping lifetime, cache-policy validation, safe volatile access, controlled unmapping and rollback.
- **Acceptance criteria:**
  1. Every active MMIO mapping is represented by a unique registry-owned handle.
  2. Physical ranges and address-width constraints are validated before mapping state changes.
  3. Cache policy and mapping attributes are checked against the resource contract.
  4. Access leases prevent use-after-unmap; teardown is ordered and failure-safe.
  5. Tests cover invalid ranges, overlap/conflict, duplicate release, rollback and lifecycle edge cases.
  6. Required CI and kernel regression checks pass on the exact candidate SHA.
- **Evidence:** source SHA, relevant blob paths, test results, workflow/run/job/step references and failure logs where applicable.

### M02 — LAPIC, IOAPIC and SMP interrupt stability

- **Target:** Q1
- **Owner:** `globus-os`
- **Dependencies:** M01; interrupt-controller ownership and CPU topology contracts.
- **Acceptance criteria:**
  1. LAPIC and IOAPIC MMIO access uses the canonical registry/lifetime contract.
  2. IOAPIC GSI masking and unmasking are serialized and safe during teardown.
  3. Unsupported register operations are explicitly rejected rather than writing undocumented registers.
  4. Cross-CPU TLB shootdown uses an IPI/acknowledgement barrier with timeout and failure semantics.
  5. SMP and interrupt regressions cover concurrent map/unmap and interrupt delivery.
  6. QEMU test profiles and exact-SHA CI evidence are recorded; physical hardware results are reported separately.
- **Evidence:** interrupt/SMP tests, QEMU logs, exact source SHA and workflow references.

### M03 — PCIe, DMA and IOMMU foundations

- **Target:** Q1–Q2
- **Owner:** `globus-os`
- **Dependencies:** M01, M02; PCI capability and resource contracts.
- **Acceptance criteria:**
  1. PCI configuration discovery rejects malformed or cyclic capability lists.
  2. BAR probing validates size, address type, alignment, overflow and address range.
  3. Resource conflicts are detected before mapping or device activation.
  4. DMA allocations carry explicit device/owner identity, size and lifecycle metadata.
  5. Device-authorized mapping is separated from privileged IOMMU administration.
  6. IOMMU behavior is marked `RESIDUAL` until hardware-backed isolation tests exist; software mocks do not count as hardware verification.
  7. Regression tests cover malformed BARs, overflow, collisions, unauthorized mappings and release.
- **Evidence:** PCI enumeration tests, BAR/DMA tests, exact SHA, CI and hardware/IOMMU evidence where available.

### M04 — NVMe and persistent storage

- **Target:** Q2
- **Owner:** `globus-os`
- **Dependencies:** **HARD BLOCKER: M01, M02 and M03 must all reach their applicable acceptance gates**; DMA lifecycle; interrupt and block-I/O contracts.
- **Acceptance criteria:**
  1. NVMe controller initialization validates capabilities and resource bounds.
  2. Queue and DMA memory lifetimes are explicit and safely torn down.
  3. Submission/completion paths handle timeouts, controller errors and queue exhaustion.
  4. Block I/O tests cover read/write boundaries, errors and reset/recovery.
  5. Persistent data survives a controlled restart and is validated by read-back.
  6. QEMU emulation and physical-device results are distinguished.
- **Evidence:** driver tests, storage integration tests, restart/recovery logs, exact source SHA and CI.

### M05 — GlobusOS process and permission model

- **Target:** Q2
- **Owner:** `globus-os` / ShivaCore kernel boundary
- **Dependencies:** stable syscall ABI, IPC, memory isolation and capability contracts.
- **Acceptance criteria:**
  1. Process lifecycle and address-space ownership are explicit.
  2. Existing syscall numbers remain compatible through a versioned ABI; no silent renumbering.
  3. Privileged operations require explicit capabilities and fail closed when authorization is absent.
  4. User/kernel boundary tests cover invalid pointers, permission failures and resource cleanup.
  5. Login/session identity is connected to authorization without bypassing kernel enforcement.
- **Evidence:** ABI compatibility tests, process/isolation tests, security review, exact SHA and CI.

### M06 — ATCLang to canonical ATC-VM execution

- **Target:** Q2
- **Owner:** `atclang` and `a-townchain` (canonical VM)
- **Dependencies:** normative bytecode/interface decisions in `atc-standards`; VM conformance suite.
- **Acceptance criteria:**
  1. Compiler output conforms to the approved, versioned bytecode contract.
  2. The canonical VM independently validates compiler output before execution.
  3. Golden vectors cover valid programs, invalid encodings, limits and failure semantics.
  4. Execution is deterministic across supported builds and test environments.
  5. State changes and rollback/error behavior are covered by integration tests.
  6. No second VM or competing runtime is introduced.
- **Evidence:** standard/SCR references, compiler and VM SHAs, golden-vector results and cross-repository CI evidence.

### M07 — A-TownChain end-to-end transaction path

- **Target:** Q3
- **Owner:** `a-townchain`
- **Dependencies:** **HARD BLOCKER: M06** for native ATCLang contract execution; approved transaction/signature/amount contracts; node and persistence readiness. Blockchain RPC, mempool and consensus tests may proceed earlier using versioned bytecode fixtures and a VM conformance harness, but this does not satisfy native-contract E2E.
- **Acceptance criteria:**
  1. A signed wallet/SDK transaction is submitted through the public node interface.
  2. Mempool validation, block production/validation and consensus are exercised.
  3. The canonical VM executes the transaction and commits a deterministic state transition.
  4. Finality and durable persistence are demonstrated independently.
  5. Restart recovery preserves the committed state and permits subsequent valid transactions.
  6. Multi-node tests cover agreement, invalid transactions and failure/recovery paths.
  7. Normative cryptographic or serialization conflicts remain blocked until resolved by the standards process; this roadmap does not choose a variant.
- **Evidence:** pinned component SHAs, transaction vectors, multi-node logs, state roots, finality and restart-recovery artifacts.

### M08 — Aurora native GPU training pipeline

- **Target:** Q2–Q3
- **Owner:** `aurora-ai`
- **Dependencies:** native Rust training architecture; dataset provenance; approved GPU/cloud budget and adapter contract. This is an independently schedulable workstream and does not block the OS/VM critical path.
- **Acceptance criteria:**
  1. The native Rust training architecture remains the training SSOT.
  2. External GPU/Hub services are adapters for compute, datasets or artifact transfer, not a second trainer authority.
  3. Training configuration, dataset identity, tokenizer version and artifact digests are recorded.
  4. Checkpointing, resume and deterministic metadata validation are tested.
  5. GPU-specific code is isolated behind a safe, reviewed adapter boundary.
  6. No paid GPU job, external publication or Hub push occurs without explicit authorization.
  7. Before a full run, compute capacity, dataset provenance/quality, tokenizer freeze and evaluation protocol are approved as explicit go/no-go gates.
  8. Training checkpoints at 25%, 50% and 100% of the planned token/step budget produce a signed decision record: observed loss/training stability, throughput, data-quality signals, checkpoint integrity, evaluation-slice results, compute remaining and continue/stop decision. A failed gate stops or replans the run; it is not deferred to Q4.
- **Evidence:** configuration SHA, dataset and artifact digests, training logs, adapter tests, checkpoint decision records and authorized job references.

### M09 — Aurora-LLM-1B model validation

- **Target:** Q3–Q4
- **Owner:** `aurora-ai`
- **Dependencies:** **HARD BLOCKER: M08 training pipeline acceptance**; model architecture and tokenizer freeze; evaluation dataset governance. No full model-validation claim before checkpoint provenance, resume and evaluation gates pass.
- **Acceptance criteria:**
  1. The trained artifact matches the approved Aurora architecture and parameter target.
  2. Tokenizer/model compatibility and checkpoint integrity are validated.
  3. Evaluation includes reproducible quality, safety, performance and regression metrics.
  4. Inference output is reproducible within explicitly documented numerical tolerances.
  5. Model provenance, training configuration and artifact digests are retained.
  6. A successful pipeline run alone is not described as proof of model quality or AGI/ASI capability.
  7. Before training begins, evaluation datasets, baseline metrics, acceptance bands and stop conditions are registered; at 25% and 50%, checkpoint reviews decide continue/revise/stop, and at 100% a final evaluation is required. These percentages refer to the approved training budget, not an assumed quality score.
  8. No quality, convergence or capability claim is made unless it is supported by the pre-registered evaluation protocol and independently reproducible results.
- **Evidence:** model/config/tokenizer digests, evaluation reports, checkpoint decision records, benchmark scripts/results and reproducible inference tests.

### M10 — Genesis Engine and GFF integration

- **Target:** Q3
- **Owner:** `genesis-engine` and `genesis-franchise-factory`
- **Dependencies:** stable runtime interfaces, asset/project formats and authorized service boundaries.
- **Scope split:** M10-Core is the Q3 integration gate; content-pipeline extensions and production feature expansion are optional follow-on scope and must not displace OS/VM stabilization.
- **Acceptance criteria (M10-Core):**
  1. Genesis Engine remains the runtime SSOT; GFF remains the production factory SSOT.
  2. Integration uses versioned interfaces and does not create a duplicate engine runtime.
  3. One minimal representative project can be created, built, executed and validated.
  4. GFF can consume and emit the agreed core interchange artifacts with traceable provenance.
  5. Failure handling and rollback are tested at integration boundaries.
- **Deferred optional scope:** expanded content pipelines, editor/authoring enhancements, large-scale asset automation and nonessential production features.
- **Evidence:** source SHAs, interface versions, build/test results and reproducible workflow artifacts.

### M11 — KAI distribution and installer

- **Target:** Q4
- **Owner:** `a-townchain-os` (installer/build/deployment output) and `globus-os` (canonical OS source owners)
- **Dependencies:** **HARD BLOCKER: M01–M05**; stable boot chain, storage and supported hardware profile. Installer packaging can be prototyped earlier against emulators, but HCL/release acceptance cannot pass before these gates.
- **Acceptance criteria:**
  1. Installer/build output is reproducible from pinned source revisions.
  2. Installation and upgrade paths validate target compatibility and preserve user data according to the approved contract.
  3. Boot configuration and recovery behavior are tested.
  4. Secure Boot/TPM support is claimed only for implemented and tested configurations.
  5. Hardware Compatibility List entries identify exact device/platform configurations and test evidence.
  6. `a-townchain-os` remains the installer/build/deployment output; it does not introduce a second OS or kernel.
- **Evidence:** build manifests, artifact digests, installation/upgrade/recovery tests and per-device HCL evidence.

### M12 — Ecosystem-wide validation and release readiness

- **Target:** Q4
- **Owner:** `a-townchain-ecosystem` as evidence/control-plane coordinator; implementation owners retain their source authority.
- **Dependencies:** relevant exit criteria from M01–M11 and current repository/standards inventory.
- **Acceptance criteria:**
  1. Every in-scope component is pinned to an exact repository HEAD SHA.
  2. Required CI checks are evaluated on those exact SHAs; pending, skipped, failed or unavailable checks remain visible.
  3. Cross-component contracts have conformance evidence and named owners.
  4. Selected OS, blockchain, AI and Genesis E2E scenarios are executed and independently reported.
  5. Security, recovery, reproducibility and release documentation are reviewed.
  6. All unresolved P0/P1 blockers and accepted residual risks have owners and explicit disposition.
  7. Release readiness is decided through the applicable governance gates; this roadmap cannot authorize release, mainnet activation or production deployment.
- **Evidence:** current inventory, exact-SHA CI run/job/step references, E2E logs, security review, artifact digests and signed-off residual register.

## 5. Dependency sequence

The milestones are not a single serial project plan. Parallel work is permitted where ownership and interfaces are independent, but explicit hard gates control downstream acceptance. A prototype may use mocks or emulators without promoting the dependent milestone to complete.

### 5.1 Critical-path rules

- **OS/storage critical path:** M01 → M02 and M03 → M04; **M04 + M05 → storage-backed ATCFS with enforced permissions**. M01–M03 are hard blockers for M04. M01–M05 are hard blockers for M11 installer/HCL release acceptance.
- **Compiler/chain critical path:** approved bytecode contract → M06 → M07 for native ATCLang contract execution. Before M06 closes, chain engineering may use versioned bytecode fixtures and a canonical-VM conformance harness to test node, mempool and consensus boundaries independently.
- **AI critical path:** M08 → M09. M08 is a hard blocker for model validation; pipeline scaffolding alone does not count as a trained model.
- **Genesis scope gate:** M10-Core is limited to the minimal runtime/factory integration contract. Content-pipeline expansion is deferred optional scope.

### 5.2 Dependency and risk matrix

| Milestone | Hard predecessor / blocker | Fallback while blocked | Primary risk | Required exit artifact |
|---|---|---|---|---|
| M01 | Mapper contract and physical-range semantics | Host-side mapper model for contract tests only | Unsafe mapping lifetime / rollback | Mapping lifecycle test report + exact SHA |
| M02 | M01 | QEMU interrupt-controller model; no hardware claim | SMP races, lost IRQ, TLB timeout | QEMU SMP/IRQ stress logs + shootdown ACK report |
| M03 | M01, M02 | PCI config-space fixtures and DMA/IOMMU mocks | BAR collision, DMA ownership, isolation gap | PCI/BAR/DMA fuzz and regression report; IOMMU residual statement |
| M04 | M01–M03 | NVMe emulator and block-device contract tests | Queue/DMA lifetime, recovery | Read/write, reset and restart-recovery report |
| M05 | Stable syscall, IPC, memory and capability contracts | User/kernel boundary tests with mock devices | Privilege escalation / ABI break | ABI compatibility and negative-authorization test report |
| M06 | Approved standards/bytecode contract | Golden bytecode fixtures and independent VM conformance tests | Compiler/VM semantic drift | Compiler-to-canonical-VM golden-vector report |
| M07 | M06 for native contracts; chain/node interfaces | Fixture-driven RPC, mempool and consensus tests | Consensus/state divergence; unresolved protocol decisions | Multi-node E2E transaction and recovery bundle |
| M08 | Native trainer, data provenance, authorized compute | CPU smoke run / synthetic data pipeline test | Compute availability, data quality, instability | Reproducible pipeline manifest + checkpoint integrity report |
| M09 | M08 | Small-scale evaluation harness and pre-registered eval plan | Late convergence or quality failure | 25/50/100% checkpoint decision records + final evaluation report |
| M10 | Versioned runtime and factory interfaces | Contract fixtures and minimal sample project | Scope expansion / competing runtime | Minimal integration artifact + provenance and rollback tests |
| M11 | M01–M05; boot and storage readiness | Installer prototype in QEMU only | Hardware incompatibility / data loss | Install/upgrade/recovery bundle + HCL matrix |
| M12 | M01–M11 applicable evidence | Report gaps as BLOCKED/RESIDUAL | False readiness from partial CI | Exact-SHA release-gate evidence index |

### 5.3 Parallel execution and capacity controls

- Keep at most **two major delivery workstreams in active implementation** for a small-team execution mode: one critical-path workstream (OS/driver/storage or compiler/VM/chain, selected by current blockers) and one independently testable workstream (Aurora or Genesis core).
- A third workstream may remain in maintenance, specification, fixtures or CI-only mode; it must not create an unreviewed parallel implementation stream.
- Reprioritize at each checkpoint using blocker severity, dependency fan-out and available reviewers. Do not equate opening more PRs with increased throughput.
- Mocks/emulators are interface decoupling tools. They cannot satisfy hardware, IOMMU isolation, persistence, finality or physical recovery acceptance.

The principal dependency chain is:

```text
M01 MMIO lifecycle
  ├── M02 LAPIC / IOAPIC / SMP
  └── M03 PCIe / DMA / IOMMU
        └── M04 NVMe / persistent storage

M02 + stable syscall / capability contracts
  └── M05 process and permission model

Approved bytecode contract
  └── M06 ATCLang → canonical ATC-VM
        └── M07 wallet → node → consensus → VM → state → recovery

Aurora native pipeline + authorized compute
  └── M08 training pipeline
        └── M09 model validation

Genesis runtime SSOT + GFF production SSOT
  └── M10 integration

M01–M05 + boot/storage readiness
  └── M11 installer and distribution

M01–M11 evidence and residual disposition
  └── M12 ecosystem-wide validation
```

## 6. Definition of Done and evidence contract

A milestone is not complete because code exists, a PR is open, a local test passes or a single CI workflow is green. The following quantitative gates are minimum planning thresholds; a stricter standard or component-specific threat model takes precedence.

For each milestone, the owning repository must provide:

1. **Implementation identity:** repository, branch, exact full commit SHA and relevant paths/blob SHAs.
2. **Requirement traceability:** stable milestone/requirement ID and applicable standard, SCR, ADR or interface contract.
3. **Test evidence:** test command/suite, environment, test data and result.
4. **CI evidence:** workflow, run ID, job, step, conclusion and relevant logs, all bound to the exact candidate SHA.
5. **Integration evidence:** consumer/provider versions and interface/conformance test results.
6. **Security evidence:** threat-relevant review, authorization boundaries and unresolved risks.
7. **Artifact evidence:** reproducible build metadata and cryptographic digests where artifacts are produced.
8. **Residual disposition:** explicit `BLOCKED`, `RESIDUAL` or `EXCLUDED` status, reason and accountable owner.
9. **Build reproducibility:** pinned compiler/toolchain versions, dependency lockfiles, build flags and environment manifest; two clean builds in independent workspaces must produce identical unsigned artifacts or a documented deterministic normalization result.
10. **Artifact integrity:** SHA-256 digests for release/test artifacts; signed provenance/attestation for release candidates, with signer identity and verification result.
11. **Test protocol:** machine-readable test manifest containing exact source SHA, toolchain, command, environment, seed, duration, exit status and artifact links.
12. **Hardware evidence:** named QEMU profile matrix plus a declared physical target matrix. A release-support claim requires at least two distinct physical platform/CPU configurations, each with boot, sustained stress and controlled crash/recovery logs. If hardware is unavailable, record `RESIDUAL`; QEMU does not substitute for physical validation.
13. **Security evidence:** static analysis and dependency/security scans; property/fuzz tests for parsers, bytecode, VM and protocol boundaries; negative authorization tests; recovery/rollback evidence.

### 6.1 Minimum measurable CI and stability thresholds

| Gate | Minimum threshold | Failure disposition |
|---|---|---|
| Required CI | 100% of required checks pass on the exact candidate SHA; no required check silently skipped or neutralized | `BLOCKED` |
| Flaky tests | 0 known flaky failures in required gates; every newly added concurrency-sensitive suite passes 20/20 consecutive reruns with fixed, recorded seeds and an identical pinned environment | `BLOCKED` until stabilized; quarantine only under the controlled policy below |
| Reproducible build | 2 independent clean builds; identical artifact digest for deterministic targets | `BLOCKED` or documented `RESIDUAL` for inherently nondeterministic outputs |
| Parser/VM/protocol fuzzing | At least 30 minutes per changed fuzz target in PR validation and 4 hours per target in scheduled/nightly validation; preserve corpus, seed and crash artifacts | `BLOCKED` for crash, hang, sanitizer finding or unexplained coverage regression |
| Property tests | At least 10,000 generated cases per changed invariant/property suite, with deterministic seed capture | `BLOCKED` on invariant violation |
| Recovery | At least 10 consecutive fault-injection/recovery cycles for each critical persistence/rollback path; no data-integrity mismatch | `BLOCKED` |
| Hardware matrix | Defined QEMU Intel/AMD profiles plus at least 2 distinct physical platform/CPU configurations for a hardware-support/release claim; each physical target: 100 cold boots and 24-hour stress run with zero unexplained kernel panic/data corruption | `RESIDUAL` if hardware unavailable; `BLOCKED` on reproducible failure |
| Performance | Before implementation acceptance, approve a workload-specific baseline and p95/p99 latency, throughput and memory budgets; report at least 30 measured runs with environment and variance | `BLOCKED` if no approved budget or measurement protocol exists |

### 6.1.1 Flaky-rate measurement and quarantine control

The flaky rate is calculated over repeated executions of the same test identity (test ID, exact source SHA, toolchain, configuration and controlled environment):

`FlakyRate (%) = (number of inconsistent outcomes / total executions) × 100`

An inconsistent outcome is any pass/fail, timeout, crash or materially different result across otherwise equivalent executions. Report both the absolute numerator/denominator and the percentage; do not aggregate away a failing test behind a suite-wide pass. The acceptance target is **0 known flaky failures in Required CI**.

For every new concurrency-sensitive suite, run **20 consecutive executions (20/20 passing)** with fixed/replayable seeds and a recorded environment manifest. The test manifest must include test identifier, source SHA, seed(s), toolchain, runner/CPU profile, configuration, per-run outcome and log/artifact references.

A flaky test may be quarantined only when the record includes: (1) reproducible failure evidence or a documented investigation, (2) reason and affected gate, (3) named accountable owner, (4) tracking issue, (5) compensating coverage/risk statement, and (6) explicit expiry date. Quarantine is time-bounded, reviewed at each release checkpoint and must not silently convert the affected acceptance requirement to PASS. A quarantined required test remains visible as `RESIDUAL` or `BLOCKED` according to impact; it is not counted as a clean pass.

### 6.1.2 Fuzzing target matrix and mandatory artifacts

The 30-minute PR and 4-hour nightly minimums apply **per changed fuzz target**, not merely once per repository workflow. The required target inventory, where the corresponding component exists, includes:

- PCI configuration-space parser and PCI Capability List traversal.
- MMIO physical-address, length, alignment, overflow and range validation.
- DMA ownership/lifecycle contracts and IOMMU mapping/permission boundaries.
- ATCLang lexer/parser, compiler input validation and bytecode decoder.
- Canonical `a-townchain/components/vm` opcode execution and malformed instruction handling.
- Transaction, serialization, RPC and network-protocol parsers.
- Genesis Engine input, project/asset and interchange-format parsers.

Each run must publish a machine-readable manifest containing repository and exact commit SHA, target/harness identity, fuzzer/tool version, configuration, seed, corpus version/digest, start/end timestamps, actual elapsed runtime, executions/throughput, coverage summary, exit status and artifact references. Preserve the corpus and minimized reproducer for each finding. For every crash, hang or sanitizer/invariant finding, provide a deterministic reproduction command and captured seed/input; **100% of reported findings must be reproducible or have a documented, reviewed explanation why reproduction is no longer possible**. Unexplained loss of reproducibility does not close the finding. Any crash, hang, memory-safety issue, sanitizer finding or invariant violation blocks the affected gate.

### 6.1.3 Hardware coverage and evidence boundaries

The QEMU matrix must name and pin its Intel- and AMD-oriented machine/CPU profiles, firmware mode (BIOS/UEFI), device topology and relevant command-line configuration. Record the QEMU version, machine type, CPU model/features, firmware, device model, kernel/source SHA, boot result, test duration and logs. A QEMU pass is emulator evidence only.

For a hardware-support or release claim, test at least **two distinct physical platform/CPU configurations**. On **each** configuration, require 100 documented cold boots and one continuous 24-hour stress run. The evidence package must identify motherboard/system model, CPU model/stepping where available, firmware version/settings, memory, relevant PCIe devices, storage controller/device and test image/source SHA. Record boot outcomes, resets, thermal/power interruptions, kernel panics, machine-check events, device errors and data-integrity checks. Any unexplained kernel panic or data corruption blocks the affected claim.

The applicable coverage report must explicitly state results for: bootloader/kernel startup; ACPI/MADT; LAPIC/IOAPIC; SMP and cross-CPU TLB shootdown; PCIe enumeration and BAR mapping; DMA and IOMMU; NVMe and persistent storage; interrupt delivery and crash/recovery. Mark unsupported or untested areas individually. Missing physical systems or unavailable IOMMU/NVMe test capability is `RESIDUAL`, never `VERIFIED`; QEMU, mocks and fixtures cannot be substituted for physical-hardware evidence.

These are minimum gates, not claims that current CI already runs these durations or that the required hardware is presently available. Component owners must map the gates to actual workflows and identify any infeasible threshold through a reviewed ADR rather than silently waiving it.

### 6.2 Release-gate checklist

A release candidate cannot pass unless all applicable items are checked against the same pinned source revision set:

- [ ] Commit and repository HEAD SHAs recorded for every in-scope component.
- [ ] Toolchain, dependencies, build flags and environment pinned.
- [ ] Required unit, integration, property, fuzz, regression and E2E suites pass; rerun/flaky policy satisfied.
- [ ] Static analysis, dependency audit, secret scan and threat-specific security review pass.
- [ ] Reproducible build comparison and artifact digest/signature verification attached.
- [ ] QEMU profile matrix attached; physical HCL evidence attached for every claimed supported target.
- [ ] Install/upgrade, rollback, crash and recovery tests pass for applicable system components.
- [ ] Performance baseline and p95/p99 budgets are approved and measured.
- [ ] P0/P1 blockers closed or formally dispositioned; all remaining risks have owner, impact and mitigation.
- [ ] E2E and release evidence is indexed in the existing delivery registry; no duplicate status authority is created.
- [ ] Explicit governance approval recorded. CI green alone does not authorize merge, release or deployment.

Use the existing quality vocabulary consistently:

- `PLANNED`: target only; no implementation claim.
- `IMPLEMENTED`: implementation exists at the cited source SHA.
- `TESTED`: relevant tests passed at that SHA.
- `CI_VERIFIED`: applicable required CI gates passed at that SHA.
- `E2E_VERIFIED`: defined cross-component scenario passed with pinned dependencies.
- `VERIFIED`: all applicable acceptance, security, integration and evidence requirements are satisfied.
- `BLOCKED`, `RESIDUAL`, `EXCLUDED`: visible, reasoned states; never silently converted to success.

**CI green ≠ VERIFIED.** Evidence from an older SHA must not be carried forward to a newer HEAD.

## 7. Explicit non-goals and controls

- No second kernel, OS implementation, VM, consensus engine, wallet, trainer or runtime.
- No direct product implementation in `a-townchain-ecosystem`; code changes belong in canonical source repositories.
- No normative protocol, cryptography, consensus or serialization decision through this roadmap.
- No weakening, bypassing or removal of required CI/security gates to obtain a green result.
- No automatic merge, release, mainnet activation, production deployment, paid GPU execution or external artifact publication.
- No hardware compatibility claim without evidence from the named physical configuration.
- No AGI/ASI, production-readiness or full-completion claim without separately defined and passed acceptance criteria.

## 8. Review and update cadence

- Review the planning sequence at each quarterly checkpoint.
- Reconcile milestone status only from current source-repository and CI evidence.
- Update the machine-readable `control-plane/DELIVERY_REGISTRY.json` through its established governance process; do not infer registry status from this narrative document.
- Record changes to scope, dependencies or target quarters in the document history and corresponding registry records.
- If evidence is missing or stale, keep the milestone `PLANNED`, `BLOCKED` or `RESIDUAL`; do not manufacture a completion percentage.

## 9. Change history

| Version | Date | Change |
|---|---|---|
| 1.1.0 | 2026-12-23 | Added hard dependency gates, dependency/risk/fallback matrix, parallel-workstream capacity controls, measurable CI/security/reproducibility thresholds, release-gate checklist, Aurora checkpoint gates and Genesis Core/deferred-scope split. |
| 1.0.0 | 2026-12-23 | Initial 2027 annual planning roadmap with quarterly objectives, 12 milestones, dependencies and evidence-based acceptance criteria. |

## 8. Delivery Registry bindings

The annual milestone IDs M01-M12 are planning identifiers, not replacements for the existing delivery-registry identifiers. Existing MS-01–MS-05 and RM-01–RM-05 are preserved; M11 required a dedicated installer/distribution gate, so MS-06 and RM-06 were added without renumbering or repurposing existing records. The canonical `control-plane/DELIVERY_REGISTRY.json` records each annual milestone under `annual_milestones` and binds it to existing delivery milestone (`MS-*`), roadmap (`RM-*`), component (`COMP-*`) and repository records. The registry validator rejects missing, duplicate or unresolved bindings.

| Annual milestone | Existing delivery milestone IDs | Existing roadmap IDs | Canonical owner repositories |
|---|---|---|---|
| M01–M05 | MS-02 | RM-02 | `globus-os` |
| M06 | MS-03, MS-04 | RM-04 | `atclang`, `a-townchain` (canonical VM), `atc-standards` (normative contract) |
| M07 | MS-03 | RM-03 | `a-townchain` |
| M08–M09 | MS-05 | RM-05 | `aurora-ai` |
| M10 | MS-05 | RM-05 | `genesis-engine`, `genesis-franchise-factory` |
| M11 | MS-06 (new, dedicated installer gate) | RM-06 (new, dedicated distribution plan) | `a-townchain-os` (distribution output), `globus-os` (source) |
| M12 | MS-01, MS-05 | RM-01, RM-05 | `a-townchain-ecosystem` (coordination only; component owners retain implementation authority) |

`a-townchain-os` is the installer/build/deployment output. It does not become a second kernel, driver, VM or runtime implementation owner. The canonical GlobusOS and ShivaCore sources remain in `globus-os`.

All annual milestone entries start as `PLANNED`. Status changes require exact-SHA evidence and the existing registry's acceptance and verification policy.
