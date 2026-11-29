# ATC-L2 — Master Architecture, Core Data Contract and Integration Plan

**Document class:** Architecture / integration contract (non-normative until ratified in `atc-standards`)  
**Status:** `PROPOSED / BLOCKED`  
**Scope:** Native A-TownChain rollup settling to canonical A-TownChain L1  
**Control-plane owner:** `a-townchain-ecosystem`  
**Implementation rule:** Standalone First · Native Implementation · Ecosystem Second

> This document records the target architecture and acceptance contracts. It does not claim that a rollup, proof verifier, data-availability system, bridge, forced-inclusion path, or L1 settlement integration is implemented or secure. Normative protocol rules belong in `atc-standards`; executable code belongs only in the existing component SSOTs.

## 1. Architecture decision and terminology

The target is an ATC-native rollup whose state transitions are settled and verified by A-TownChain L1. The proof model is not an open optimistic-vs-validity choice: approved normative `ATC-STD-ZKP-008 v1.1.0` mandates cryptographic validity proofs for every state-root transition (REQ-ZKP-804) and prohibits rollup construction before the base ZKP verification standards 001–007 are satisfied (REQ-ZKP-803). The implementation design, verifier backend, circuit/public-input contract and L1 integration remain open engineering work, subject to that binding validity-proof direction. Changing to an optimistic model requires a formal standards change.

**Layer terminology guardrail:** “L1/L2” in this document means protocol Layer 1 and protocol Layer 2. The ecosystem architecture also uses responsibility-domain numbering where L2 is Blockchain Core & Consensus, L3 is deterministic execution/ATC-VM, and L4 is scaling/rollups. These numbering systems must not be conflated or silently renumbered.

## 2. Ownership and SSOT boundaries

| Responsibility | Canonical owner | Boundary |
|---|---|---|
| L1 consensus, canonical blocks, state transition, settlement/finality | `a-townchain` | Sole L1 implementation authority |
| L1 execution VM | `a-townchain/components/vm` | Reuse canonical ATC-VM; no L2 fork of the VM |
| Consensus/algorithm contracts | Existing canonical algorithm path in `a-townchain`, subject to ownership reconciliation | No second consensus engine |
| Normative protocol contracts, encodings, registry | `atc-standards` | Sole normative SSOT |
| ZK/proof primitives and verifier implementation | Existing `atc-zkp` / canonical proof owner after source audit | No duplicate proof stack |
| Bridge/interop implementation | Existing `atc-interop` / canonical bridge owner after source audit | No parallel bridge |
| SDK, RPC/client interfaces | `atc-sdk` | Client integration only; not consensus authority |
| Rollup integration, cross-repo gates, evidence aggregation | `a-townchain-ecosystem` | Control plane; no domain implementation |
| Explorer/indexing | Existing explorer/indexer SSOTs | Read model only; never settlement authority |

Imported subtrees are snapshots, not implementation authority. Every integration must pin the source repository, branch, full commit SHA, path and blob SHA.

## 3. Logical system model

The following are responsibility boundaries, not claims that the modules currently exist:

1. **L2 transaction ingress:** authenticated transaction submission, chain/rollup identity binding, replay protection, admission limits and deterministic rejection.
2. **Rollup coordinator / sequencer:** ordering, batch formation, publication of pending batches and status tracking. A single sequencer is a liveness assumption and must not become a custody or state authority.
3. **Canonical execution:** deterministic execution through the existing ATC-VM contract. No forked VM, alternate opcode semantics, or second state-transition implementation.
4. **State commitment:** deterministic L2 state root and batch commitment, bound to the previous accepted root, rollup identity, batch number, protocol version and transaction/data commitment.
5. **Data availability:** sufficient authenticated data for an independent participant to reconstruct the committed L2 state and verify/exit without sequencer cooperation. `ATC-STD-ZKP-008` normatively assigns DA verification to the L1 DA layer (REQ-ZKP-802) and requires transaction data availability on L1 (REQ-ZKP-805). The concrete encoding, publication, retention, retrieval and sampling/reconstruction mechanism still requires an implementation contract and evidence.
6. **Proof generation:** produce cryptographic validity proofs for each state-root transition, under the approved ZK-rollup standard. Proof public inputs must bind rollup identity, parent/new state roots, batch/data commitments, protocol version and the canonical L1 context.
7. **L1 settlement verifier:** accept a state update only when all canonical L1 checks pass; verifier and upgrade authority must be explicitly governed.
8. **Deposit path:** L1-finalized deposit event/message with unique message ID, canonical finality reference, replay protection and deterministic L2 credit.
9. **Withdrawal path:** L2 burn/exit commitment, proof of ownership and L1 authorization; withdrawals must be bound to finalized state and consumed exactly once.
10. **Forced inclusion / escape hatch:** protocol-defined way to progress or exit when the sequencer/prover is unavailable or censoring. This is a hard security requirement, not an optional roadmap feature.
11. **Observability and clients:** SDK/RPC/indexer expose pending, proven, accepted/finalized and withdrawn states without presenting sequencer acknowledgement as L1 finality.

