---
document:
  id: KAI-CODE-DEPENDENCY-AUDIT-001
  title: "KAI Ecosystem — Manifest, Workspace and Code Dependency Audit"
  version: "0.1.0"
  status: "DRAFT"
  normative: false
  authority: "Architecture transformation evidence; implementation SSOTs remain in owning repositories"
  date: "2026-11-30"
  sources:
    a-townchain: "bd79758a6045bef09472e2dc1fce98551f15fb04"
    globus-os: "9ef59263216dc0fc54f0383fb6cc09b719e0e57c"
    atclang: "516482abbfa93196ed44ed4c718d63ca43654d5f"
    aurora-ai: "e05b172b9fe65a5fd7b5e27f8c77558422e67cf6"
    genesis-engine: "3c2be8c11c00bf5b6a1a4de87760004e9c5d35ef"
    genesis-chronicles: "361dbc0a9e4340713c63894d5f4fb8e5bf031fb9"
    a-townchain-os: "8dbbb5ddfad1c170b30f3307fd9a646426d05b97"
    atc-shivacore: "d817de2deccb348f7f3bc82eb13ec015992aa7b8"
---

# KAI Ecosystem — Manifest, Workspace and Code Dependency Audit

> **DRAFT / EVIDENCE SNAPSHOT / NOT VERIFIED.** This is a read-only audit of current default-branch manifests, source files and repository subtree overlap. It does not change code, manifests, workspaces, registries or normative ownership. A manifest edge is evidence of declared dependency; absence of an edge is evidence only for the inspected manifest, not proof that no dynamic or protocol relationship exists.

## 1. Audited repository HEADs

| Repository | Main commit SHA | Recursive manifest-like files | Cargo workspace membership |
|---|---|---:|---|
| a-townchain | `bd79758a6045bef09472e2dc1fce98551f15fb04` | 161 | Root workspace: 24 members, 12 excluded paths |
| globus-os | `9ef59263216dc0fc54f0383fb6cc09b719e0e57c` | 38 | Root workspace: 32 members, 1 excluded path |
| atclang | `516482abbfa93196ed44ed4c718d63ca43654d5f` | 1 | One Rust package |
| aurora-ai | `e05b172b9fe65a5fd7b5e27f8c77558422e67cf6` | 12 | Mixed Rust/Python/TypeScript manifests |
| genesis-engine | `3c2be8c11c00bf5b6a1a4de87760004e9c5d35ef` | 23 | Root workspace: 19 members |
| genesis-chronicles | `361dbc0a9e4340713c63894d5f4fb8e5bf031fb9` |  — | Separate game repository; subtree compared below |
| a-townchain-os | `8dbbb5ddfad1c170b30f3307fd9a646426d05b97` | 12 | `kai-os` workspace: 11 members |
| atc-shivacore | `d817de2deccb348f7f3bc82eb13ec015992aa7b8` | 2 | Supporting material; no canonical kernel workspace |

Manifest-like counts include Cargo.toml, package.json, pyproject.toml and requirements files. They are inventory counts, not active package counts. In particular, a-townchain's 161 paths include archives, excluded packages and independent sub-workspaces; the canonical root Cargo workspace contains only 24 members.

## 2. P0 — Node runtime does not declare ATC-VM

Evidence:
- `a-townchain/Cargo.toml`, blob `9ed874093c2f661a514a883ba469049d7cabab9e`: root workspace includes `components/node` and `components/vm`.
- `components/node/Cargo.toml`, blob `15d61e44dd5e2bea4d9a94aea16252b0616e6336`: dependencies include `atc-algorithm` via `../algorithm`, `atc_wallet` via `../wallet`, secp256k1, serde, serde_json and sha2. No `atc-vm` dependency is declared.
- `components/vm/Cargo.toml`, blob `3bc54580a25d6295922d453d6426cdace0742fe8`: package `atc-vm` and `atc-vm-runner` are defined.
- `components/node/src/main.rs`, blob `089583ab416bbb62d5827fc87dd793d70f0ce154`: starts a local `ConsensusEngine::devnet(3)`, a `TxLedger::new()`, then runs a two-second round loop.
- `components/node/src/consensus.rs`, blob `3d426e76e0faab791e7b7099d4ea789ef2c186cb`: round execution computes and commits chain payloads without importing the ATC-VM crate.

