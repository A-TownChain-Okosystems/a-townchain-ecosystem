# KECS-001 — Secondary Repository Source Audit (2026-12-04)

**Status:** READ-ONLY SOURCE TRIAGE — NOT A VERIFICATION REPORT  
**Scope:** 8 secondary repositories inspected after the six-system baseline  
**Method:** Current `main` tree, selected source, ownership, engineering-audit and evidence files. No local builds/tests executed.

## 1. Audited repository baselines

| Repository | main HEAD | Selected inspection |
|---|---|---|
| `atc-contracts` | `72c4fa27427b02d1c55e1802978c59b78dc2d266` | Contract tree, ATC-SCF-001, ownership and evidence |
| `atc-sdk` | `11e18587a4c2ada631af88f99e74c7582bccb92b` | SDK module tree, ownership and evidence |
| `atc-vm` | `21132a49355eb5fd6ea4b8a7b4e4deb5d9be60f0` | VM source, tests/tree, ownership and evidence |
| `atc-algorithm` | `f25b43383433766c43df6c5c494ecb70cdb4a4b7` | Consensus source tree, function catalog and evidence |
| `atc-engineering` | `0f94b4f7cc7fb5bfc22cd82fc923e168b16288a1` | Fleet inventory, evidence and engineering gates |
| `atc-compute` | `89d833edf338085d6141b0c703ebf92a0db83a5e` | Scheduler source, requirements matrix and evidence |
| `atc-node` | `821d049efc5b592e4728b36b64038d4ce5e7d2c6` | Node process, RPC, ownership and evidence |
| `atc-shivacore` | `d817de2deccb348f7f3bc82eb13ec015992aa7b8` | Supporting-repository ownership/evidence |

## 2. Findings

### KECS-SRC-010 — Frozen VM/consensus repositories retain contradictory canonical evidence