## 4. Core data model — fields requiring normative ratification

The following is a minimum field inventory, not a frozen serialization or a claim that the types already exist.

### 4.1 Rollup identity/configuration

- `rollup_id`: globally unique, immutable protocol identifier.
- `l1_chain_id`: canonical L1 chain identity; A-TownChain chain ID is 658467.
- `genesis_commitment`: immutable initial L2 state commitment.
- `protocol_version` and `vm_version`: explicit compatibility context.
- `proof_system_id`: selected, versioned proof system; unset until formal decision.
- `da_mode`: selected DA mode and availability commitment; unset until formal decision.
- `config_commitment`: hash of all consensus-critical configuration.
- `activation_height` / `deactivation rules`: governed activation and migration semantics.

### 4.2 L2 transaction envelope

- `rollup_id`, `l1_chain_id`, `sender`, `nonce`, `recipient`, `asset_id`, `amount`, `fee`, `payload`, `protocol_version`, `signature`.
- Canonical encoding, integer widths, signing algorithm, domain separation and golden vectors must be inherited from ratified ATC standards. Do not assume the disputed L1 TX contract is resolved.
- All arithmetic must be checked; overflow, underflow, invalid encoding, replay, stale nonce and wrong chain/rollup identity fail closed.

### 4.3 Batch header / commitment

- `rollup_id`, `batch_number`, `parent_batch_commitment`.
- `pre_state_root`, `post_state_root`.
- `tx_data_commitment`, `tx_count`, `da_commitment`.
- `execution_commitment` or deterministic execution trace commitment, if required by the selected proof system.
- `proof_system_id`, `proof_commitment`, `protocol_version`.
- `l1_inclusion_reference` and lifecycle status must be modeled separately from the cryptographic batch header if they are not consensus-committed fields.

### 4.4 L1 settlement record

- Rollup identity, batch number, parent and new state commitments.
- Canonical L1 block/height and transaction reference.
- Proof/verifier version and verification result.
- DA commitment/reference and availability status.
- Finality reference from the canonical L1 finality mechanism.
- Replay/uniqueness key for exactly-once acceptance.
- Upgrade/configuration commitment effective for the batch.

### 4.5 Deposit and withdrawal messages

Every cross-layer message requires: unique message ID, source/destination domain, sender/recipient, asset identifier, amount, nonce or sequence, payload hash, source-finality reference, consumption marker, and protocol version. Deposits must not be credited before the source L1 event is finalized. Withdrawals must not be paid twice, and a sequencer cannot veto a valid unilateral exit.

## 5. Required state machines

### 5.1 Batch lifecycle

`RECEIVED → ADMITTED → ORDERED → EXECUTED → DATA_PUBLISHED → PROOF_PENDING → PROOF_SUBMITTED → L1_ACCEPTED → L1_FINALIZED`

Failure branches must be explicit: `REJECTED`, `CHALLENGED`, `INVALID`, `EXPIRED`, `REQUEUED`, `HALTED`. No state may be promoted based only on sequencer assertion. L1 acceptance and L1 finality are distinct states.

### 5.2 Deposit lifecycle

`L1_SUBMITTED → L1_FINALIZED → MESSAGE_PROVEN → L2_CREDITED`

A duplicate message ID must be rejected idempotently. Reorg handling must follow the canonical L1 finality contract; no pre-finality credit.

### 5.3 Withdrawal lifecycle

`L2_REQUESTED → L2_BURNED/LOCKED → EXIT_PROVEN → L1_AUTHORIZED → L1_PAID`

The exact order of burn/lock and proof creation must be specified by the chosen protocol. A timeout or sequencer outage must not destroy the user's exit right. Exactly-once payment and replay protection are mandatory.

## 6. Security invariants