**Finding:** the audited Node package has no manifest-level dependency on the canonical ATC-VM runtime. The current node round path does not show ATC-VM execution as a required stage. This is a P0 architecture/runtime integration gap, not a reason to create a second VM inside Node.

**Required action:** define the canonical Node→VM contract, declare the actual dependency only after the interface and execution semantics are approved, then add deterministic execution and state-transition tests. Preserve ATC-VM implementation SSOT at `a-townchain/components/vm`.

## 3. P0 — Proposer and consensus logic are duplicated/divergent

Evidence:
- `components/node/src/validator.rs`, blob `72c4b30300ef9f469d354cb49539b24b300d5a49`: defines a local `Validator`, `ValidatorSet` and `select_proposer(height)`; comments/tests describe weighted round-robin selection.
- `components/node/src/consensus.rs`, blob `3d426e76e0faab791e7b7099d4ea789ef2c186cb`: defines local `Vote`, `QuorumCertificate`, `ConsensusEngine`, signature verification, vote aggregation, proposer checks and finalization.
- `components/algorithm/src/selection.rs`, blob `eab1723f3a3652df84a6c676bd252c9880469d9c`: separately defines `Validator` and `select_proposer` using stake-weighted selection and `atc_hash`.
- `components/algorithm/Cargo.toml`, blob `d5c4a423a461a86bf01026621bb8a462eefc18e2`: package identity is `atc-algorithm`.
- `components/node/src/chain.rs`, blob `e5bc956ac0a7f45dacc20af65e496b7546b67782`: imports `atc_algorithm::hash::atc_hash`; this does not establish that the node delegates proposer selection or consensus policy to the canonical algorithm crate.

**Finding:** the node contains its own proposer-selection and consensus/finality engine while the designated algorithm component contains a separate proposer-selection function. The two selection models are not textually or semantically identical: the Node implementation documents weighted round-robin over validator voting power; the algorithm crate uses stake-weighted selection over an `atc_hash`-derived slot value.

This is a demonstrated overlap in proposer-selection responsibility and consensus policy, but this audit does not yet decide which implementation is normative or whether any difference is intentionally scoped. Do not silently select one by path preference.

**Required action:** perform a normative function-by-function crosswalk for proposer selection, validator set, vote encoding, signature domain, quorum, finality and state commit. Establish one canonical algorithm contract, migrate consumers and tests, then remove or demote duplicate code through a governed change. No second consensus implementation is authorized.

## 4. P0 — Integration package is excluded from the workspace it is tested through

Evidence:
- Root `a-townchain/Cargo.toml`, blob `9ed874093c2f661a514a883ba469049d7cabab9e`, explicitly excludes `ecosystem/integration` and `modules/atc-blockchain/kernel`; the comments attribute both exclusions to FV-002 and identify the blockchain kernel crate as incomplete.
- `ecosystem/integration/Cargo.toml`, blob `84253bee7a8daaa46bd8ff48505d935c51bb2b8f`, defines package `atc-ecosystem-integration` and path dependencies on `components/node`, SDK and `modules/atc-blockchain/kernel`.
- `ecosystem/integration/src/lib.rs`, blob `5b6446273e4b3ef7c98c7ac35a53a600b7c4e648`, exercises state, consensus/finality and integration code.
- Current failing CI job 141964597993 reports: `package ID specification atc-ecosystem-integration did not match any packages`.

**Finding:** the CI command is invoking a package by workspace package ID although the root workspace explicitly excludes that package. This explains the package-resolution failure. Simply adding it to the workspace would bypass the documented FV-002 exclusion and may expose the incomplete `atc-blockchain` package dependency.

**Required action:** resolve FV-002 first. Decide whether the integration crate becomes an independent workspace tested with `--manifest-path`, a root workspace member after its dependencies are complete, or a separately gated conformance project. Do not remove the exclusion or weaken the test gate without proving the dependency package compiles and its tests are meaningful.

## 5. P1 — Excluded legacy blockchain crate contains another proposal pipeline

