# KECS-001 — Canonical Systems Source Audit (2026-12-04)

**Status:** READ-ONLY SOURCE TRIAGE — NOT A VERIFICATION REPORT  
**Audit branch:** `docs/kecs-001-completion-framework`  
**Control-plane base:** `a-townchain-ecosystem/main` `26d99e31ff2b4160e767df9fcacdecfe053fbd7b`  
**Standards base:** `atc-standards/main` `5ef28537b8d076dd9548b86ca53819d869a34d1a`  
**Normative repository registry blob:** `81cb6898001804d9a1c774e302cf39248d7860fc`

## 1. Scope and method

This first pass inspects the current default-branch trees and selected source, architecture, lifecycle and evidence files for the canonical system repositories. It is not a full 16-area repository audit and does not execute builds or tests. Findings are classified as source-observed, registry/documentation mismatch, stale evidence, or open residual. No implementation code was changed.

## 2. Current source baselines

| Repository | main HEAD | Tree/source audit |
|---|---|---|
| a-townchain | `bd79758a6045bef09472e2dc1fce98551f15fb04` | Selected Node/RPC/consensus source read |
| globus-os | `b4d506cbff0c0d370fe0ef5507114b66159f175f` | Recursive tree + kernel/service-space sources read |
| atclang | `516482abbfa93196ed44ed4c718d63ca43654d5f` | Recursive tree + release gate/evidence read |
| aurora-ai | `e05b172b9fe65a5fd7b5e27f8c77558422e67cf6` | Recursive tree + authorization/memory/evidence read |
| genesis-engine | `3c2be8c11c00bf5b6a1a4de87760004e9c5d35ef` | Recursive tree + release/evidence read |
| a-townchain-os | `8dbbb5ddfad1c170b30f3307fd9a646426d05b97` | Recursive tree + conflict matrix/evidence read |

All six repositories contain `.atc/ownership.yaml` and `.atc/evidence/evidence.yaml`. Their ownership files list the same maintainers/teams; this is not by itself proof that every module has a unique canonical owner. The ecosystem integration repository is not a substitute for these component ownership records.

## 3. Findings

### KECS-SRC-001 — L1 transaction path remains disconnected