1. **No unproven state acceptance:** L1 must reject a state transition unless the approved proof/challenge condition is satisfied.
2. **State continuity:** each accepted batch must extend exactly one canonical parent commitment.
3. **Determinism:** the same valid inputs and protocol version produce the same state root.
4. **Data recoverability:** independent users can reconstruct state and exit from published data without trusting the sequencer.
5. **Unilateral exit:** sequencer/prover censorship or outage cannot permanently lock valid user funds.
6. **Replay resistance:** transaction, deposit, withdrawal and batch identifiers are domain-separated and consumed exactly once.
7. **Finality binding:** settlement and exits refer to canonical L1 finalized state, not merely a local proposal or RPC response.
8. **Fail-closed upgrades:** verifier, VM, DA and protocol upgrades are versioned, governed and cannot retroactively reinterpret accepted commitments.
9. **No privileged balance mutation:** sequencer, prover, relayer and operator roles cannot arbitrarily mint, burn or redirect assets.
10. **Resource safety:** bounded batch size, proof input, execution gas/compute, memory, queue growth and verification cost.
11. **Key separation:** transaction, consensus, prover, sequencer and upgrade authorities have purpose-specific key contracts.
12. **No duplicate SSOT:** no second VM, L1 state, consensus engine, bridge, proof verifier or canonical wallet.

## 7. Mandatory L1 prerequisites — implementation blockers