Evidence:
- `modules/atc-blockchain/kernel/Cargo.toml`, blob `d18b8ae9918bda4a29c8fb9adee017b7e5b86409`, defines package `atc-blockchain` with `src/blockchain.rs` as its library path.
- `modules/atc-blockchain/kernel/src/blockchain.rs`, blob `5747452b10c46a862c251b4a0e68dc19757a0fbb`, defines a `ProposalPipeline` using a local `ConsensusEngine`, `MemoryPool`, `TxValidator`, `BlockChain` and `StateDb`.
- The root workspace excludes this package and its own comment says the crate is incomplete.

**Finding:** an excluded, incomplete package still contains a separate blockchain proposal pipeline and consensus references. It is not proven to build or be active. It must be treated as a blocked/legacy candidate, not as the active L1 implementation and not as a valid integration dependency.

**Required action:** identify its historical authority and intended disposition. Either migrate unique required behavior into the canonical L1 components through a reviewed change, or formally deprecate/archive it. Do not activate it in CI or runtime until code completeness, ownership and protocol conformance are established.

## 6. P0 — ATCLang subtree mirror has drifted from its canonical repository

Tree comparison at the recorded HEADs:
- `a-townchain/ai/atclang`: 151 files.
- `atclang`: 141 files.
- Shared paths: 141.
- Identical blob SHAs: 127.
- Shared paths with different blob SHAs: 14.
- Additional files only in the monorepo subtree: 10.

Examples of diverged files include:
- `crates/atc-core/src/ast.rs`
- `crates/atc-core/src/lexer.rs`
- `crates/atc-core/src/lib.rs`
- `crates/atc-core/src/lower.rs`
- `crates/atc-core/src/parser.rs`
- `crates/atc-core/tests/cli.rs`
- `crates/atc-core/tests/contract_e1_failclosed.rs`

Both copies have the same README blob `4b9aeb777494c807498c4420b930166976d7df32` and same Cargo manifest blob `d3a0af6c464f82b1a64d0c320d1651d7ffaae6b9`, but implementation files have diverged.

**Finding:** the monorepo subtree is not an exact read-only mirror of the canonical `atclang` repository at the audited commits. Because `ai/atclang/crates/atc-core` is a root workspace member, it is included in the a-townchain build graph. This creates a dual-source drift risk for the language/compiler core.

**Required action:** establish whether `atclang` or the monorepo subtree is the implementation SSOT. The registry currently names `atclang` as the canonical product repository. If that remains binding, make the subtree a generated/read-only mirror or remove it from active workspace membership after migration; never independently patch both copies. Preserve the 10 monorepo-only files only after classifying whether they are integration tooling or product code.

## 7. P0 — Genesis Chronicles subtree has drifted from its canonical repository

Tree comparison:
- `a-townchain/ai/genesis-chronicles`: 92 files.
- `genesis-chronicles`: 92 files.
- Shared paths: 92.
- Identical blob SHAs: 86.
- Shared paths with different blob SHAs: 6.

Diverged paths include README, marketplace routes and ATC contract files. The `atc-game` Cargo manifest is identical in both repositories (blob `46cac45bfab60c323ebb931493958efb85531c55`).

**Finding:** the monorepo and the separately registered Genesis Chronicles repository are two content copies with six diverged paths. The monorepo workspace builds `ai/genesis-chronicles/modules/atc-game`; the separate repository is listed as the canonical game repository. The intended source-of-truth and synchronization policy are not explicit enough to prevent independent changes.

**Required action:** choose one writable SSOT and declare the other as read-only subtree/mirror or remove it from the workspace. Do not merge divergent game contracts or routes without a file-level provenance and compatibility review.

## 8. P1 — apps/atc-node is a diverged, excluded copy of components/node

Tree comparison:
- `a-townchain/apps/atc-node`: 45 files.
- `a-townchain/components/node`: 55 files.
- Shared paths: 44.
- Identical blob SHAs: 32.
- Shared paths with different blob SHAs: 12.
- Components-only files: 11; apps-only files: 1.

The two manifests both define package name `atc-node`, but the apps copy depends on the external `atc-algorithm` Git repository at a pinned revision, while the components copy depends on the local canonical `../algorithm` path. The root workspace excludes `apps/atc-node`.

