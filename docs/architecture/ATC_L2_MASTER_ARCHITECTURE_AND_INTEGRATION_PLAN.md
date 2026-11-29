# ATC-L2 — Master Architecture, Core Data Contract and Integration Plan

**Document class:** Architecture / integration contract (non-normative until ratified in `atc-standards`)  
**Status:** `PROPOSED / BLOCKED`  
**Scope:** Native A-TownChain rollup settling to canonical A-TownChain L1  
**Control-plane owner:** `a-townchain-ecosystem`  
**Implementation rule:** Standalone First · Native Implementation · Ecosystem Second

> This document records the target architecture and acceptance contracts. It does not claim that a rollup, proof verifier, data-availability system, bridge, forced-inclusion path, or L1 settlement integration is implemented or secure. Normative protocol rules belong in `atc-standards`; executable code belongs only in the existing component SSOTs.

## 1. Architecture decision and terminology

The target is an ATC-native rollup whose state transitions are settled and verified by A-TownChain L1. The proof model remains an open decision: validity/ZK and optimistic/fraud-proof designs must be compared against an explicit threat model, verifier feasibility, DA guarantees, user exit guarantees, operational complexity, and measured cost/latency. Do not select one solely because it is fashionable or because a ZKP folder exists.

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
5. **Data availability:** sufficient authenticated data for an independent participant to reconstruct the committed L2 state and verify/exit without sequencer cooperation. The exact DA mechanism remains unselected.
6. **Proof generation:** produce the proof or challenge evidence required by the eventually approved settlement model.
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
| P3 — proof/DA feasibility | Compare proof systems and DA designs; implement independent verifier/availability checks only after selection | Existing proof/DA SSOTs | Reproducible benchmarks, adversarial tests, threat-model review |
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
- Proof model: `UNSELECTED`.
- DA model: `UNSELECTED`.
- Sequencer and forced-inclusion protocol: `NOT IMPLEMENTED / BLOCKED`.
- L1 verifier and settlement contract: `NOT VERIFIED / BLOCKED`.
- Deposits/withdrawals: `NOT VERIFIED / BLOCKED`.
- Production readiness: `NOT READY`.

**Immediate next action:** complete P0 evidence inventory against current exact repository HEADs and close the normative/L1 blockers before any security-critical rollup code is merged.

## 12. Change control

This file is an architecture/control-plane document. Normative changes must be proposed and approved in `atc-standards`. Domain code changes must be made in the canonical implementation repository on a feature branch with tests and a pull request. Never implement protocol rules solely in this document or in the ecosystem integration repository.
