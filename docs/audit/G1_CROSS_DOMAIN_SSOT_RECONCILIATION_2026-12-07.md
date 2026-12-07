# G1 Cross-Domain SSOT Reconciliation — VM, Consensus Algorithm and Wallet — 2026-12-07

**Audit:** KAI-WEAKNESS-2026-12-07  
**Normative repository:** `atc-standards`  
**Evidence branch:** `audit/kai-weakness-2026-12-07`  
**Scope:** Repository ownership, migration state and architecture references for ATC-VM, ATC-Algorithm and Wallet. Evidence-only; no implementation or normative standards files changed.

## Executive finding

**G1 remains BLOCKED, but the original finding is narrowed.** The current registry does not simply contradict itself: `vm_specification` and `vm_runtime` are distinct capabilities, and the registry explicitly places runtime implementation in `a-townchain/components/vm`. The unresolved issue is semantic ambiguity in the roles of `vm_specification` and `consensus_algorithm`, which is already tracked by `atc-standards/change-requests/SCR-0131.md` (PROPOSED; owner decision and §9 approval required). Architecture tables and legacy READMEs still need role-aware reconciliation.

The evidence supports the following *candidate* implementation locations, but this audit does not ratify them or alter normative standards:

- ATC-VM: `a-townchain/components/vm/`
- Consensus algorithm: `a-townchain/components/algorithm/`
- Wallet: `a-townchain/components/wallet/`

## Exact evidence

### Normative registry semantics and existing SCR

Source: `atc-standards/registry/repositories.yaml`, blob `81cb6898001804d9a1c774e302cf39248d7860fc`; existing governance record: `atc-standards/change-requests/SCR-0131.md`, blob `cdf2ffb297357e1d3e14f733ccba82c779154020`.

The registry explicitly distinguishes `vm_specification` (`atc-vm`) from `vm_runtime` (`a-townchain`, with the monorepo runtime path in its note). Therefore the earlier claim that `vm_runtime.canonical_repo: atc-vm` was incorrect and is withdrawn.

For consensus, `consensus` points to `a-townchain` and names `components/algorithm` as the implementation location, while `consensus_algorithm` points to `atc-algorithm` without specifying whether that repository owns a normative specification, governance artifacts, or implementation. The repository inventory marks `atc-algorithm` frozen/non-canonical and migrated to `a-townchain/components/algorithm`. This is a semantic ownership ambiguity, not proof of duplicate implementation or a direct YAML contradiction.

SCR-0131 already records these exact questions and defines the required owner-review sequence. This audit must reference and contribute evidence to that SCR rather than create a parallel ownership decision.

The registry also records `wallet.canonical_repo: a-townchain` and `atc-wallet` as `canonical: false`, `status: archived`, migrated to `a-townchain/components/wallet`.


### Migration provenance and SCR-ID collision

A further provenance defect was found while validating SCR-0131. The identifiers used by the migration records do not resolve consistently in the normative standards repository:

- `a-townchain` PR #22 merged on 2026-09-17 at `1056601ed8bf068077934d46d8da1229cbac8e04`. Its title labels the migration `(SCR-0126)` and its body describes the initial import of 13 components using history-preserving `git subtree`.
- The current `atc-standards/change-requests/SCR-0126.md` is a Determinism-Gate-Remediation proposal dated 2026-09-15. It is not the blockchain monorepo migration authorization.
- The subsequent `a-townchain` Issue #64 is titled `SCR-0127: Resolve missing canonical components/contracts migration`. Its comments document the 2026-10-07 contracts subtree import, the component reconciliation, and the 7 ARCHIVE / 6 FREEZE / 0 DELETE disposition.
- The current `atc-standards/change-requests/SCR-0127.md` is instead the Architecture Layer & Sublayer Acceptance Standard proposal dated 2026-10-15. It is not the migration/decommission SCR described by Issue #64.
- The current `a-townchain/MIGRATION_MANIFEST.yaml` records the 2026-09-17 import, the 2026-10-07 contracts follow-up, and references SCR-0127 for decommission. Thus `SCR-0127` resolves to different subjects in `a-townchain` migration records and `atc-standards` normative change control. This is an identifier collision / cross-repository governance provenance failure, not merely a typo.
- `SCR-0080` and `SCR-0081` preserve pre-migration ownership statements (`vm_runtime=atc-vm`, `consensus=atc-algorithm`). These must be treated as historical inputs, not silently override the later migration records and registry.
- The monorepo component READMEs retain old canonical-implementation wording. VM monorepo and standalone README blobs are identical (`2c2994b8a1ee71f766cd54af320c83023c738b73`); algorithm README blobs are identical (`ba10d755a88c4492336dae08c5adaf479d45f5a8`). This establishes documentation drift, not source-code identity or migration completeness.