**Finding:** an excluded, diverged duplicate package identity remains in the repository. It is not an active root-workspace member, but manifest scanners and CI jobs can still discover it. The two copies have distinct dependency contracts.

**Required action:** confirm the apps copy's historical role and remove/relocate/deprecate it under the migration policy after exact provenance and consumer checks. CI must distinguish active manifests from archived, excluded and historical mirrors rather than scanning all manifests as equivalent packages.

## 9. ShivaCore and GlobusOS ownership evidence

- `globus-os/Cargo.toml`, blob `216c99800953b9620ad38646ec143010296f0c4e`, contains 32 workspace members including `modules/atc-shivacore/kernel`.
- `globus-os/modules/atc-shivacore/kernel/Cargo.toml`, blob `9043f13a948d55e9e039524b6cdb97b7801d69c7`, defines crate `shivacore` and uses GlobusOS system libraries.
- `atc-shivacore/README.md`, blob `61bef10493254d9c851f6d2afee33ab701b217fa`, explicitly states that the active canonical kernel source is `globus-os/modules/atc-shivacore/kernel/` and that the atc-shivacore repository is supporting specification/tooling material, not a second kernel SSOT.
- The identical `atc-security` manifest blob `9119a36969cbd22ecdc3adcb3154e49b2d5e06cc` appears in the support repository and under the a-townchain kernel support path; this is a supporting module manifest, not evidence of a second full kernel.

**Finding:** the active physical ShivaCore kernel ownership is consistent with the documented GlobusOS path. The registry should represent logical component/specification identity separately from physical runtime source location.

## 10. a-townchain-os boundary and state authority

The `a-townchain-os/kai-os` workspace contains 11 packages. The inspected `kai-os/node`, `runtime`, `state` and `integration` manifests do not declare direct Cargo dependencies on the canonical a-townchain Node/VM, the GlobusOS kernel or Aurora AI crates.

The `kai-os/state` crate documentation states that state semantics remain with ATCLang/ATC-VM. The integration implementation composes KAI-OS lifecycle, keyring, resource manager, sandbox, state store, snapshots, proposal registry and health services. Its proposal handoff is not evidence that the actual ATC-VM runtime is invoked.

**Finding:** KAI-OS Sync/DR and integration state must not be treated as the canonical L1 chain-state SSOT without a separate approved protocol contract. The a-townchain-os repository remains the integration/build/deployment domain, but its local orchestration packages require explicit interfaces to canonical runtime systems where applicable.

## 11. Manifest and CI interpretation

The current "validate every manifest" approach must distinguish:
- active root workspace members;
- independent nested workspaces;
- intentionally excluded packages;
- archived documentation and examples;
- subtree mirrors;
- historical/legacy source copies;
- blocked packages awaiting FV closure.

A manifest file's existence does not make it an active package. A package excluded from a workspace must not be invoked through that workspace's package selector. A mirror must not become an independently writable SSOT.

## 12. Required remediation order

1. **R0 — Ownership declaration:** select writable SSOT and mirror policy for ATCLang, Genesis Chronicles and Node copies.
2. **R1 — L1 execution path:** define and implement the canonical Node→ATC-VM interface; do not activate any duplicate VM.
3. **R2 — Consensus boundary:** reconcile Node-local proposer/validator/quorum logic with `atc-algorithm`; decide the canonical function set and migrate callers.
4. **R3 — FV-002 closure:** decide the status of `ecosystem/integration` and `modules/atc-blockchain/kernel`; make CI match the actual supported workspace model.
5. **R4 — Manifest inventory:** classify every manifest path and update validators to test active package sets while retaining negative checks for stale copies.
6. **R5 — a-townchain-os contracts:** verify that orchestration state remains distinct from L1 canonical state and establish explicit runtime interfaces.
7. **R6 — Exact-SHA conformance:** run owning-repository tests, integration tests and cross-repository conformance on the final commits.

## 13. Findings and statuses