**Repository:** `a-townchain`  
**HEAD:** `bd79758a6045bef09472e2dc1fce98551f15fb04`  
**Severity:** P0  
**Status:** SOURCE-OBSERVED / BLOCKED  
**Existing owner issue:** [a-townchain#125](https://github.com/A-TownChain-Okosystems/a-townchain/issues/125)

Evidence:
- `components/node/src/main.rs`, blob `089583ab416bbb62d5827fc87dd793d70f0ce154`: active Devnet loop constructs `ConsensusEngine::devnet(3)`, `TxLedger::new()`, then invokes `engine.run_round(&mut kette_locked, &[], &mut ledger)`. The transaction slice is empty.
- `components/node/src/rpc.rs`, blob `8575ed187bb04f1df99d31ef6ff40088938c7469`: exposed RPC methods are read-only chain/peer/DID/height/consensus methods; no transaction submission method is present in the inspected dispatch.
- `components/node/src/consensus.rs`, blob `3d426e76e0faab791e7b7099d4ea789ef2c186cb`: source comments state validator vote exchange is not on the Gossip wire and rounds run within one process with local validator keys.
- `a-townchain/.atc/evidence/evidence.yaml`, blob `bfc034aa26562b6883bbb0bd6b3bde7796b9bb58`: evidence is bound to old commit `720c3271016700860afdaf8c009887dd7b9075a5`, not current HEAD. It records partial implementation, security not audited, conformance not verified.

Disposition: retain P0 BLOCKED; continue under existing issue #125. No transaction ingress or execution-chain implementation is authorized until the normative transaction/state/consensus gates recorded in #125 are closed.

### KECS-SRC-002 — ShivaCore kernel ownership conflicts with normative registry

**Repositories:** `atc-standards`, `globus-os`, `atc-shivacore`  
**Severity:** P0 / TCB ownership  
**Status:** OPEN — normative decision required  
**Tracking:** [atc-standards#142](https://github.com/A-TownChain-Okosystems/atc-standards/issues/142)

Evidence:
- `atc-standards/registry/repositories.yaml`, blob `81cb6898001804d9a1c774e302cf39248d7860fc`, declares `capabilities.kernel.canonical_repo: atc-shivacore` and marks the `atc-shivacore` repository canonical.
- `globus-os/main` contains `modules/atc-shivacore/kernel/Cargo.toml`; its active crate root is `modules/atc-shivacore/kernel/src/lib.rs`, blob `4752af44d3552e49ba60b3cf7870642257124687`.
- `globus-os/modules/atc-shivacore/STATUS.md`, blob `f8d95607565eb9b37202c2ed30aeae9fb3b134df`, identifies the canonical kernel implementation path under GlobusOS and describes the standalone repository as supporting material rather than a second kernel source.

Disposition: do not infer a resolved SSOT from either source alone. Registry authority and implementation ownership must be reconciled by SCR. Block TCB ownership verification until issue #142 is decided.

### KECS-SRC-003 — GlobusOS Service Space contains a separate contract VM / chain execution surface

**Repository:** `globus-os`  
**HEAD:** `b4d506cbff0c0d370fe0ef5507114b66159f175f`  
**Severity:** P0 architecture/SSOT risk  
**Status:** RESIDUAL — owner review required  
**Related owner gate:** [globus-os#45](https://github.com/A-TownChain-Okosystems/globus-os/issues/45)

Evidence:
- `modules/atc-shivacore/service_space/Cargo.toml`, blob `06561312f95cff870b183c5f382b70bbe580cee6`, defines a separately built `shivacore-service-space` crate, depending on `shivacore` kernel.
- `modules/atc-shivacore/service_space/src/lib.rs`, blob `97ca8d7e1e96aea97ca1a239e869eb7f63e4ff49`, exports `blockchain`, `consensus`, `mempool`, `contract`, `vm`, `net` and `tcpip` modules.
- `service_space/src/vm.rs`, blob `ad7e93aa6940310124b8e9b69b3c0e05f0372c97`, implements a contract opcode set including Balance and Transfer. Its own comments explicitly say Transfer only records a log and does not move balances; Store mutations are not rolled back on failure; Call is a placeholder rather than a real call.
- `service_space/src/contract.rs`, blob `4a83368d9522107e2313aaec85056fd872bcb718`, wires transactions into this VM and maintains a separate `StateDb`.
- The normative registry assigns VM runtime to `a-townchain/components/vm` and consensus execution ownership to the canonical chain/algorithm path.

Disposition: this is direct source evidence of an additional VM/contract/consensus surface in the OS Service Space, but runtime reachability and intended legacy/simulation scope were not executed or established. Do not delete it or assume it is active production L1. The owner must classify it as test/simulation-only, legacy/disconnected, or an explicitly approved non-competing service. If it is intended to execute canonical contracts/consensus, it conflicts with the registered SSOT and must be blocked. Require a call-graph/dependency audit and negative test proving no second execution authority.

### KECS-SRC-004 — GlobusOS kernel/service-space architecture documents are stale relative to current tree

**Repository:** `globus-os`  
**Severity:** P1 documentation/architecture integrity  
**Status:** RESIDUAL

Evidence:
- `modules/atc-shivacore/ARCHITECTURE.md`, blob `6ecadf94a8f4143219676acdf50832b4d3b65469`, file tree and descriptions list network, TCP/IP, contract VM and blockchain files under the kernel.
- Current recursive tree at HEAD `b4d506cbff0c0d370fe0ef5507114b66159f175f` shows those modules under `modules/atc-shivacore/service_space/src/`; they are not present as corresponding active kernel source files. Kernel `src/lib.rs` does not export these modules.
- `service_space/src/lib.rs` documents the layer as extracted from the kernel and depending on it.

Disposition: update architecture/file-tree documentation only after the owner confirms the intended module boundary. Keep this separate from source ownership changes.

### KECS-SRC-005 — Current GlobusOS evidence is local TESTED evidence, not current CI verification

**Repository:** `globus-os`  
**HEAD:** `b4d506cbff0c0d370fe0ef5507114b66159f175f`  
**Severity:** P0 release gate  
**Status:** BLOCKED / evidence stale

Evidence:
- `.atc/evidence/evidence.yaml` includes a local verification record for `c413af90ca4bf929e774473a3dbd8f14a1ff5527`, not current main HEAD.
- The record states 1,892 tests passed, but explicitly states there was no CI run on that SHA, that the first subsequent CI run used another commit, and that MAIN_CI_VERIFIED was not reached.
- The same evidence lists an unresolved RustSec advisory, no repeated QEMU boot in that verification block, and other residuals.

Disposition: do not reuse this as CI_VERIFIED or VERIFIED for current main. Require fresh exact-HEAD CI and hardware/boot evidence under existing GlobusOS issue #45/#147.

### KECS-SRC-006 — ATCLang release remains NO-GO; evidence binding is stale

**Repository:** `atclang`  
**HEAD:** `516482abbfa93196ed44ed4c718d63ca43654d5f`  
**Severity:** P0 release gate  
**Status:** BLOCKED

Evidence:
- `docs/ATCLANG_1.0_RELEASE_GATE.md`, blob `5f5252162c87f2776f4250144acfac00fac88a28`, explicitly records NO-GO and leaves ATVM integration, standard library/host API, ABI, state/storage, gas, deterministic compilation, cross-component conformance, fuzzing, security, reproducible build and release artifacts open.
- `.atc/evidence/evidence.yaml`, blob `8f3487ce905b24643a334f0784d38c8ecc451c71`, is bound to `8db5ba27f38e619c068d754bdb103080cefc16cf`, not current HEAD; security not audited and conformance not verified.
- Existing issue [atclang#12](https://github.com/A-TownChain-Okosystems/atclang/issues/12) tracks audit blockers.

Disposition: keep NO-GO; bind new evidence only after the compiler, VM and ABI gates run on exact current SHAs.

### KECS-SRC-007 — Aurora evidence stale; canonical completeness gate still reports architecture-only components

**Repository:** `aurora-ai`  
**HEAD:** `e05b172b9fe65a5fd7b5e27f8c77558422e67cf6`  
**Severity:** P0 authorization/memory/runtime  
**Status:** RESIDUAL / BLOCKED

Evidence:
- `.atc/evidence/evidence.yaml`, blob `d69eea580d27459bc45837a48b4baa5571beeabd`, is bound to `0f23703fdf1163fe1e78307e1b60c1c4fe0fc358`, not current HEAD; its cited tests are from 2026-11-02 and security is not audited.
- `docs/audits/AURORA-001-COMPLETENESS.yaml`, blob `bbdd31f25736f78486100dcd18b6a373533d1fdc`, lists ModelHub/provider adapters/registry/versioning/policy, scheduler/runtime, agent, authority, tool execution/sandbox and memory/provenance components as `ARCHITECTURE_ONLY`.
- `modules/atc-aurora-core/src/aurora_core.rs`, blob `1c555b51283e49541f69ec11564673cd5f5df776`, contains `authorize_action` but the inspected file does not establish that every side-effecting tool adapter is reachable only through it.
- `modules/atc-aurora-memory/src/lib.rs`, blob `3d29faeba4d2576570f9ef68c0d4c97274fdd75a`, exports KnowledgeBase, MemoryIndex and VectorStore modules; export presence alone does not establish ACL, provenance, retention or deletion conformance.
- Existing issues: [aurora-ai#52](https://github.com/A-TownChain-Okosystems/aurora-ai/issues/52), [#54](https://github.com/A-TownChain-Okosystems/aurora-ai/issues/54), [#53](https://github.com/A-TownChain-Okosystems/aurora-ai/issues/53).

Disposition: continue under existing issues; no duplicate implementation or new runtime authority. Require source call-graph, negative side-effect tests, complete memory deletion tests and current SHA CI.

### KECS-SRC-008 — Genesis Engine evidence and release gates are not current

**Repository:** `genesis-engine`  
**HEAD:** `3c2be8c11c00bf5b6a1a4de87760004e9c5d35ef`  
**Severity:** P1 release gate  
**Status:** RESIDUAL / NOT VERIFIED

Evidence:
- `.atc/evidence/evidence.yaml`, blob `ed2f22e1290019b7914bf1b3a12f68c39b044962`, is bound to `f95047d63c3ca7304b0e3a003998a15cc09f26ca`, not current HEAD; security and conformance are not verified.
- `docs/RELEASE_READINESS.md`, blob `ac3fd73c0405c05296b1e39a2003c468cdb45ad1`, lists reproducibility, SBOM, artifact signing/integrity, runtime integration and cross-platform evidence as pending.
- `docs/ENGINEERING_AUDIT_FINDINGS.md`, blob `11fdf5b0a9c21db82b378d371d0a5466e1edfc25`, is dated 2026-09-16 and still records architecture/build/audit and engine subsystem findings.

Disposition: no production-readiness claim; refresh audit and evidence on current HEAD.

### KECS-SRC-009 — Ecosystem integration shell has no current bound test evidence

**Repository:** `a-townchain-os`  
**HEAD:** `8dbbb5ddfad1c170b30f3307fd9a646426d05b97`  
**Severity:** P1 integration gate  
**Status:** BLOCKED / NOT ASSESSED

Evidence:
- `.atc/evidence/evidence.yaml`, blob `e633eddfb1527ad58a419c7145fecc052d96f9ca`, has `bound_commit: pending`, `tests.status: not_run`, and states the test workflow is missing.
- `docs/matrix/CONFLICT-MATRIX.yaml`, blob `bf88860c0c9a57dccbc6d3ef9663c5851afff6c9`, contains architectural conflicts including a residual concern about protocol/VM code boundaries. Its source references must be revalidated against current tree before any status promotion.

Disposition: integration gate cannot be passed until a real current-HEAD workflow and endpoint-to-endpoint tests exist.

## 4. Corrected status interpretation

| System | Source inspection | Evidence freshness | Release/verification |
|---|---|---|---|
| A-TownChain L1 | P0 transaction-path gaps observed | stale bound commit | BLOCKED |
| ShivaCore/GlobusOS | ownership and service-space boundary residuals | local test evidence on older SHA; CI/boot residuals | BLOCKED |
| ATCLang | release gate NO-GO | stale bound commit | NO-GO |
| Aurora-AI | completeness gate has architecture-only components; side-effect/memory proof incomplete | stale bound commit | BLOCKED |
| Genesis Engine | subsystem catalog exists; release evidence pending | stale bound commit | NOT VERIFIED |
| KAI integration shell | integration documents exist; test evidence says not_run/pending | no bound commit | BLOCKED |

## 5. Next work packages

1. **P0 ownership/SSOT:** close standards issue #142; resolve GlobusOS Service Space VM/consensus boundary through issue #45 and canonical VM/chain owners.
2. **P0 L1:** continue a-townchain issue #125; do not code around transaction/amount/crypto/state normative blockers.
3. **P0 Aurora:** continue #52/#53/#54; audit every side-effecting adapter and memory implementation, then exact-SHA negative tests.
4. **P0 GlobusOS:** refresh CI and boot evidence on current HEAD; resolve Service Space/TCB boundary.
5. **P0 ATCLang:** reconcile compiler/VM contracts and close release gates; keep NO-GO.
6. **P1 Genesis and integration:** refresh current-HEAD CI, reproducible build, SBOM, signing and E2E integration evidence.

## 6. Explicit limitations

- No local builds/tests were run in this pass.
- No current Actions workflow run was fetched for each component; stale or missing `.atc/evidence` records are not a substitute.
- Runtime reachability of GlobusOS Service Space contract/consensus modules has not been demonstrated.
- No file-presence or module-export result is promoted to IMPLEMENTED/VERIFIED without source and test evidence.
- All findings require owner review and exact-SHA rerun before closure.
