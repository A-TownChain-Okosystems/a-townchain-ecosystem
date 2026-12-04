# KECS-001 — Secondary Repository Source Audit (2026-12-04)

**Status:** READ-ONLY SOURCE TRIAGE — NOT A VERIFICATION REPORT  
**Scope:** Eight additional repositories inspected after the six-system baseline. No local builds/tests executed.

## Repository baselines

| Repository | main HEAD |
|---|---|
| atc-contracts | `72c4fa27427b02d1c55e1802978c59b78dc2d266` |
| atc-sdk | `11e18587a4c2ada631af88f99e74c7582bccb92b` |
| atc-vm | `21132a49355eb5fd6ea4b8a7b4e4deb5d9be60f0` |
| atc-algorithm | `f25b43383433766c43df6c5c494ecb70cdb4a4b7` |
| atc-engineering | `0f94b4f7cc7fb5bfc22cd82fc923e168b16288a1` |
| atc-compute | `89d833edf338085d6141b0c703ebf92a0db83a5e` |
| atc-node | `821d049efc5b592e4728b36b64038d4ce5e7d2c6` |
| atc-shivacore | `d817de2deccb348f7f3bc82eb13ec015992aa7b8` |

## Findings

### KECS-SRC-010 — Frozen VM/consensus repositories retain contradictory canonical evidence