| ID | Severity | Finding | Status |
|---|---|---|---|
| CODE-001 | P0 | Node manifest has no ATC-VM dependency; current round loop does not show VM execution | BLOCKED |
| CODE-002 | P0 | Node-local proposer/consensus logic overlaps and diverges from atc-algorithm selection | RESIDUAL / OWNER DECISION REQUIRED |
| CODE-003 | P0 | CI invokes excluded integration package through root workspace selector | BLOCKED |
| CODE-004 | P1 | Excluded atc-blockchain kernel package contains separate incomplete proposal pipeline | BLOCKED / LEGACY CANDIDATE |
| CODE-005 | P0 | ATCLang subtree mirror has 14 changed shared files and 10 monorepo-only files | RESIDUAL |
| CODE-006 | P0 | Genesis Chronicles subtree has six changed shared files | RESIDUAL |
| CODE-007 | P1 | apps/atc-node diverges from components/node and shares package identity | RESIDUAL / EXCLUDED |
| CODE-008 | P1 | KAI-OS state/snapshot is not evidence of canonical L1 state authority | MAPPED / CONTRACT EVIDENCE REQUIRED |
| CODE-009 | P1 | Manifest scanning conflates active, excluded, nested and archived manifests | RESIDUAL |

## 14. Limitations

This pass inspected manifest declarations, selected source files and tree/blob overlap. It did not:
- run local Cargo builds or test suites;
- resolve every transitive dependency edge;
- inspect every Rust/Python/TypeScript import;
- validate every runtime call or wire protocol;
- prove all duplicated files are executable or active;
- calculate source-file SHA-256 artifacts;
- establish approval or ownership changes.

All findings remain subject to source-owner review and exact-head verification. The evidence supports architecture and CI remediation planning; it does not promote implementation maturity.

## 15. Current disposition

**WP-02 PARTIALLY COMPLETE.** The highest-risk manifest and code-level gaps are identified with exact repository commits and file blob SHAs. Full dependency closure and remediation remain open. No code, workspace, registry or standard was changed by this audit.


## 16. Umbrella control-plane snapshot and CI-source audit

The `a-townchain-ecosystem` repository explicitly describes its `components/` trees as imported Git subtree snapshots and states that canonical source repositories remain SSOT. This distinction is correct in principle, but the live workspace and CI matrix do not consistently enforce it.

### 16.1 Umbrella import manifest and sync workflow

Evidence:
- Root `MIGRATION_MANIFEST.yaml`, blob `2f10a3b6db9acf2d1587e35b12d1dc7a9356a980`, lists five imported sources: atclang, a-townchain, atc-shivacore, aurora-ai and genesis-engine, with initial source commits from 2026-09-17.
- Root `Cargo.toml`, blob `a88c7c9c0bf7a5697c155b609d8f52fa9b2aa474`, has only three root workspace members: `components/atc-mining`, `components/atc-node`, `components/atc-wallet`. It excludes the nested algorithm/VM workspaces and several other component paths.
- `.github/workflows/ecosystem-subtree-sync.yml`, blob `051dc8c395231fa4b395d76fff85722c197066a8`, is `workflow_dispatch` only. It synchronizes exactly the five listed subtree prefixes and pushes the resulting state directly to `main`.
- Root `README.md`, blob `85eff5532d5baec29b0b08c24eab24045fc21636`, explicitly says imported component trees are integration snapshots and do not transfer SSOT ownership.

The migration manifest records the initial import source commits but no current last-synced commit per component. A manual-only workflow does not guarantee that CI snapshots match canonical source HEADs.

### 16.2 Exact snapshot drift against current canonical source

All comparisons below are path/blob SHA comparisons between the current umbrella `main` subtree and the current source repository `main`. "Changed" means same relative path but different blob SHA; it does not by itself establish which version is correct.

| Umbrella subtree | Canonical source repo | Snapshot files | Source files | Shared identical | Shared changed | Source-only |
|---|---|---:|---:|---:|---:|---:|
| components/a-townchain | a-townchain | 4,101 | 11,444 | 4,034 | 67 | 7,343 |
| components/atclang | atclang | 139 | 141 | 133 | 6 | 2 |
| components/atc-shivacore | atc-shivacore | 106 | 106 | 106 | 0 | 0 |
| components/aurora-ai | aurora-ai | 535 | 556 | 529 | 6 | 21 |
| components/genesis-engine | genesis-engine | 210 | 210 | 202 | 8 | 0 |

