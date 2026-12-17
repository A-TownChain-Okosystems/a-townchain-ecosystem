# G1 Differential Test Plan — VM and Consensus

**Date:** 2026-12-07  
**Scope:** Audit-only test specification. No implementation or normative standards changed.  
**Status:** PROPOSED — tests not executed by this document.

## 1. Evidence baseline

| Source | Path | Blob SHA |
|---|---|---|
| Monorepo PoH | `a-townchain/components/algorithm/src/poh.rs` | `75a62238e2a3e4083caa6e420c2de3f215e28450` |
| Standalone PoH | `atc-algorithm/src/poh.rs` | `a73c320cd2f6c2140f97928ebfa21d212f0fa550` |
| Monorepo proposer selection | `a-townchain/components/algorithm/src/selection.rs` | `eab1723f3a3652df84a6c676bd252c9880469d9c` |
| Monorepo VM | `a-townchain/components/vm/src/vm.rs` | `54904bfda28eb8d0b81910ef1f9de0c4cc306e84` |
| Monorepo artifact decoder | `a-townchain/components/vm/src/artifact.rs` | `122bf399f3c36db4a668d8f19187e6291bb11ac3` |
| Monorepo envelope | `a-townchain/components/vm/src/envelope.rs` | `b253ffc3ad2b3b2e8bcc15bd2810119304d52f5d` |

## 2. Confirmed PoH invariant divergence

Standalone `PohChain::verify` rejects any non-empty chain whose first tick is not slot 0. Monorepo `verify` starts checking at index 1 and has no first-tick slot-zero assertion.

**Minimal regression vector:**
1. Construct `PohChain::genesis(seed)`.
2. Change only `ticks[0].slot` from 0 to 5; leave hash unchanged.
3. Call `verify()`.

Expected:
- Standalone implementation: `false`.
- Monorepo implementation: `true` for the one-element chain, because the link loop is empty and slot 5 is not `u64::MAX`.

This is a confirmed behavior divergence and a regression candidate against the standalone invariant. It is not yet a normative protocol defect until the approved PoH specification is checked. Add a dedicated test `nonzero_genesis_slot_is_rejected` and resolve expected behavior with the consensus/standards owner.

**Empty chain is a separate case:** both sampled implementations return `true` from `verify()` for an empty tick vector, while `tick()` returns `MissingGenesis`. Do not conflate this existing behavior with the nonzero genesis-slot divergence. The semantics of verifying an empty chain require a separate explicit decision.

## 3. Differential test matrix

| ID | Component | Input / condition | Required assertion | Status |
|---|---|---|---|---|
| POH-01 | PoH | one tick, first slot = 5 | reject unless approved spec says otherwise | regression candidate |
| POH-02 | PoH | empty chain | explicit documented contract for `verify` | unresolved |
| POH-03 | PoH | first slot = 0, valid subsequent links | accept | baseline |
| POH-04 | PoH | mutate intermediate hash | reject | existing test |
| POH-05 | PoH | previous slot = `u64::MAX` | reject extension and invalid chain | existing test |
| SEL-01 | proposer | total stake = 0 | return None | existing test |
| SEL-02 | proposer | total = `u64::MAX` and total > `u64::MAX` | pin deterministic outputs with cross-version vectors | missing |
| SEL-03 | proposer | total = `u128::MAX` | accept if representable | existing boundary test |
| SEL-04 | proposer | sum exceeds `u128::MAX` | fail closed | existing test |
| VM-01 | arithmetic | add/mul/sub at u64 boundaries | pin error/result compatibility by generation | missing |
| VM-02 | gas | every opcode at budget cost-1, cost, cost+1 | exact out-of-gas boundary | missing |
| VM-03 | rollback | mutate storage, then fail/revert/out-of-gas | state and stack restored | required |
| VM-04 | control flow | jump out of range and unreachable code | reject before mutation | existing verifier paths; test coverage to confirm |
| VM-05 | generation | v2 opcodes encoded as generation 1 | decoder and direct VM verifier reject | gate present; vector coverage to confirm |
| ENV-01 | ATCE | valid envelope with malformed inner stream | reject via shared ATCB stream decoder | required |
| ENV-02 | ATCE | tampered digest / trailing bytes / count mismatch | reject with stable code and offset | required |
| CTX-01 | context | search all consumers of removed `TX_DOMAIN` | no unresolved consumer/API dependency | not performed |

## 4. Acceptance requirements

1. Store test vectors as versioned fixtures with input bytes, expected result/error, generation, and digest.
2. Execute both historical standalone and current monorepo implementations against shared vectors where the APIs permit it.
3. Where algorithms intentionally differ (FNV-1a vs ATC-HASH-001; u64 vs u128 stake), do not require equal outputs. Instead require deterministic golden vectors, explicit protocol-version binding, and a ratified migration/activation rule.
4. Record exact source HEAD, Cargo.lock/workspace state, command, test output, and artifact SHA-256 for each run.
5. Do not mark CI_VERIFIED or E2E_VERIFIED based solely on a source review or a local test specification.
6. Do not modify the implementation or normative standards under this audit-only PR.

## 5. Open decisions

- Is ATC-HASH-001 approved for consensus-critical PoH and proposer selection, or remains Devnet-grade pending F-067?
- Is u128 stake and the new ticket derivation a ratified consensus transition?
- Must PoH verification reject empty chains, and must every non-empty chain begin at slot 0?
- Is checked arithmetic the normative ATCB-v1 behavior, despite divergence from standalone wrapping arithmetic?
- Which approved standard owns the gas schedule, opcode set, ATCB generation rules, and ATCE digest domain?
- What is the compatibility disposition for the removed `TX_DOMAIN` constant?

**Release implication:** VM/consensus protocol compatibility remains NOT ESTABLISHED. No mainnet-readiness, E2E_VERIFIED, or VERIFIED claim is supported by this plan.