**Disposition:** block SCR-0131 closure and any registry edit until the standards owner resolves the SCR-ID collision, identifies the authoritative migration/decommission decision record, and records the cross-repository reference mapping. Do not silently rename either SCR. The merged PR and Issue #64 provide migration execution evidence, but do not by themselves prove that all current runtime behavior, tests, release ownership, and conformance are reconciled.
### ATC-VM

- `a-townchain` main: `bd79758a6045bef09472e2dc1fce98551f15fb04`.
- `a-townchain/components/vm/Cargo.toml`, blob `3bc54580a25d6295922d453d6426cdace0742fe8`: package `atc-vm` exists at the migrated monorepo path.
- `atc-vm` main: `21132a49355eb5fd6ea4b8a7b4e4deb5d9be60f0`; GitHub repository metadata reports `archived=false`.
- `atc-vm/README.md`, blob `2c2994b8a1ee71f766cd54af320c83023c738b73`: still describes the standalone repository as the canonical VM implementation.

Finding: the runtime implementation location is already specified as the monorepo path by `vm_runtime`; `atc-vm` is separately designated for `vm_specification`. The standalone repository remains unarchived despite its frozen inventory state, and its README's unqualified canonical-implementation claim is stale/ambiguous against the migrated runtime. SCR-0131 requires approved normative artifacts to be inspected before retaining `atc-vm` as a specification authority. Do not treat the repository name as proof of that role.

### Consensus algorithm

- `a-townchain` main: `bd79758a6045bef09472e2dc1fce98551f15fb04`.
- `a-townchain/components/algorithm/Cargo.toml`, blob `d5c4a423a461a86bf01026621bb8a462eefc18e2`: package `atc-algorithm` exists at the migrated monorepo path and describes itself as the canonical consensus implementation MVP.
- `atc-algorithm` main: `f25b43383433766c43df6c5c494ecb70cdb4a4b7`; GitHub repository metadata reports `archived=false`.
- `atc-algorithm/README.md`, blob `ba10d755a88c4492336dae08c5adaf479d45f5a8`: still calls the standalone repository the canonical consensus repository.

Finding: the registry has a semantic ambiguity between `consensus_algorithm` (`atc-algorithm`) and `consensus` (`a-townchain/components/algorithm`). The standalone repository is not archived, although its inventory says frozen/migrated, and its README's unqualified canonical-consensus claim does not distinguish specification from implementation. This is the issue already captured by SCR-0131. No conclusion is made here about behavioral equivalence or migration completeness; that requires source-history and test/conformance comparison.

### Wallet

- `atc-wallet` main: `812a31d292364304c72cae8be6f448c130d7428e`; GitHub repository metadata reports `archived=true`.
- `atc-wallet/README.md`, blob `8d5f32ce38441855733401ffabcc473005366299`: still describes the archived repository as the canonical wallet and says the status is development.
- `a-townchain/components/wallet/Cargo.toml`, blob `7f082e6b77ebf712a24eaa551dcfb23611544062`: wallet package exists at the monorepo path.
- `a-townchain/components/wallet/README.md`, blob `07890eb773c3f67a9068c9108188adb6c4551720`: explicitly identifies `components/wallet/src/` as the canonical implementation.

Finding: registry migration and GitHub archive state align on the old repository being retired, but its README is stale and contradicts the successor declaration. The ecosystem architecture still lists `atc-wallet` as a primary repository in L2 and L7.

### Ecosystem architecture

Source: `a-townchain-ecosystem/ARCHITECTURE.md`, blob `ea3a93cdb6f66eb33caf8fd7715e184fd524b27e`.

Relevant entries:
- L0 lists `atc-shivacore` alongside `globus-os`.
- L2 lists `atc-algorithm` and `atc-wallet`.
- L3 lists `atc-vm`.
- L7 lists `atc-wallet`.
- Later tables still identify `atc-shivacore` as the Kernel / TCB authority.

These references must be reconciled to distinguish repository roles, canonical implementation paths, support/specification repositories, and historical migration sources. A repository name must not be used as a substitute for an implementation path.

## Required governance corrections

1. Continue the existing SCR-0131 owner review; do not open a duplicate SCR. Ratify the semantic meaning and authoritative owner of each capability.
2. If the owner approves a schema change, distinguish:
   - `implementation_repo` and `implementation_path`;
   - `support_specification_repo`;
   - `migration_state` and `legacy_repository_state`;
   - `owner` and `consumer_repositories`.
3. Ensure capability-level mappings and repository inventory records are generated from the same authoritative source or validated against each other.
4. Update `a-townchain-ecosystem/ARCHITECTURE.md` and legacy READMEs only after the standards owner ratifies the mappings.
5. Keep `atc-vm` and `atc-algorithm` frozen until source-history, CI, dependency and conformance evidence proves migration completeness; do not archive them solely on the basis of this audit.
6. Confirm the wallet successor's full source history, build/test ownership and key-custody boundary before considering the migration complete.
7. Update repository-integrity and CI workflow selectors to use the canonical repository/path mapping, not stale repository-name assumptions.