Additional nested copies:
- `components/a-townchain/ai/atclang` versus `atclang`: 141 shared paths, 127 identical blobs, 14 changed shared blobs, 10 additional monorepo paths.
- `components/a-townchain/ai/genesis-chronicles` versus `genesis-chronicles`: 92 shared paths, 86 identical blobs, six changed blobs.
- `components/a-townchain/components/node` versus current `a-townchain/components/node`: 53 snapshot files, 55 source files, 48 identical shared blobs, five changed shared blobs and two source-only files.

**Finding:** CI in the umbrella can test a stale or divergent snapshot rather than the current canonical implementation. A passing umbrella CI run is not proof of the current canonical source unless the snapshot/source commit relationship is explicitly verified.

### 16.3 Legacy root workspace members conflict with monorepo migration

The root umbrella workspace still includes `components/atc-node`, `components/atc-mining` and `components/atc-wallet` as members. The a-townchain migration manifest, blob `d11f1fe23c8182726392669cc8909c4a7b69e4e6`, records:
- atc-node as FROZEN;
- atc-mining and atc-wallet as ARCHIVED;
- canonical migrated components under `a-townchain/components/node`, `components/mining` and `components/wallet`.

The root umbrella migration manifest lists only five subtree imports and does not declare these three root Cargo workspace members as current canonical imports.

Comparison against their separate source repositories:
- umbrella `components/atc-node` versus `atc-node`: 45/45 paths shared, 44 identical blobs, Cargo.toml differs;
- umbrella `components/atc-mining` versus `atc-mining`: 48/48 paths shared, 47 identical blobs, Cargo.toml differs;
- umbrella `components/atc-wallet` versus `atc-wallet`: 99/99 paths shared, 96 identical blobs, Cargo.toml and two source files differ.

The current separate source main SHAs at audit time are:
- atc-node: `821d049efc5b592e4728b36b64038d4ce5e7d2c6`;
- atc-mining: `227f2d700307191f59596c5a78ccfd3a4b657aa9`;
- atc-wallet: `812a31d292364304c72cae8be6f448c130d7428e`.

**Finding:** archived/frozen component snapshots remain active members of the umbrella Cargo workspace while the monorepo is designated as the migrated L1 component home. The umbrella build may therefore validate historical standalone copies instead of canonical migrated components.

**Required action:** remove archived/frozen snapshots from active workspace membership after their integration/evidence role is separately represented, or explicitly declare them as compatibility fixtures with a limited non-production test scope. Do not retain them as competing runtime SSOTs.

### 16.4 Current CI jobs execute umbrella snapshot paths

The failing Blockchain Core Integration matrix names `components/atc-node`, `components/atc-mining`, `components/atc-indexer`, `components/a-townchain/components/vm`, `components/atc-sdk` and `components/a-townchain/modules/atc-governance`. These paths are within the umbrella snapshot, not direct checkouts of the owning source repositories.

The current PR #261 run (commit `540c11bf90ff69e74fcda7d5e743fdef9152e962`) records:
- Blockchain Core Integration: six Rust format jobs failed; SDK E2E skipped.
- Determinism Gate: 43 Python and five Rust static non-determinism findings; ATCLang, ShivaCore and Genesis Engine sub-jobs succeeded.
- ATC Test Suite: Ruff F401 unused `pytest` import; Aurora Vitest had seven unhandled worker-start errors, with `undici/lib/interceptor/decompress.js` throwing `TypeError: Cannot read properties of undefined (reading 'bind')`.
- Repository Governance and Security Assurance: success at the time of this audit.
- Other jobs were still in progress or queued; no complete PR CI conclusion is claimed.

**Required CI contract:** every component job must report (a) the snapshot commit/blob it tested, (b) canonical source HEAD, (c) snapshot lag/drift result, and (d) whether the tested code is an active runtime SSOT, a mirror or a compatibility fixture. Snapshot tests and canonical-source tests must be reported separately.

### 16.5 Sync workflow governance risk

The sync workflow is manually dispatched, has write permission to contents and pushes `HEAD:main` directly. This is inconsistent with a strict PR-first protected-main process unless a separately approved automation exception exists. It also has no declared last-successful-sync evidence in the migration manifest.