**Severity:** P1 governance/evidence integrity  
**Status:** OPEN — [atc-standards#143](https://github.com/A-TownChain-Okosystems/atc-standards/issues/143)

Normative registry blob `atc-standards/registry/repositories.yaml` `81cb6898001804d9a1c774e302cf39248d7860fc` records:
- `vm_runtime.canonical_repo: a-townchain`; canonical path `components/vm`; standalone `atc-vm` is frozen/non-canonical and migrated to this path (SCR-0127).
- `consensus_algorithm.canonical_repo: a-townchain`; canonical path `components/algorithm`; standalone `atc-algorithm` is frozen/non-canonical and migrated to this path (SCR-0127).

Contradictory stale evidence:
- `atc-vm` HEAD `21132a49355eb5fd6ea4b8a7b4e4deb5d9be60f0`; evidence blob `14cea18490f6e1e30c2d3334be4f9cb4d6df4072` still declares `canonical_role.canonical: true`, bound to old commit `22fb37df5fbb6b089079d027c820ee3bdd497264`.
- `atc-algorithm` HEAD `f25b43383433766c43df6c5c494ecb70cdb4a4b7`; evidence blob `fa5a5184423f15b546f861c993ff81994cce9bb5` still declares `canonical_role.canonical: true`, bound to old commit `45bd92cbbc4b795ea8539069a86b9e7628e76b2c`.

This is a stale canonical-role assertion, not proof that the frozen repositories are active runtime authorities. No code or archive action was taken. Reconcile evidence and lifecycle under approved SCR/owner action.

### KECS-SRC-011 — ATC-Node is a separate Devnet-only process surface, not demonstrated as production L1 node

**Severity:** P0/P1 boundary and release evidence  
**Status:** RESIDUAL — existing architecture/owner review required

Evidence at `atc-node` HEAD `821d049efc5b592e4728b36b64038d4ce5e7d2c6`:
- `src/main.rs`, blob `bc2f7ac465a571cd40264fb74038dc514e5d6aa0`, explicitly labels the process Devnet-only and says no TLS, authentication, node-to-node Gossip or block production; it starts a genesis chain and read-only RPC.
- `src/rpc.rs`, blob `ebd9dc34376f055141b9b115d60da0ec97016191`, implements CHAIN_ID, BOOT_HASH, PEERS and PING only. No transaction submission or balance method is present in the inspected dispatch.
- `.atc/evidence/evidence.yaml`, blob `74bd3c81853f492a830d24288f799ac0005a30c2`, binds an old PASS to commit `e09463f3a9a562ba6f9fb144c658bd127d06fb3b`, not current HEAD; implementation status is partial and security/conformance are not audited/verified.

Disposition: do not infer that this repository supplies a production node or close the L1 transaction path. Confirm whether it is intentionally a Devnet harness/support implementation or a duplicate node authority. Keep production L1 verification blocked pending transaction ingress, canonical state, consensus and exact-SHA E2E proof.

### KECS-SRC-012 — ATC-Compute is a scheduler skeleton; the broader compute protocol is still specification-only

**Severity:** P1 capability completeness/security boundary  
**Status:** RESIDUAL / NOT VERIFIED

Evidence at `atc-compute` HEAD `89d833edf338085d6141b0c703ebf92a0db83a5e`:
- `src/scheduler.rs`, blob `975d22aa06089f64e760daff80416c3965f26c25`, implements a bounded FIFO slot scheduler only; module comments explicitly disclaim job identity, execution, verification, settlement and consensus semantics.
- `docs/ATC-COMP-500-509-IMPLEMENTATION-MATRIX.md`, blob `6fc5463f71bc654c02b6d782dd8fefed0f6934b3`, states specs ATC-COMP-500..509 remain SPEC-DRAFT, with job schema, worker runtime, metering, attestation, verification and settlement not implemented in the inspected baseline.
- `.atc/evidence/evidence.yaml`, blob `3bd44040f50d2ef1762ea2ea96869cebff7546d1`, binds historical test PASS to `d090e022e8d99b036e6b5dffdccd7a6dcd9434c1`, not current HEAD; security is not audited and conformance not verified.

Disposition: classify only the scheduler as source-present. Do not represent decentralized compute, attestation or settlement as implemented or production-ready. Preserve separation from L1 issuance/consensus.

### KECS-SRC-013 — ATC-VM evidence is historical and its standalone source must be treated as frozen migration history

**Severity:** P1 evidence freshness  
**Status:** OPEN under #143

The standalone repository contains `src/vm.rs` and `tests/exec_chain_e2e.rs`, but the normative registry says its canonical implementation was migrated to `a-townchain/components/vm` and the repository is frozen/non-canonical. The old evidence PASS is bound to a different commit and cannot verify current main or the canonical monorepo runtime.

The inspected VM source defines a stack machine and an execution gate, but source inspection here did not establish its relationship to the current canonical monorepo implementation. Do not use the frozen repository as a current acceptance target.

### KECS-SRC-014 — ATC-Algorithm function catalog is explicitly stale and consensus specs remain draft

**Severity:** P0 consensus conformance / P1 inventory freshness  
**Status:** RESIDUAL — existing [atc-algorithm#18](https://github.com/A-TownChain-Okosystems/atc-algorithm/issues/18) and standards governance required

Evidence:
- `atc-algorithm/docs/FUNCTION_CATALOG.md`, blob `62b55e1555effa1b6c76da10b897d821ae7d317e`, states it is bound to an earlier source tree `5a5628044ef4daacca943062eac3fd27a2eaec93` and must be regenerated/reconciled.
- The same catalog identifies ATC-CONSENSUS-301..307 as drafts and the consensus engine as a development skeleton; hash algorithm, PoH encoding, validator weighting, overflow, fork choice, finality, PoW difficulty and hybrid-selection semantics need normative decisions and conformance vectors.
- Its evidence file is bound to old commit `45bd92cbbc4b795ea8539069a86b9e7628e76b2c`, not current HEAD.

Disposition: do not promote consensus conformance or use old catalog PASS as current evidence. Canonical consensus is registered under `a-townchain/components/algorithm`; source repository is frozen.

### KECS-SRC-015 — Contract and SDK evidence is stale; source presence does not establish protocol conformance

**Severity:** P1 evidence freshness / conformance  
**Status:** RESIDUAL

- `atc-contracts` HEAD `72c4fa27427b02d1c55e1802978c59b78dc2d266`; evidence blob `a4d6233444b950708d77c4f01793f3042dc78c62` binds to `e9934186f097c93c6c8a41082efdc8b7e8c46e34`. It claims partial implementation, tests pass historically, but security is not audited and conformance is not verified. `ATC-SCF-001` defines a native .atc-to-ATC-VM pipeline; the source tree includes native contract files and a Solidity bridge test. No current-HEAD compiler/VM conformance run was executed here.
- `atc-sdk` HEAD `11e18587a4c2ada631af88f99e74c7582bccb92b`; evidence blob `07d9292630d4103785fc9b63663c02a0d01d6c51` binds to `e13ec7686795603be3d7101914ea744f437e8c1b`. It claims partial implementation and historical test PASS; security/conformance remain unaudited/unverified. SDK source is nested under `modules/atc-sdk` and `modules/atc-cli`, not repository-root `src/lib.rs`.

Disposition: refresh evidence on exact current SHAs; validate against canonical transaction, crypto, ABI and VM contracts. No duplicate SDK/wallet/signing implementation authorized.

### KECS-SRC-016 — ATC Engineering fleet inventory is stale relative to current organization census

**Severity:** P1 governance/audit-scope drift  
**Status:** RESIDUAL

`atc-engineering/docs/FLEET_INVENTORY.md`, blob `2c03aae1a643c03486bc88df9474638520a0c457`, says last synchronized 2026-09-16 and lists repositories as DISCOVERED. The live 2026-12-04 census contains 33 repositories, 26 non-archived and 7 archived; this older inventory is not the current audit denominator. Its evidence blob `45db339d3e7e2471b54a189cd25ea959614b4136` binds to `55f4a5d018a0724cacdd9a10f2dc6882c845f15c` and explicitly says pending CI/current evidence.

Disposition: reconcile with WP-01 census and do not infer fleet audit completion from the inventory.

### KECS-SRC-017 — ShivaCore support repository evidence agrees with GlobusOS ownership, but normative registry still conflicts

**Severity:** P0 TCB ownership  
**Status:** OPEN under [atc-standards#142](https://github.com/A-TownChain-Okosystems/atc-standards/issues/142)

At `atc-shivacore` HEAD `d817de2deccb348f7f3bc82eb13ec015992aa7b8`, evidence blob `f28906fdaba2720507cf41626a5c5e1dd4514f77` explicitly calls the repository supporting governance/specification/tooling, declares `canonical: false`, and states canonical kernel implementation resides in GlobusOS. It is bound to older commit `dd5d4bc46f87c3b125b7472e276b6f99cc286a64` and tests are `not_run`.

This corroborates the GlobusOS ownership claim, but does not override the normative registry, which still marks `atc-shivacore` canonical. Governance must resolve this discrepancy through #142.

## 3. Evidence and status summary

| Repository | Current main evidence binding | Correct status |
|---|---|---|
| atc-contracts | old commit `e993418…` | PARTIAL / NOT VERIFIED |
| atc-sdk | old commit `e13ec76…` | PARTIAL / NOT VERIFIED |
| atc-vm | old commit `22fb37d…` | FROZEN MIGRATION SOURCE / NOT CURRENT |
| atc-algorithm | old commit `45bd92c…` | FROZEN MIGRATION SOURCE / NOT CURRENT |
| atc-engineering | old commit `55f4a5d…` | PENDING CURRENT CI |
| atc-compute | old commit `d090e02…` | SCHEDULER ONLY / NOT VERIFIED |
| atc-node | old commit `e09463f…` | DEVNET-ONLY / NOT VERIFIED |
| atc-shivacore | old commit `dd5d4bc…` | SUPPORT REPOSITORY / NOT CURRENT |

## 4. Explicit limitations

- No local builds/tests or Actions run/job/step logs were executed/fetched for these eight repositories.
- Historical test_run records are not current HEAD evidence.
- This is not a full 16-area audit; module and API inventories are partial.
- Frozen repositories are not treated as active implementation authorities.
- No repository lifecycle, code, registry or ownership metadata was changed.