## Non-goals

- No changes to `atc-standards` or any implementation repository.
- No archive/unarchive action.
- No copying of legacy code into monorepo components.
- No promotion to IMPLEMENTED, CI_VERIFIED, E2E_VERIFIED or VERIFIED based on path existence alone.

## Status

**G1: BLOCKED_PENDING_SCR-0131_OWNER_DECISION_AND_MIGRATION_EVIDENCE.**

The VM runtime path and wallet successor path are explicitly recorded in the registry. The VM specification and consensus capability semantics require owner clarification under existing SCR-0131. Legacy README claims and architecture tables need role-aware reconciliation. Migration completeness remains unproven by path existence alone.

### Direct source-parity sample (2026-12-07)

Current default-branch file SHA comparison was performed for selected Rust source files in the frozen standalone repositories and the monorepo component paths. This is a sampled file-level comparison, not a complete tree/history parity proof:

| Component file | Standalone blob SHA | Monorepo blob SHA | Result |
|---|---|---|---|
| VM `src/vm.rs` | `57a919d911ae7900f740bab739bb20fabf0d4313` | `54904bfda28eb8d0b81910ef1f9de0c4cc306e84` | different |
| VM `src/ops.rs` | `f560bf61717a6a05963005c4a93bb0bc082fbd6c` | `43e1ab6869b083a23c130e927ee043b3f49170ba` | different |
| VM `src/context.rs` | `0a4f4eba1d61b29ad2fb4693cbfa13b293159fb3` | `ef0a0cee2ff6a73adc19870a75fc1ed5e00ac7bc` | different |
| Algorithm `src/economics.rs` | `f415428712ad99302ff54d6e090cb72e600570b6` | `f415428712ad99302ff54d6e090cb72e600570b6` | identical |
| Algorithm `src/hash.rs` | `97d3bee54f95caf2439765383041b0e120d1ab46` | `97d3bee54f95caf2439765383041b0e120d1ab46` | identical |
| Algorithm `src/poh.rs` | `a73c320cd2f6c2140f97928ebfa21d212f0fa550` | `75a62238e2a3e4083caa6e420c2de3f215e28450` | different |
| Algorithm `src/selection.rs` | `b04c29ac55b8953d0ebb3a83cc002a758d181da5` | `eab1723f3a3652df84a6c676bd252c9880469d9c` | different |

The VM `src/lib.rs` files also differ: the monorepo exports `artifact` and `envelope` modules in addition to `vm`, `ops`, and `context`. The standalone version does not expose those two modules. The algorithm `src/lib.rs` blob is identical in the two repositories.

**Interpretation:** this proves selected source divergence and selected exact parity. It does not by itself prove a defect, because the standalone repositories were frozen at different points and the monorepo has received follow-up changes. Each differing file requires a semantic diff against the migration/import baseline and relevant tests before deciding whether the delta is an approved fix, an intentional extension, or regression.

### Correction: PR #22 migration scope claim versus later evidence

PR #22's body claims that all 13 components, including contracts, were imported on 2026-09-17. However, the subsequent `a-townchain` Issue #64 records that `components/contracts` was absent after the migration and that the 13th subtree was actually added on 2026-10-07 from `atc-contracts` SHA `a7c8b417f482665ef30e94fcacae6469c28b1125`. The current `MIGRATION_MANIFEST.yaml` records this later import separately. Therefore PR #22's 13-component statement is contradicted by the later issue evidence and must not be used as proof that all 13 targets existed on 2026-09-17.

The current registry also distinguishes `vm_runtime` (monorepo path) from `vm_specification` (standalone repository), while `consensus` (monorepo path) and `consensus_algorithm` (standalone repository) remain separate capability keys. SCR-0131 correctly treats this as semantic ownership ambiguity and requires owner approval; the mere existence of frozen source repositories is not proof that they are normative specification authorities.

### Semantic classification of VM and consensus source deltas

Further source inspection confirms that the sampled deltas are behaviorally significant:

- `components/vm/src/vm.rs` adds ATCB-v2 candidate operations (`Assert`, `Revert`, `RevertIf`), generation-bearing VM construction from parsed artifacts, and an explicit 19-entry `GAS_TABLE_V1`. The monorepo interpreter's `run()` now routes through verification and transactional rollback; arithmetic overflow is rejected rather than using the standalone VM's wrapping arithmetic. This is a behavior change even for direct interpreter callers.
- The monorepo VM introduces `artifact.rs` (ATCB) and `envelope.rs` (ATCE/0x02). The envelope source explicitly says it is a separate outer container and reuses the ATCB decoder; it labels ATC-BC-002 as a candidate. SCR-0129 remains PENDING_OWNER_APPROVAL and states ATCB-v1 normative ownership at `atclang/specs/bytecode/SPEC.md`. No approval of ATCB-v2 is evidenced here.
- `components/algorithm/src/poh.rs` replaces FNV-1a sequencing with `crate::hash::atc_hash`, and changes verification to reject a terminal `u64::MAX` slot. The standalone version checks canonical genesis slot zero; the monorepo version as sampled does not retain that exact first-slot check. This is a semantic delta requiring explicit test reconciliation.
- `components/algorithm/src/selection.rs` changes stake from `u64` to `u128`, changes the ticket source from FNV-1a to the first 16 bytes of ATC-HASH-001, and uses checked accumulation. This changes proposer selection and its numeric domain.
- `components/vm/src/context.rs` removes the standalone `TX_DOMAIN` constant (`ATC-TX-DOMAIN`) while retaining the chain identity gate. This is a public API/source delta; consumer impact has not yet been assessed.

**Critical acceptance gap:** the monorepo's ATC-HASH-001 implementation itself labels the algorithm not cryptographically analyzed and Devnet-grade only (F-067 gate). Therefore the new PoH and proposer-selection paths must not be interpreted as mainnet security evidence. Hash correctness/determinism vectors are not cryptanalysis.

**Required follow-up before declaring parity or readiness:**
1. Establish exact migration baseline commits for each subtree and compare the current component histories against the imported subtree parent graph.
2. Run old and new implementations against shared differential vectors for PoH tick chains, proposer selection (including stake totals around `u64::MAX` and `u128::MAX`), VM arithmetic overflow, invalid jumps, gas exhaustion, rollback, and artifact generation gates.
3. Verify that ATCB-v2 opcodes are rejected in generation 1 by the artifact decoder and by every public execution path; separately verify that ATCE/0x02 is treated only as an outer container and cannot bypass ATCB validation.
4. Confirm the normative gas table and opcode set against approved standards, not candidate documentation. SCR-0129 approval and ATC-BC-002/ATCE governance status remain explicit gates.
5. Trace removal of `TX_DOMAIN` through all consumers and confirm no protocol-domain constant was duplicated or silently lost.

Classification: sampled VM/algorithm divergence is CONFIRMED; protocol compatibility is NOT ESTABLISHED; defect status remains OPEN pending differential tests and owner/standards decisions. Do not synchronize repositories by copying files or reactivating frozen sources.

### Additional verifier findings and corrected scope

- **Generation-1 opcode rejection is implemented in the inspected paths:** `Artifact::new` rejects v2 opcodes when generation is 1, and the shared stream decoder carries generation into opcode decoding. `Vm::verify` also rejects `Assert`/`Revert`/`RevertIf` when `generation < 2`. This specific gate is present in the inspected source; it should be retained and covered by differential tests, not reported as a confirmed bypass.
- **VM arithmetic is a consensus-visible semantic change:** the monorepo interpreter uses checked addition/subtraction/multiplication and returns `ArithmeticOverflow`; the standalone interpreter uses wrapping arithmetic. This affects the result/error of identical v1 programs at integer boundaries. It needs an explicit compatibility decision and vectors before any v1 compatibility claim.
- **PoH genesis invariant regression candidate:** the standalone `PohChain::verify` explicitly rejects a non-empty chain whose first tick is not slot 0. The monorepo sampled `verify` implementation omits that first-tick check and only validates links from index 1 plus the terminal overflow condition. A one-element chain with a non-zero first slot therefore appears to verify. Add a regression test and restore the genesis-slot invariant unless a ratified spec explicitly changes it.
- **Context API drift:** standalone `src/context.rs` exports `TX_DOMAIN = "ATC-TX-DOMAIN"`; monorepo `components/vm/src/context.rs` does not. Consumer search and ownership decision are still pending.
- **ATCB/ATCE governance:** `components/vm/src/artifact.rs` blob `122bf399f3c36db4a668d8f19187e6291bb11ac3` labels ATCB-BC-002 as candidate; `components/vm/src/envelope.rs` blob `b253ffc3ad2b3b2e8bcc15bd2810119304d52f5d` labels ATCE/0x02 as candidate. SCR-0129 blob `7248d6ddc0c119c4258dccb4e47afa74ed84b69e` remains PENDING_OWNER_APPROVAL. The shared decoder's generation check is present, but candidate status is not normative approval.

Revised classification: generation gating is PRESENT in inspected artifact/VM paths; PoH genesis-slot validation is a CONFIRMED source-level omission relative to the standalone behavior and a regression candidate; VM arithmetic, PoH hash, proposer selection and context API are confirmed behavior/API deltas. Whether each delta is defect or approved protocol evolution requires the applicable normative decision and tests.