**Required action:** use a dedicated sync branch and PR, attach per-subtree source commit SHAs and diff summaries, validate no unintended SSOT transfer, and merge through the normal protected-branch gate. Do not sync stale component trees blindly.

## 17. Additional findings and statuses

| ID | Severity | Finding | Status |
|---|---|---|---|
| CODE-010 | P0 | Umbrella subtree snapshots differ from current canonical source HEADs; e.g. a-townchain 67 changed shared blobs and 7,343 source-only files | RESIDUAL |
| CODE-011 | P0 | Umbrella root Cargo workspace builds atc-node/atc-mining/atc-wallet snapshots marked frozen/archived by the monorepo migration record | BLOCKED / OWNER DECISION REQUIRED |
| CODE-012 | P1 | Root migration manifest declares five imported subtrees but root workspace members include three legacy component snapshots not declared as imports | RESIDUAL |
| CODE-013 | P0 | Umbrella CI tests snapshot paths without a mandatory canonical source SHA freshness assertion | BLOCKED |
| CODE-014 | P1 | Subtree sync is manual-dispatch and pushes directly to main; no current last-sync evidence is declared | RESIDUAL / GOVERNANCE REVIEW REQUIRED |


## 18. Node ownership and CI coverage conflict

Additional exact source evidence:
- Umbrella `components/atc-node/README.md`, blob `2aaeb356fbae4493c3a005e03990acdd3763ea6d`, states that `atc-node` is the canonical source for Node runtime code and that a monorepo may only integrate it in a controlled way.
- Current standalone `atc-node/main` is `821d049efc5b592e4728b36b64038d4ce5e7d2c6`; its README blob is identical to the umbrella snapshot.
- Current `a-townchain/components/node/README.md`, blob `57edfee2c730e6b156911eb3467d88b9e7800499`, describes the Node package as a component inside the monorepo and points to `a-townchain/components/algorithm` and `a-townchain/components/vm` as canonical upstreams.
- Current `a-townchain/README.md`, blob `de9b1a4dbc12105469134c973345b838c9165e2a`, describes a-townchain as canonical chain/orchestration integration while saying imported component implementations retain standalone repositories as SSOT.
- `a-townchain/MIGRATION_MANIFEST.yaml`, imported into the umbrella as blob `d11f1fe23c8182726392669cc8909c4a7b69e4e6`, marks standalone atc-node FROZEN and records its migrated target at `components/node`.
- The standalone atc-node Cargo manifest blob `62e98bf724a4cec62ad7f3effef5a9e6a0a5fd66` depends on the external Git repository `atc-algorithm` pinned at `a9f818872a8c2ddfa4a00638e1ab7d7f42919106`. The monorepo node manifest blob `15d61e44dd5e2bea4d9a94aea16252b0616e6336` depends on local `../algorithm` and wallet. Neither manifest declares ATC-VM, although both Node READMEs describe a Node→VM relationship.

**Finding:** four distinct statements conflict: standalone atc-node README says standalone repository is the canonical Node source; the monorepo migration manifest marks it frozen and migrated; the monorepo README says imported components remain standalone SSOTs; the monorepo component README describes Node as a monorepo component. The two Cargo manifests also use different algorithm dependency authorities. No unambiguous single Node runtime SSOT can be inferred without an Owner decision and migration evidence.

**CI consequence:** the current umbrella Blockchain Core Integration workflow formats `components/atc-node` (the frozen standalone snapshot), not `components/a-townchain/components/node` (the migrated monorepo Node path). The canonical migrated Node package is therefore not demonstrated as covered by this particular CI matrix. The same job tests the VM subtree, whose snapshot has 49/52 identical files, three changed files and three source-only files; it does not list the canonical algorithm package.

**Required action:** resolve Node ownership explicitly (standalone repository vs a-townchain/components/node), align the repository registry, migration manifest, both READMEs and Cargo dependency graph, then make CI run against the chosen canonical Node source and report snapshot tests separately. The ATC-VM dependency must be declared and exercised only after its contract is specified.



## 19. Live GitHub repository census