**Severity:** P1 · **Status:** OPEN — [atc-standards#143](https://github.com/A-TownChain-Okosystems/atc-standards/issues/143)

Normative registry blob `atc-standards/registry/repositories.yaml` `81cb6898001804d9a1c774e302cf39248d7860fc` records `vm_runtime.canonical_repo: a-townchain` and `consensus_algorithm.canonical_repo: a-townchain`, with canonical paths `components/vm` and `components/algorithm`. It marks standalone `atc-vm` and `atc-algorithm` frozen/non-canonical and migrated under SCR-0127.

Contradictory stale evidence:
- `atc-vm` HEAD `21132a49355eb5fd6ea4b8a7b4e4deb5d9be60f0`; evidence blob `14cea18490f6e1e30c2d3334be4f9cb4d6df4072` still declares `canonical_role.canonical: true`, bound to old commit `22fb37df5fbb6b089079d027c820ee3bdd497264`.
- `atc-algorithm` HEAD `f25b43383433766c43df6c5c494ecb70cdb4a4b7`; evidence blob `fa5a5184423f15b546f861c993ff81994cce9bb5` still declares `canonical_role.canonical: true`, bound to old commit `45bd92cbbc4b795ea8539069a86b9e7628e76b2c`.

This is stale evidence, not proof either frozen repository is active runtime authority. No code or archive action was taken.

### KECS-SRC-011 — ATC-Node is a Devnet-only process surface

**Severity:** P0/P1 boundary/release evidence · **Status:** RESIDUAL

At `atc-node` HEAD `821d049efc5b592e4728b36b64038d4ce5e7d2c6`:
- `src/main.rs`, blob `bc2f7ac465a571cd40264fb74038dc514e5d6aa0`, explicitly says Devnet-only, no TLS, authentication, node-to-node Gossip or block production.
- `src/rpc.rs`, blob `ebd9dc34376f055141b9b115d60da0ec97016191`, implements CHAIN_ID, BOOT_HASH, PEERS and PING only; no transaction submission or balance method in the inspected dispatch.
- Evidence blob `74bd3c81853f492a830d24288f799ac0005a30c2` binds a historical PASS to old commit `e09463f3a9a562ba6f9fb144c658bd127d06fb3b`; implementation partial, security not audited, conformance not verified.

Do not treat this as production L1 node or transaction-to-state completion. Confirm intended Devnet harness/support role versus duplicate node authority.

### KECS-SRC-012 — ATC-Compute is scheduler-only in inspected source

**Severity:** P1 · **Status:** RESIDUAL / NOT VERIFIED

At `atc-compute` HEAD `89d833edf338085d6141b0c703ebf92a0db83a5e`:
- `src/scheduler.rs`, blob `975d22aa06089f64e760daff80416c3965f26c25`, implements a bounded FIFO slot scheduler only; comments disclaim job identity, execution, verification, settlement and consensus.
- Requirements matrix blob `6fc5463f71bc654c02b6d782dd8fefed0f6934b3` says ATC-COMP-500..509 remain SPEC-DRAFT and job schema, worker runtime, metering, attestation, verification and settlement are not implemented in the inspected baseline.
- Evidence blob `3bd44040f50d2ef1762ea2ea96869cebff7546d1` binds historical PASS to old commit `d090e022e8d99b036e6b5dffdccd7a6dcd9434c1`; security not audited and conformance not verified.

Only scheduler source presence is established; decentralized compute/attestation/settlement are not verified. Compute must not create alternate L1 issuance/consensus policy.

### KECS-SRC-013 — Standalone ATC-VM source is frozen migration history

**Severity:** P1 · **Status:** OPEN under #143

Standalone `atc-vm` contains `src/vm.rs` and `tests/exec_chain_e2e.rs`, but registry states its canonical implementation migrated to `a-townchain/components/vm`. Its evidence is old-commit-bound. The relationship between this source and current canonical monorepo source was not executed or proven in this pass. Do not use it as current acceptance target.

### KECS-SRC-014 — Consensus function catalog is stale; consensus specifications remain draft

**Severity:** P0 conformance / P1 inventory · **Status:** RESIDUAL — [atc-algorithm#18](https://github.com/A-TownChain-Okosystems/atc-algorithm/issues/18)

`atc-algorithm/docs/FUNCTION_CATALOG.md`, blob `62b55e1555effa1b6c76da10b897d821ae7d317e`, states it is bound to an earlier source tree `5a5628044ef4daacca943062eac3fd27a2eaec93`. It identifies ATC-CONSENSUS-301..307 as drafts and the consensus engine as a development skeleton; hash/PoH encoding, validator weighting, overflow, fork choice, finality, PoW difficulty and hybrid-selection semantics need normative decisions and conformance vectors. Evidence binds to old commit `45bd92cbbc4b795ea8539069a86b9e7628e76b2c`.

Do not promote consensus conformance from stale catalog/test records. Canonical consensus is registered under `a-townchain/components/algorithm`; standalone repository is frozen.

### KECS-SRC-015 — Contract and SDK evidence is stale; source presence does not establish conformance

**Severity:** P1 · **Status:** RESIDUAL

- `atc-contracts` HEAD `72c4fa27427b02d1c55e1802978c59b78dc2d266`; evidence blob `a4d6233444b950708d77c4f01793f3042dc78c62` binds old commit `e9934186f097c93c6c8a41082efdc8b7e8c46e34`, reports partial implementation, historical tests, security not audited and conformance not verified. `ATC-SCF-001` defines a native .atc-to-ATC-VM pipeline; source tree has native contract files and a Solidity bridge test. No current-HEAD compiler/VM conformance run was executed.
- `atc-sdk` HEAD `11e18587a4c2ada631af88f99e74c7582bccb92b`; evidence blob `07d9292630d4103785fc9b63663c02a0d01d6c51` binds old commit `e13ec7686795603be3d7101914ea744f437e8c1b`, reports partial implementation, historical tests, security not audited and conformance not verified. SDK code is nested under `modules/atc-sdk` and `modules/atc-cli`, not repository-root `src/lib.rs`.

Refresh evidence on exact current SHAs and validate against canonical transaction, crypto, ABI and VM contracts. No duplicate SDK/wallet/signing implementation authorized.

### KECS-SRC-016 — ATC Engineering fleet inventory is stale

**Severity:** P1 · **Status:** RESIDUAL

`atc-engineering/docs/FLEET_INVENTORY.md`, blob `2c03aae1a643c03486bc88df9474638520a0c457`, says last synchronized 2026-09-16 and marks listed repositories DISCOVERED. It is not the 2026-12-04 census (33 total, 26 non-archived, 7 archived). Evidence blob `45db339d3e7e2471b54a189cd25ea959614b4136` binds old commit `55f4a5d018a0724cacdd9a10f2dc6882c845f15c` and says pending CI/current evidence.

Reconcile fleet inventory with WP-01; do not infer audit completion from inventory.

### KECS-SRC-017 — ShivaCore support evidence corroborates GlobusOS, but registry remains contradictory

**Severity:** P0 TCB ownership · **Status:** OPEN — [atc-standards#142](https://github.com/A-TownChain-Okosystems/atc-standards/issues/142)

At `atc-shivacore` HEAD `d817de2deccb348f7f3bc82eb13ec015992aa7b8`, evidence blob `f28906fdaba2720507cf41626a5c5e1dd4514f77` identifies this as supporting governance/specification/tooling, declares `canonical: false`, and places kernel implementation in GlobusOS. It binds old commit `dd5d4bc46f87c3b125b7472e276b6f99cc286a64`; tests not run. This corroborates GlobusOS ownership but cannot override normative registry.

## Evidence status summary

| Repository | Evidence binding | Status |
|---|---|---|
| atc-contracts | `e993418…` | PARTIAL / NOT VERIFIED |
| atc-sdk | `e13ec76…` | PARTIAL / NOT VERIFIED |
| atc-vm | `22fb37d…` | FROZEN MIGRATION SOURCE / NOT CURRENT |
| atc-algorithm | `45bd92c…` | FROZEN MIGRATION SOURCE / NOT CURRENT |
| atc-engineering | `55f4a5d…` | PENDING CURRENT CI |
| atc-compute | `d090e02…` | SCHEDULER ONLY / NOT VERIFIED |
| atc-node | `e09463f…` | DEVNET-ONLY / NOT VERIFIED |
| atc-shivacore | `dd5d4bc…` | SUPPORT REPOSITORY / NOT CURRENT |

## Limitations

No local builds/tests or current Actions job/step logs were executed/fetched for these repositories. Historical PASS records are not current HEAD evidence. This is not a full 16-area audit. No source, registry, ownership or lifecycle changes were made.
