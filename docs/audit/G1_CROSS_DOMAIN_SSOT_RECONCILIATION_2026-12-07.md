# G1 Cross-Domain SSOT Reconciliation — VM, Consensus Algorithm and Wallet — 2026-12-07

**Audit:** KAI-WEAKNESS-2026-12-07  
**Normative repository:** `atc-standards`  
**Evidence branch:** `audit/kai-weakness-2026-12-07`  
**Scope:** Repository ownership, migration state and architecture references for ATC-VM, ATC-Algorithm and Wallet. Evidence-only; no implementation or normative standards files changed.

## Executive finding

**G1 remains BLOCKED.** The current repository registry contains internal contradictions between capability-level canonical-owner mappings and the repository inventory records. The ecosystem architecture and legacy standalone repository READMEs also retain ownership statements that conflict with the migration records and the live monorepo component paths.

The evidence supports the following *candidate* implementation locations, but this audit does not ratify them or alter normative standards:

- ATC-VM: `a-townchain/components/vm/`
- Consensus algorithm: `a-townchain/components/algorithm/`
- Wallet: `a-townchain/components/wallet/`

## Exact evidence

### Normative registry internal contradictions

Source: `atc-standards/registry/repositories.yaml`, blob `81cb6898001804d9a1c774e302cf39248d7860fc`.

The same registry contains both:
- capability-level mappings `vm_runtime.canonical_repo: atc-vm` and `consensus_algorithm.canonical_repo: atc-algorithm` (top-level capability declarations);
- repository inventory entries declaring `atc-vm` and `atc-algorithm` `canonical: false`, `status: frozen`, and `migrated_to: a-townchain/components/vm` / `a-townchain/components/algorithm`.

This is an internal SSOT contradiction, independent of the ecosystem architecture document. The registry also records `wallet.canonical_repo: a-townchain` and `atc-wallet` as `canonical: false`, `status: archived`, migrated to `a-townchain/components/wallet`.

### ATC-VM

- `a-townchain` main: `bd79758a6045bef09472e2dc1fce98551f15fb04`.
- `a-townchain/components/vm/Cargo.toml`, blob `3bc54580a25d6295922d453d6426cdace0742fe8`: package `atc-vm` exists at the migrated monorepo path.
- `atc-vm` main: `21132a49355eb5fd6ea4b8a7b4e4deb5d9be60f0`; GitHub repository metadata reports `archived=false`.
- `atc-vm/README.md`, blob `2c2994b8a1ee71f766cd54af320c83023c738b73`: still describes the standalone repository as the canonical VM implementation.

Finding: the standards inventory says frozen/migrated, but the standalone repository remains unarchived and its README still claims canonical ownership. The monorepo component path exists. This creates a governance and automation hazard: unqualified references to `atc-vm` can route work to the legacy repository.

### Consensus algorithm

- `a-townchain` main: `bd79758a6045bef09472e2dc1fce98551f15fb04`.
- `a-townchain/components/algorithm/Cargo.toml`, blob `d5c4a423a461a86bf01026621bb8a462eefc18e2`: package `atc-algorithm` exists at the migrated monorepo path and describes itself as the canonical consensus implementation MVP.
- `atc-algorithm` main: `f25b43383433766c43df6c5c494ecb70cdb4a4b7`; GitHub repository metadata reports `archived=false`.
- `atc-algorithm/README.md`, blob `ba10d755a88c4492336dae08c5adaf479d45f5a8`: still calls the standalone repository the canonical consensus repository.

Finding: the same registry internal contradiction exists as for ATC-VM. The standalone repo is not archived, while the registry says frozen/migrated and the monorepo component exists. No conclusion is made here about behavioral equivalence or migration completeness; that requires source-history and test/conformance comparison.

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

1. Ratify the canonical implementation repository *and path* for each capability in `atc-standards`.
2. Replace the ambiguous capability `canonical_repo` values and repository-level booleans with one schema that distinguishes:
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

**G1: BLOCKED_PENDING_STANDARDS_RATIFICATION_AND_MIGRATION_EVIDENCE.**

The registry's internal contradictions and stale architecture/README ownership statements are proven from current source files. Candidate implementation paths are evidence-supported, but formal ownership ratification and migration-completeness evidence remain outstanding.