The `atc-standards/registry/repositories.yaml` snapshot at main `5ef28537b8d076dd9548b86ca53819d869a34d1a` (blob `81cb6898001804d9a1c774e302cf39248d7860fc`) contains 33 repository records. Every listed repository was checked through GitHub repository metadata and exists with default branch `main`.

GitHub's archived flag at audit time:

**26 repositories not archived** (this is a hosting flag, not proof of implementation maturity):
`atc-engineering`, `atc-standards`, `a-townchain-os-docs`, `atc-shivacore`, `atclang`, `aurora-ai`, `a-townchain`, `a-townchain-os`, `atc-vm`, `atc-node`, `atc-contracts`, `atc-algorithm`, `atc-zkp`, `atc-sdk`, `atc-compute`, `atc-marketplace`, `atc-launchpad`, `globus-os`, `genesis-engine`, `genesis-chronicles`, `.github`, `atc-ide`, `atc-toolchain`, `genesis-franchise-factory`, `a-townchain-ecosystem`, `demo-repository`.

**7 repositories archived on GitHub**:
`atc-wallet`, `atc-indexer`, `atc-explorer`, `atc-interop`, `atc-oracle`, `atc-mining`, `atc-storage`.

**Reconciliation:** the registry's `count: 33` matches the 33 listed/verified repositories. The header comment claiming "31 repositories" is stale and must be corrected. The seven GitHub-archived repositories match the seven ARCHIVE entries in the a-townchain migration manifest. The six frozen repositories (atc-node, atc-algorithm, atc-vm, atc-contracts, atc-sdk, atc-zkp) are not GitHub-archived; do not conflate `frozen` lifecycle status with GitHub's `archived=true` flag.

The .github meta repository and demo-repository are registry-exempt entries; they must remain in the inventory count but must not be counted as product runtime components.

**Disposition:** repository count reconciliation is MAPPED and source-checked; updating the stale header and verifying the typed lifecycle/ownership schema remain open. No repository status was changed.


## 20. Latest PR #261 validation evidence

At transformation PR head `02272f40b37c91fa34d69dc8752c2224daf38176`, the latest observed workflow runs are:

| Workflow | Run ID | Result at observation | Job-level evidence |
|---|---:|---|---|
| Repository Governance (ATC-STD-201/202/203) | 46467399877 | SUCCESS | Governance checks completed |
| Security Assurance Pipeline | 46467399920 | SUCCESS | Security checks completed |
| Determinism Gate | 46467399717 | FAIL | 5 Rust and 43 Python non-allowlisted findings (REQ-ENG-002) |
| Blockchain Core Integration | 46467399938 | FAIL | Six Rust format jobs fail; SDK E2E skipped |
| ATC Test Suite | 46467399873 | FAIL | Ruff F401 unused pytest import; Aurora Vitest reports seven worker-start errors |
| Ecosystem Integration | 46467400010 | FAIL | Workspace tests pass; contract test job 142020568920 cannot resolve package ID `atc-ecosystem-integration` |
| Ecosystem Release Readiness | 46467399662 | IN_PROGRESS | No final conclusion at observation |
| CodeQL | 46467400018 | IN_PROGRESS | No final conclusion at observation |

Detailed failed job IDs:
- Determinism Rust: 142019719495; Python: 142019719990.
- Blockchain Core Integration: 142019719764, 142019720385, 142019720392, 142019720404, 142019720716, 142019720843.
- ATC Test Suite Ruff: 142019720316; Aurora Vitest: 142019720404.
- Ecosystem contract test: 142020568920.

The Rust static scan identifies the same five paths: ShivaCore rate limiter, atc-maintenance repair/engineering, atc-atclang and Genesis Engine tools. The Python scan identifies 43 wall-clock/random sources, concentrated in Genesis Chronicles contracts/marketplace/battle engine plus engineering scripts. The Aurora worker error is a test-runtime startup failure in `undici/lib/interceptor/decompress.js` (`TypeError: Cannot read properties of undefined (reading 'bind')`); the job reports no tests executed after the worker failures.

**Interpretation:** the two successful governance/security workflows do not offset the failing determinism, core integration, test and ecosystem contract gates. The PR remains DRAFT; no merge or verification claim is made.