Tracked in [a-townchain#125](https://github.com/A-TownChain-Okosystems/a-townchain/issues/125):

- Active Node must consume admitted transactions; production submit/RPC path must exist.
- Canonical account/balance/nonce state and deterministic state transition ownership must be resolved.
- Nonce overflow must fail closed; mempool reservation/requeue/commit lifecycle must be atomic.
- VM execution must be connected through a cycle-free interface to the active Node path.
- Active block model must carry and validate typed consensus-critical commitments, including state root, in conformance with the existing protocol contract.
- Durable state commit, restart recovery and independently verifiable distributed finality must be demonstrated.
- Consensus implementation ownership must match the normative and repository SSOT.

### Normative prerequisite

[atc-standards#53](https://github.com/A-TownChain-Okosystems/atc-standards/issues/53) tracks the frozen transaction signing/amount contract conflict. No rollup transaction encoding or bridge message signing format may silently choose one side. Resolve through the standards lifecycle and publish canonical positive/negative golden vectors first.

## 8. Existing candidate assets — not accepted as implementation evidence

- `a-townchain/components/zkp/docs/ZKP_ARCHITECTURE.md`: architecture candidate only.
- `a-townchain/components/interop/modules/atc-bridge/proofs/state_proof.atc`: previously inspected functions were descriptive placeholders, not demonstrated proof verification.
- `a-townchain/modules/atc-zkp/ARCHITECTURE.md`: design description only; implementation, build, tests and L1 wiring must be independently established.
- `atc-zkp` and `atc-interop` repositories: inspect exact current HEAD, code, tests, dependencies and workflows before assigning implementation ownership.

Do not infer that a verifier, bridge, DA layer, or rollup exists from a README, architecture diagram, directory, stub, or test-only helper.

## 9. Phased implementation plan and gates

| Phase | Work | Owning SSOT | Exit criteria |
|---|---|---|---|
| P0 — source inventory | Pin exact HEADs; inspect standards, L1, VM, ZKP, bridge, SDK; source-backed gap matrix | Each source repo; ecosystem aggregates | All findings have path/symbol/blob SHA and evidence status |
| P1 — normative contracts | Freeze transaction/message encoding, batch header, state transition, proof, DA, deposit/withdrawal, upgrade and finality contracts | `atc-standards` | Approved versions + canonical vectors + migration policy |
| P2 — L1 settlement foundation | Resolve L1#125 blockers and expose a canonical, durable, finalized state-commitment acceptance boundary | `a-townchain` | Multi-node E2E and restart/recovery evidence |
| P3 — validity-proof/DA implementation | Satisfy ZKP standards 001–007 first; implement the approved validity-proof path and L1 DA requirements without inventing a second proof/DA SSOT | Existing proof/DA SSOTs + `atc-standards` | Cryptographic positive/negative vectors, independent verifier, DA reconstruction/availability evidence, adversarial tests and normative conformance |
| P4 — rollup execution | Reuse ATC-VM; deterministic executor, coordinator, batch lifecycle and commitments | Canonical execution/rollup owner to be confirmed | Golden vectors and deterministic replay across independent nodes |
| P5 — settlement and exits | L1 proof acceptance, deposits, withdrawals, forced inclusion/exit | L1 + existing interop owner | Adversarial E2E, exactly-once tests, censorship/outage tests |
| P6 — SDK/operations | SDK/RPC, monitoring, recovery, upgrade operations, runbooks | `atc-sdk` and owning repos | Client-to-L1 E2E and operational recovery drills |
| P7 — release gate | Independent security review, performance/cost review, exact-SHA release evidence | Ecosystem control plane | All mandatory gates pass; no open P0/P1 blockers |

## 10. Required verification matrix

Every implementation claim must include:

- Repository, branch, full commit SHA.
- File path, symbol and blob SHA.
- Test command, environment, test count, exit code and negative/boundary/property cases.
- Actions run ID → job ID → step name → logs and exit status.
- Artifact SHA-256, where artifacts are produced.
- E2E topology and independent node identities for distributed claims.
- Restart/recovery and data reconstruction evidence.
- Explicit status: `IMPLEMENTED`, `TESTED`, `CI_VERIFIED`, `E2E_VERIFIED`, `VERIFIED`, `RESIDUAL`, `BLOCKED`, or `EXCLUDED`.

A green CI run is not equivalent to security verification. No status is inherited from a previous commit.

## 11. Current disposition

- Target: ATC-native rollup settling to A-TownChain L1 — `PROPOSED`.
- Proof model: `VALIDITY-PROOF / ZK ROLLUP MANDATED` by approved `ATC-STD-ZKP-008 v1.1.0`; implementation readiness remains `BLOCKED` by REQ-ZKP-803 base-verifier prerequisites and missing L1 integration.
- DA requirement: `L1 DATA AVAILABILITY MANDATED` by REQ-ZKP-802/805; concrete DA implementation and evidence remain `BLOCKED`.
- Sequencer and forced-inclusion protocol: `NOT IMPLEMENTED / BLOCKED`.
- L1 verifier and settlement contract: `NOT VERIFIED / BLOCKED`.
- Deposits/withdrawals: `NOT VERIFIED / BLOCKED`.
- Production readiness: `NOT READY`.

**Immediate next action:** complete P0 evidence inventory against current exact repository HEADs and close the normative/L1 blockers before any security-critical rollup code is merged.

## 12. Change control

This file is an architecture/control-plane document. Normative changes must be proposed and approved in `atc-standards`. Domain code changes must be made in the canonical implementation repository on a feature branch with tests and a pull request. Never implement protocol rules solely in this document or in the ecosystem integration repository.


## 13. Work-package status register — exact current snapshot

This table is the operational status view for this plan. Statuses are evidence-scoped and must be refreshed when the relevant head or workflow changes.

| Work package | Status | Evidence / gate |
|---|---|---|
| Master architecture document | `CREATED — DRAFT` | This file; blob `e56c179c7922dc988596879795790cd3bd99cafa` is the original PR snapshot; updated by the current PR branch commit after this addendum |
| GitHub linkage | `DONE` | ATC-L2 #216, L1 #125, normative #53, PR #260 |
| SSOT and integration model | `DOCUMENTED — NORMATIVE RECONCILIATION REQUIRED` | Existing responsibility boundaries recorded; ATC-STD-ZKP-008 and the pre-existing L1 Phase-0 matrix add binding constraints below |
| Documentation PR | `OPEN / DRAFT` | PR #260; merge only after required checks and review; no merge performed |
| GitHub Actions | `FAILED / PENDING` | Exact run/job evidence in §15; some checks passed, several failed, CodeQL Rust still running at last poll |
| L1 transaction/state integration | `BLOCKED — P0` | a-townchain#125; normative TX contract #53/#50; active node still runs rounds with empty transaction slice |
| L2 validity-proof verifier and L1 settlement | `PARTIAL PRIMITIVE / BLOCKED INTEGRATION` | atc-zkp contains Groth16 equality-square proving/verifying code, but no rollup state-transition circuit/public-input contract or canonical L1 settlement wiring is evidenced; EnvelopeVerifier only validates envelope metadata |
| L2 data availability | `NORMATIVE REQUIREMENT / IMPLEMENTATION BLOCKED` | ATC-STD-ZKP-008 REQ-ZKP-802/805 requires L1 DA; concrete publication/reconstruction/retention path not evidenced |
| Deposits, withdrawals, forced inclusion and escape hatch | `BLOCKED` | REQ-ZKP-806/807 mandate escape hatch and L1 forced inclusion within 24 hours; no verified end-to-end implementation evidenced |
| Productive L2 code integration | `NOT STARTED — INTENTIONALLY GATED` | Must wait for P0/P1 prerequisites and proof/DA contracts |

## 14. Sharpened blocker order and dependency graph

The order below is mandatory. A downstream gate cannot be marked complete by a local stub, SDK-only implementation, green unrelated CI, or documentation claim.

### G0 — Normative transaction contract (P0)

- Resolve frozen `ATC-STD-600 v1.3.0` against the transaction contract tracked in `atc-standards#53` and #50.
- Current frozen ATC-STD-600 §5.1/§5.2 specifies amount `u64` and Ed25519. The SDK's inspected `typescript/chain-identity.ts` encodes amount as `u128`; issue #53 tracks the secp256k1 target versus frozen Ed25519 requirement.
- Freeze exact signing preimage, amount widths, signature algorithm, key encoding, tx-id derivation, domain separation, canonical serialization and positive/negative golden vectors through standards change control.
- Until this gate closes, no L2 transaction envelope, deposit/withdrawal message signing, batch transaction root or cross-layer replay domain may be treated as canonical.

### G1 — Canonical L1 account-state and ingress (P0)

- Establish the single authoritative account/balance/nonce/stake state and the deterministic transition function.
- Connect authenticated RPC submission → admission → mempool reservation → proposal → execution. The inspected Node main still calls `run_round(..., &[], ...)`; the RPC source exposes status/identity/DID reads but no production transaction-submit method.
- Fix checked nonce progression and atomic reservation/requeue/commit semantics.
- Do not let SDK clients or sequencers become alternate state authorities.

### G2 — Execution, block commitments and durable finality (P0)

- Reuse the canonical ATC-VM; define a cycle-free Node/VM boundary and avoid a second chain.
- Reconcile active block serialization with existing `ATC-PROTO-BLOCK-001`; do not create a parallel header. Require canonical `tx_root`, `state_root`, fee commitment and deterministic bytes as specified by the applicable protocol version.
- Demonstrate durable atomic state commit, restart/recovery, multi-node signed vote exchange, persistent independently verifiable finality and state-root continuity.
- Only after G0–G2 can L1 be a credible rollup settlement boundary.

### G3 — Base ZKP standards and verifier readiness (P0/P1)

- `ATC-STD-ZKP-008 v1.1.0` is approved and normative. REQ-ZKP-803 explicitly prohibits rollup construction before base ZKP verification standards 001–007.
- Audit and satisfy those prerequisites before rollup runtime construction.
- The separate `atc-zkp` repository has a Groth16 BN254 verifier for the equality-square example. Its `EnvelopeVerifier::verify` only validates envelope bounds/system/circuit ID; it does not cryptographically verify a proof. It must not be used as an L1 validity verifier.
- No production rollup circuit, L1 verifier call, versioned verifier governance or state-transition public-input binding is currently evidenced by this audit.

### G4 — L1 data availability (P1)

- Implement REQ-ZKP-802/805: L1-side DA verification and transaction data availability on L1.
- Specify canonical data encoding, batch/data commitments, retention, independent retrieval/reconstruction, pruning/recovery and availability failure behavior.
- DA is a normative requirement; its implementation mechanism is not yet verified.

### G5 — Sequencer resilience, forced inclusion and exits (P1)

- Implement REQ-ZKP-806 escape hatch and REQ-ZKP-807 forced L1 inclusion within 24 hours.
- Specify censorship handling, sequencer/prover outage, unilateral exit, proof timeout, finalized withdrawal and exactly-once payment.
- No production deposits, withdrawals or bridge transfers until adversarial E2E and recovery evidence exists.

Dependency order: `G0 → G1 → G2 → G3 → G4 → G5`. Some standards and source audits can proceed in parallel, but no dependent production implementation may bypass its gate.

## 15. Exact source-audit snapshot and CI evidence

### Repository baselines observed

| Repository | Default-branch commit SHA | Audit result / relevant evidence |
|---|---|---|
| `a-townchain` | `bd79758a6045bef09472e2dc1fce98551f15fb04` | Node main blob `089583ab416bbb62d5827fc87dd793d70f0ce154`; RPC blob `8575ed187bb04f1df99d31ef6ff40088938c7469`; VM manifest blob `3bc54580a25d6295922d453d6426cdace0742fe8`. Empty transaction slice and no submit RPC remain evidenced. |
| `atc-standards` | `5ef28537b8d076dd9548b86ca53819d869a34d1a` | ATC-STD-600 blob `7f08b2f1a9047f8843fb977ca8bdf48b9438439d`; ZKP-008 blob `24e14052997b1945b79334f8f010a804e0c02301`. Frozen TX conflict and approved ZK-rollup requirements are normative blockers. |
| `atc-zkp` | `a284eeab3dfea29ad4fd56855541978e229e5dbc` | Workspace manifest blob `8b856de4f9ab7f546ad0a729e4d8580e0411c45e`; verifier blob `d1fde7f31372737ac23c77d65a4604e3afa4cd03`; core blob `72d4f03360ba082bbd86deb5a0d81b4c71c712c6`; prover blob `8096f41c8d328424c7fc9e0de8bc00698df49846`; circuits blob `a0217bb0b1d7b48bafa9ec66313ddb154e889a13`. Primitive Groth16 example exists; rollup/L1 integration not evidenced. |
| `atc-interop` | `5905fca02274704a00bdf708948180bc211a46d3` | Repository is archived. Treat as historical evidence only, not active implementation owner. |
| `atc-sdk` | `11e18587a4c2ada631af88f99e74c7582bccb92b` | README blob `7b4d1c496fac24e1446549899c3e36fad9f02274`; signing preimage blob `dddaf8a36651bbc081e5a8a551ba1e29343b7d2d`; ATCLang client stub blob `9d5205c3fb64cb8e2c241a76c20d39710aa1a23b`. SDK is client-only, not consensus/VM authority; u128 amount encoding conflicts with frozen STD-600 u64. |
| `a-townchain-ecosystem` | `efafee46e03a58b64d4a7c64d9290f3ab206354b` | Control-plane base for PR #260; this repository owns architecture/evidence coordination, not domain runtime code. |

### Existing L1 Phase-0 evidence artifact

A pre-existing source-side evidence matrix already exists at `a-townchain/ecosystem/docs/rollups/ATC_L2_PHASE0_EVIDENCE_MATRIX.md`, blob `a1cc3ee13db01d8f2491b7df18443b87bc5a9859` on the audited `a-townchain` head. It already records:
- approved ATC-STD-ZKP-008 validity-proof and L1 DA constraints;
- REQ-ZKP-803 prerequisite chain;
- legacy `modules/atc-zkp` and bridge proof stubs;
- L1 state-root and chain-boundary gaps.

This ecosystem master plan supplements that source-side matrix; it does not replace or fork its ownership. The source-side matrix must be reconciled with the newer standalone `atc-zkp` repository before implementation.

### GitHub Actions for PR #260 head `5b95cecde3464fcceb3c5af1ac1f4607d9d5797e`

All listed runs are bound to the exact PR commit, not inherited from another SHA.

| Workflow | Run ID / number | Result at last poll | Diagnostic |
|---|---:|---|---|
| Security Assurance Pipeline | `46272174250 / #505` | `SUCCESS` | Completed successfully |
| Repository Governance | `46272174218 / #4728` | `SUCCESS` | Completed successfully |
| Determinism Gate | `46272174210 / #2101` | `FAILURE` | `a-townchain-python` and `a-townchain-rust` jobs failed |
| Ecosystem Release Readiness | `46272174140 / #1786` | `FAILURE` | JS package, Rust manifest, repository integrity and Python jobs failed |
| Blockchain Core Integration | `46272174174 / #1678` | `FAILURE` | Rust format checks failed across six component jobs; SDK E2E skipped |
| ATC Test Suite | `46272174181 / #2101` | `FAILURE` | a-townchain Ruff found one error; Aurora Vitest workers failed to start with `TypeError: Cannot read properties of undefined (reading 'bind')` |
| Ecosystem Integration | `46272174420 / #1461` | `FAILURE` | Integration crate command failed: package ID `atc-ecosystem-integration` did not match any packages |
| CodeQL | `46272174147 / #1812` | `IN_PROGRESS` | Python and TypeScript completed successfully; Rust analysis still running |

The observed failures are in broad repository validation jobs and are not, by themselves, evidence that the documentation file caused them. They nevertheless mean the commit's full check set is not green. PR #260 remains draft/open; do not merge until required checks are green or formally dispositioned and the architecture review is approved.

### Status discipline

- The source audit above is a point-in-time inspection, not a local build or security review.
- No L2 production source code was changed by PR #260.
- The ZKP primitive test source is not proof of rollup correctness or L1 acceptance.
- A successful workflow is not a security verification; failures and pending jobs remain explicit.
- Refresh every repository SHA, blob SHA and Actions run before changing any gate status.
