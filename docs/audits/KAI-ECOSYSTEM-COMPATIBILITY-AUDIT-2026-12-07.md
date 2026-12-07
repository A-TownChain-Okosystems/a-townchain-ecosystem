# KAI / A-TownChain Ecosystem Compatibility Audit

- **Audit date:** 2026-12-07
- **Status:** `BLOCKED` — architecture is a viable target model, but end-to-end compatibility is not demonstrated.
- **Scope:** architecture, normative specifications, implementation logic, configuration, repository ownership, CI and integration evidence.
- **Evidence policy:** findings below are tied to the repository HEADs and workflow runs listed in this document. They are an audit snapshot, not a claim that those refs remain current after this audit.
- **Change policy:** this audit documents findings only. No component implementation, standard, configuration, or main branch was changed as part of the audit.

## 1. Executive decision

The KAI architecture is structurally coherent as a target architecture: ShivaCore is the kernel/TCB, GlobusOS provides operating-system services, A-TownChain owns L1, ATC-VM is the canonical execution engine, ATCLang is the language/compiler layer, Aurora-AI provides AI capabilities, and Genesis Engine owns the creation/simulation domain. `atc-standards` is the normative standards source of truth; `a-townchain-ecosystem` is the integration, governance and evidence control plane.

However, the live repository evidence reviewed on 2026-12-07 does **not** establish a fully interoperable, bootable, end-to-end ecosystem. Material blockers exist in normative protocol agreement, Genesis/configuration consistency, node-to-VM execution, repository ownership, and integration CI.

**Release decision: BLOCKED.** Do not describe the whole ecosystem as integrated, E2E verified, or production-ready until the acceptance gates in section 9 pass with exact commit, test and artifact evidence.

## 2. Repository inventory and source-of-truth boundaries

The GitHub organization inventory returned 33 repositories: 26 non-archived and 7 archived. All listed repositories use `main` as their default branch at inventory time.

| Domain | Intended canonical owner / boundary |
|---|---|
| Normative standards | `atc-standards` |
| Integration, governance and evidence | `a-townchain-ecosystem` |
| ShivaCore kernel implementation | `globus-os/modules/atc-shivacore/kernel/` |
| GlobusOS | `globus-os` |
| A-TownChain L1 / node / state | `a-townchain` |
| ATC-VM | `a-townchain/components/vm` |
| ATCLang | `atclang` |
| Aurora-AI | `aurora-ai` |
| Genesis Engine | `genesis-engine` |
| OS installer/build/deployment output | `a-townchain-os` |

The repository inventory also contains separate repositories named `atc-shivacore`, `atc-vm` and `atc-node`. Their existence must not be interpreted as proof that they are canonical. Their status must be reconciled against the normative ownership registry and actual import/dependency paths. In particular, the audit found a conflicting `atc-node` canonical-source statement in the in-repository node README (see section 6).

## 3. Evidence baseline: repository HEADs

The following latest commit search results were obtained for the repositories central to this audit. These are the evidence anchors used for this snapshot.

| Repository | HEAD SHA |
|---|---|
| `atc-standards` | `5ef28537b8d076dd9548b86ca53819d869a34d1a` |
| `globus-os` | `95bce804be58e6e7a471284a850a4f128b347d0c` |
| `a-townchain` | `bd79758a6045bef09472e2dc1fce98551f15fb04` |
| `atc-vm` | `21132a49355eb5fd6ea4b8a7b4e4deb5d9be60f0` |
| `atclang` | `516482abbfa93196ed44ed4c718d63ca43654d5f` |
| `aurora-ai` | `e05b172b9fe65a5fd7b5e27f8c77558422e67cf6` |
| `genesis-engine` | `3c2be8c11c00bf5b6a1a4de87760004e9c5d35ef` |
| `a-townchain-os` | `8dbbb5ddfad1c170b30f3307fd9a646426d05b97` |
| `atc-node` | `821d049efc5b592e4728b36b64038d4ce5e7d2c6` |
| `a-townchain-ecosystem` | `19e1f4a7660bec84a97416258b96d3e85b0c49b8` |

Repository commit references:
- [atc-standards](https://github.com/A-TownChain-Okosystems/atc-standards/commit/5ef28537b8d076dd9548b86ca53819d869a34d1a)
- [globus-os](https://github.com/A-TownChain-Okosystems/globus-os/commit/95bce804be58e6e7a471284a850a4f128b347d0c)
- [a-townchain](https://github.com/A-TownChain-Okosystems/a-townchain/commit/bd79758a6045bef09472e2dc1fce98551f15fb04)
- [atc-vm](https://github.com/A-TownChain-Okosystems/atc-vm/commit/21132a49355eb5fd6ea4b8a7b4e4deb5d9be60f0)
- [atclang](https://github.com/A-TownChain-Okosystems/atclang/commit/516482abbfa93196ed44ed4c718d63ca43654d5f)
- [aurora-ai](https://github.com/A-TownChain-Okosystems/aurora-ai/commit/e05b172b9fe65a5fd7b5e27f8c77558422e67cf6)
- [genesis-engine](https://github.com/A-TownChain-Okosystems/genesis-engine/commit/3c2be8c11c00bf5b6a1a4de87760004e9c5d35ef)
- [a-townchain-os](https://github.com/A-TownChain-Okosystems/a-townchain-os/commit/8dbbb5ddfad1c170b30f3307fd9a646426d05b97)
- [atc-node](https://github.com/A-TownChain-Okosystems/atc-node/commit/821d049efc5b592e4728b36b64038d4ce5e7d2c6)
- [a-townchain-ecosystem](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/commit/19e1f4a7660bec84a97416258b96d3e85b0c49b8)

## 4. P0 — normative transaction and cryptography conflict

The reviewed standards contain a material conflict:

| Property | Frozen ATC-STD-600 v1.3.0 | ATC-PROTO-TX-001 v1.0.0 |
|---|---|---|
| Status | Approved / Frozen | Draft |
| Signature scheme | Ed25519 | secp256k1 ECDSA |
| Amount width | u64 | u128 |
| Public-key representation | Ed25519 key | 33-byte SEC1 key |
| Signature representation | Ed25519 signature | 64-byte ECDSA signature |
| Hash/domain details | Legacy contract | SHA-256 / TX-DOMAIN-V2 |

The newer transaction direction cannot silently supersede a frozen approved standard while the registry still declares the frozen standard normative. This affects transaction serialization, wallet signing, SDK encoding, node validation, replay protection, amount range and cross-client consensus.

The wallet protocol `ATC-PROTO-WALLET-001` is also still marked Draft in the reviewed specification set. Therefore, a single ratified wallet-to-node transaction contract is not established by this evidence.

**Required resolution:**
1. Record a formal standards decision identifying the one normative L1 transaction profile.
2. Explicitly supersede or amend conflicting frozen standards through the standards governance process; do not leave two active interpretations.
3. Define exact canonical byte encoding, chain/domain separation, key/signature lengths, low-S rule, amount width, endianness, nonce/replay semantics and error behavior.
4. Publish language-independent positive and negative conformance vectors.
5. Demonstrate identical accept/reject and decoded transaction results in Rust node, wallet, SDK and any reference implementation.
6. Only then mark the selected contract ratified and update the protocol registry.

## 5. P0 — Genesis and economic configuration divergence

The reviewed ShivaCore service-space Genesis implementation contains values that do not match the current target chain configuration:

| Parameter | Reviewed implementation | Current target contract |
|---|---:|---:|
| Chain ID | 658467 | 658467 |
| Block time | 3 seconds | 360 seconds |
| Amount representation | u64 | u128 |
| Decimal places | 8 | 18 |
| Genesis digest | FNV-based test/helper approach | Cryptographic, canonical digest required |
| Quorum representation | floating-point 0.667 | Deterministic integer/fraction rule required |

Additional reviewed implementation details:
- `GenesisAllocation.amount` is u64.
- The implementation comments describe 1 ATC as 10^8 base units.
- The current target uses 10^18 base units.
- `BridgeBlock.total_fees` is u64.

These are consensus-sensitive configuration values. If separate nodes derive different genesis bytes, amounts, parameters or genesis hashes, they can initialize incompatible chains.

**Required resolution:**
- Define one versioned, canonical chain/genesis configuration in the normative source of truth.
- Use explicit integer widths and units in every consensus-facing structure.
- Define canonical serialization and cryptographic genesis/state digest algorithms.
- Eliminate floating-point consensus parameters.
- Add a genesis fingerprint test that compares all node/client implementations byte-for-byte.
- Reject startup when the configured chain fingerprint differs from the expected network fingerprint.

Source reviewed: `globus-os/modules/atc-shivacore/service_space/src/genesis.rs` at the GlobusOS HEAD listed in section 3.

## 6. P0/P1 — Node, VM and repository ownership boundaries

### 6.1 Node execution path

The reviewed node architecture and source evidence indicate a devnet-oriented consensus loop, but do not establish the complete production execution path. The reviewed implementation evidence includes:
- consensus loop operating with an empty transaction list in the relevant path;
- no demonstrated complete transaction RPC → mempool → block execution → state commit → persistent finality path;
- no demonstrated direct linkage of the canonical `a-townchain/components/vm` into the node execution path;
- no demonstrated persistent, independently verifiable finality proof in the complete E2E flow.

This is an integration gap, not proof that every individual subsystem is absent.

**Required resolution:** prove a single deterministic path from signed wallet transaction through node admission, mempool, block construction, VM execution, state-root calculation, durable commit, consensus finality and restart recovery.

### 6.2 Node ownership contradiction

The governance registry identifies `a-townchain/components/node` as the intended canonical location and `atc-node` as migrated. However, the reviewed README under `a-townchain/components/node` still describes `atc-node` as canonical. The repository inventory also shows `atc-node` as a non-archived repository.

**Required resolution:**
- Make the standards ownership registry authoritative.
- Correct the README and any Cargo/workspace/import references.
- Decide whether `atc-node` is frozen, archived, or retained only as a migration source.
- Add an automated ownership check preventing new canonical code from being added to a retired location.

### 6.3 VM ownership

The intended canonical VM is `a-townchain/components/vm`; the separate `atc-vm` repository is not to become a competing implementation. The compatibility gate must prove the canonical VM is the runtime actually invoked by the node, rather than relying on matching names, documentation or standalone unit tests.

## 7. P1 — Recovery specification drift

The reviewed `globus-os/docs/identity/SPEC-RECOVERY-001.md` still describes legacy Ed25519 transaction signing and u64 amount fields. Those statements conflict with the newer secp256k1/u128 transaction direction.

**Required resolution:** classify every cryptographic field in the recovery document as either (a) account/key recovery, (b) wallet authentication, or (c) L1 transaction signing. Do not conflate these roles. Update the recovery contract only after the normative transaction profile is decided. Add schema/version and migration compatibility tests.

## 8. CI and integration evidence observed

Workflow results are evidence about the exact run/commit, not a blanket statement about the current state of a repository.

### 8.1 Ecosystem integration workflow — 2026-12-07

Repository: `a-townchain-ecosystem`

| Workflow run | Failed job / step | Observed error |
|---|---|---|
| [47769497901](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47769497901) | Ecosystem contract tests / Run integration crate | `package ID specification atc-ecosystem-integration did not match any packages` |
| [47769497885](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47769497885) | persistent-atc-node-multi-process-e2e | `no test target named persistent_multi_node_consensus_e2e` |
| [47769497885](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47769497885) | wallet-node-process-e2e | `no test target named wallet_node_process_e2e` |
| [47769497885](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47769497885) | tx-block-reward-state-finality-e2e | `no test target named l1_transaction_lifecycle_e2e` |
| [47769497928](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47769497928) | aurora-tests | npm test/build failed |
| [47769497928](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47769497928) | a-townchain-python | scoped Ruff check failed |

The first four failures are concrete workflow-to-workspace/test-target mismatches. They mean the intended integration tests were not run successfully; they do not prove that the underlying feature logic itself failed.

### 8.2 A-TownChain CI

Observed workflow runs:
- [44741687171](https://github.com/A-TownChain-Okosystems/a-townchain/actions/runs/44741687171): locked Cargo checks failed in `atc-mining` and `atc-node` algorithm integration jobs.
- [44741687199](https://github.com/A-TownChain-Okosystems/a-townchain/actions/runs/44741687199): npm test/build and pytest failed; wallet Cargo job succeeded; consensus-boundary and evidence-binding jobs were skipped.

### 8.3 Aurora-AI CI

Observed workflow runs:
- [45129307422](https://github.com/A-TownChain-Okosystems/aurora-ai/actions/runs/45129307422): Rust and Python jobs succeeded; Node job failed. The log shows Vitest worker startup errors, including `TypeError: Cannot read properties of undefined (reading 'bind')` and seven unhandled errors.
- [45129307501](https://github.com/A-TownChain-Okosystems/aurora-ai/actions/runs/45129307501): npm test/build and the evidence-binding pytest job failed; Rust job succeeded.

The Vitest failure is currently classified as a test-runner/environment failure until the root cause is isolated. It must not be reported as a proven Aurora inference/runtime defect.

### 8.4 Other component workflows

The sampled ecosystem workflow showed successful jobs for ATCLang quality, ShivaCore tests and Genesis Engine checks, while Aurora tests and the scoped A-TownChain Python check failed. A successful component job is not an E2E integration proof.

No matching push workflow run was returned for the sampled Genesis Engine HEAD in the query used for this audit. This is **missing evidence**, not proof that Genesis has no CI.

## 9. Required integration gates and acceptance criteria

| Gate | Required evidence | Acceptance condition |
|---|---|---|
| G0 — Ownership / SSOT | Registry, repository inventory, import/workspace graph | One canonical owner per implementation; no active contradictory ownership |
| G1 — Protocol contract | Ratified specs, canonical encoders, conformance vectors | Wallet, SDK, node and reference decoder agree byte-for-byte |
| G2 — Genesis / configuration | Versioned config, canonical digest, startup validation | All nodes derive identical genesis and chain fingerprint |
| G3 — VM integration | Node dependency graph and execution tests | Node invokes canonical VM; no alternate runtime implementation |
| G4 — L1 lifecycle | RPC, mempool, block, execution, state-root, durable commit | Signed transaction changes persisted state deterministically |
| G5 — Consensus / recovery | Multi-process or multi-host tests, signed votes, finality proof, restart | Nodes agree on finalized state and recover without divergence |
| G6 — Ecosystem E2E | Reproducible integrated environment and artifact provenance | Required cross-component flows pass on pinned SHAs |
| G7 — Release | Security, determinism, E2E, provenance and release review | All mandatory gates pass; no unresolved P0 |

Status vocabulary must remain precise:
- `IMPLEMENTED`: source implementation exists.
- `TESTED`: named tests pass on a stated SHA.
- `CI_VERIFIED`: required CI jobs pass on a stated SHA.
- `E2E_VERIFIED`: complete integration scenario passes on pinned SHAs.
- `VERIFIED`: all applicable acceptance evidence is complete and reviewed.
- `RESIDUAL`: known limitation with owner and mitigation.
- `BLOCKED`: acceptance criteria are not met.
- `EXCLUDED`: explicitly out of scope with rationale.

Green CI alone must never promote a capability to `E2E_VERIFIED` or `VERIFIED`.

## 10. Remediation sequence

1. **Freeze scope, not development forever:** no new duplicate protocol/runtime implementation while the contracts are reconciled.
2. **Resolve G0 ownership:** settle `atc-node`, `atc-vm` and ShivaCore repository status; update registry and stale README references.
3. **Resolve G1 transaction standard:** formally decide Ed25519/u64 versus secp256k1/u128; update all dependent specifications only after ratification.
4. **Resolve G2 genesis contract:** align block time, decimal scale, amount types, digest and deterministic quorum parameters.
5. **Resolve G3/G4 node execution:** link the canonical VM and complete transaction-to-persistent-state lifecycle.
6. **Repair CI invocation:** make Cargo package selectors and named test targets match actual workspace manifests and test declarations. Do not weaken or remove intended gates merely to turn CI green.
7. **Repair Aurora test environment:** isolate the Vitest worker startup root cause and restore meaningful test execution; separately repair evidence-binding tests.
8. **Run G5/G6:** multi-node consensus, finality, restart/recovery and full ecosystem E2E on exact pinned SHAs.
9. **Publish a new audit snapshot:** record source SHA, changed paths, test run/job/step, logs, artifacts and SHA-256 digests.

## 11. Risks and non-claims

- This document does not claim that every repository, file or workflow in all 33 repositories has been exhaustively audited. The deep technical review focused on the core repositories and concrete integration evidence described above.
- This document does not claim that a missing workflow result means no workflow exists.
- This document does not claim that a failing test invocation proves the feature implementation is defective; some failures are invalid package/test-target selectors.
- No production readiness, full hardware compatibility, complete security assurance, or E2E verification is claimed.
- All findings must be revalidated against current default-branch HEADs before implementation changes or release decisions.

## 12. Audit change record

- Central documentation location: `a-townchain-ecosystem/docs/audits/`.
- This audit is governance/evidence documentation only.
- Component implementations and normative standards were not modified by this audit.
- The audit branch is intended for review; merge only after documentation review and any required evidence corrections.

---
**Final assessment:** KAI has a coherent architectural direction, but the ecosystem is not yet demonstrated as one interoperable system. The highest-value work is to resolve normative transaction and Genesis conflicts, enforce single ownership, complete the canonical node-to-VM-to-state path, and make the integration gates execute real tests rather than invalid package/test selectors.


## 13. CI failure root-cause addendum — PR #271 validation snapshot

The audit PR itself triggered new workflow runs on head `453bf0db4e661bdf8077170d4b3042dc74e1532b`. The results below were inspected directly from the failed job logs on 2026-12-07. They are distinct from the earlier baseline runs in section 8.

### 13.1 Blockchain Core Integration — run 47824509572

Run: [47824509572](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47824509572)

Observed failures:
- `atc-sdk`: workflow manifest `components/atc-sdk/Cargo.toml` does not exist. The repository tree contains SDK manifests under `components/a-townchain/components/sdk/Cargo.toml` and nested modules; the workflow path is not a valid root manifest.
- `atc-indexer`: workflow manifest `components/atc-indexer/Cargo.toml` does not exist; no matching canonical indexer Cargo manifest was found in the audited tree.
- Canonical VM, governance, node and mining jobs fail at `cargo fmt -- --check` because tracked Rust files are not rustfmt-clean. Examples include VM tests under `components/a-townchain/components/vm/tests/`, governance files under `components/a-townchain/modules/atc-governance/src/`, node files under `components/atc-node/src/`, and mining files under `components/atc-mining/src/`.
- Because the Format step fails, Check, Test and Clippy are skipped in those matrix jobs. Therefore this run does not provide compile, test or lint evidence for those crates.

Classification:
- Invalid SDK/indexer manifest selectors: workflow configuration / repository inventory mismatch.
- Rustfmt differences: source formatting failures, not demonstrated semantic defects.
- No implementation behavior should be changed solely to satisfy rustfmt.

### 13.2 Determinism Gate — run 47824510153

Run: [47824510153](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47824510153)

- Python scan reports 43 unallowlisted wall-clock/randomness findings across the scanned `components/a-townchain` tree. Locations include general tooling, knowledge-indexing/CI-triage scripts, Genesis franchise-factory and Genesis Chronicles contract/game modules.
- Rust scan reports five findings: `tooling/atc-engineering/crates/atc-atclang/src/lib.rs:160`, `atc-maintenance/src/engineering.rs:347`, `atc-maintenance/src/repair.rs:156`, `ai/genesis-engine/modules/atc-genesis-tools/src/lib.rs:20`, and `kernel/atc-shivacore/modules/atc-security/src/rate_limit.rs:22`.
- The same workflow reports successful byte-identical repeated test output for the Python scan; the source scan alone causes the gate failure.

Classification:
- The scanner currently traverses broad application/tooling trees, not a precisely defined consensus/TCB scope.
- Wall-clock use in governance tooling, build/maintenance utilities, game simulation or security rate limiting is not automatically a consensus nondeterminism defect. Each finding requires call-site and execution-boundary review.
- Do not bulk-allowlist or remove time/randomness APIs. Define deterministic execution boundaries first; then either replace nondeterministic inputs at consensus boundaries with explicit deterministic inputs, or document reviewed non-consensus exclusions with owner, rationale and test evidence.

### 13.3 ATC Test Suite — run 47824509582

Run: [47824509582](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47824509582)

- Scoped Ruff check reports one fixable F401 finding: unused `pytest` import in `components/a-townchain/tools/atc-sc-validator/tests/test_contract_registry_gate.py:14`.
- Aurora AI Studio tests fail before test collection: Vitest cannot start worker processes because Undici throws `TypeError: Cannot read properties of undefined (reading 'bind')`.
- The Aurora workflow pins Node.js 20, while the locked `undici@8.12.2` package declares `engines.node >=22.19.0`. This is a verified runtime-version mismatch and the leading root cause for the worker startup failure.
- Aurora production build completes successfully in this run. The build emits chunk-size warnings; those are not the test failure.

Classification:
- Ruff: simple unused-import cleanup.
- Aurora: CI runtime configuration is incompatible with the locked dependency engine requirement. Align the workflow Node version with the lockfile (at least 22.19.0) and rerun tests; do not mask the Vitest error or skip the tests.
- Build chunk-size warnings are optimization follow-up, not a release blocker by themselves.

### 13.4 Required remediation before merge

1. Correct or remove the invalid Cargo matrix entries only after the canonical SDK and indexer ownership/manifests are confirmed. Do not invent a manifest for an unimplemented indexer.
2. Run rustfmt on the identified canonical crates and commit formatting-only changes separately from semantic changes; then rerun fmt, check, test and clippy.
3. Fix the unused Ruff import and rerun the scoped Ruff gate.
4. Align the Aurora CI Node runtime with the lockfile's `undici@8.12.2` engine requirement and rerun Vitest plus build.
5. Refine the determinism gate scope around explicitly deterministic consensus/TCB code. Review every reported call site and preserve fail-closed behavior for actual consensus execution.
6. Re-run all affected workflows on the resulting head SHA. A successful documentation check does not substitute for these component gates.

**Merge status:** PR #271 remains Draft and unmerged. This addendum documents observed CI causes; it does not mark any remediation complete.


## 14. Follow-up CI validation — updated PR head

- **PR:** [#271](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/pull/271)
- **Head SHA:** `02faf3e6ebad9e5eea74d63e419fda10bbddaf27`
- **Validation date:** 2026-12-07
- **Result:** still `BLOCKED`; this follow-up run is not a merge approval.

### 14.1 Workflow results

| Workflow | Run | Result | Verified failure |
|---|---:|---|---|
| CodeQL | [47825375773](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47825375773) | success | — |
| Security Assurance | [47825371071](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47825371071) | success | — |
| Repository Governance | [47825369910](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47825369910) | success | — |
| Blockchain Core Integration | [47825369865](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47825369865) | failure | Rust format step and invalid manifest matrix paths |
| Determinism Gate | [47825369990](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47825369990) | failure | Rust/Python source scan findings |
| ATC Test Suite | [47825369956](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47825369956) | failure | Ruff F401 and Aurora Vitest |
| Ecosystem Integration | [47825369834](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47825369834) | failure | Cargo package selector `atc-ecosystem-integration` not found |
| Ecosystem Release Readiness | [47825370140](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/actions/runs/47825370140) | failure | canonical inventory, Cargo workspace boundaries, Python lint and npm dependency resolution |

### 14.2 Newly isolated Release Readiness failures

**Repository integrity**
- The workflow's hard-coded canonical component list expects `components/globus-os`.
- The job exits with `MISSING components/globus-os`.
- This is a repository-layout/validation-manifest mismatch: GlobusOS is a separately owned repository in the documented architecture, not a component directory that should be fabricated inside the ecosystem control-plane repository.
- Correct the validator to check the canonical repository inventory / explicit integration references, not require a duplicate implementation subtree.

**Rust workspace validation**
- Several nested Rust manifests report: `current package believes it's in a workspace when it's not`.
- Confirmed examples include `components/aurora-ai/modules/atc-aurora-memory/Cargo.toml`, `components/atc-launchpad/Cargo.toml`, and `components/atc-interop/modules/atc-bridge/Cargo.toml`.
- The validator is invoking Cargo from a context that resolves the root `Cargo.toml` as workspace root, while the nested package is not correctly included/excluded or given an independent workspace boundary.
- Required action: map each manifest to its intended workspace owner, then correct workspace members/excludes or invocation directory. Do not blanket-add empty workspace tables without confirming dependency and lockfile ownership.

**Python project validation**
- The aggregate Python validation fails across multiple discovered project roots; one reported section contains 183 Ruff findings, and other sections report additional findings.
- This is broader than the one F401 in the scoped ATC Test Suite. Treat each project root independently and preserve the TCB boundary: Python tools/research/AI only, never consensus-critical implementation.
- Required action: publish a per-project finding inventory and fix imports/style separately from semantic determinism findings. Do not use global auto-fix across all projects without review.

**JavaScript dependency validation**
- Multiple Explorer package roots fail `npm install` with `ERESOLVE` dependency-tree conflicts.
- Some SDK package roots fail `npm ci` and the validator's fallback `npm install` does not provide a clean, reproducible lockfile installation.
- Required action: inspect each package's `package.json` and lockfile pair; identify the conflicting peer/dependency versions; update one canonical package root at a time and verify with clean `npm ci`. Do not use `--force` or `--legacy-peer-deps` as a substitute for dependency resolution.

### 14.3 Merge decision and corrective sequence

PR #271 remains open, Draft, and unmerged. The latest head has successful CodeQL, Security Assurance and Repository Governance checks, but multiple required workflows fail. GitHub's `mergeable: true` only indicates that Git can merge the branches; it is not evidence that required checks pass or that the PR is approved.

Next remediation order:
1. Fix the release-readiness validator's incorrect expectation that separately owned repositories must exist as nested component directories.
2. Reconcile Rust workspace membership and manifest invocation against canonical repository/workspace ownership.
3. Produce a bounded Python lint inventory, then correct the scoped Ruff error and review the wider failures.
4. Resolve npm dependency conflicts at the canonical Explorer/SDK package roots and prove clean lockfile installs.
5. Repair the existing Rust formatting and invalid Cargo matrix paths; restore check/test/clippy execution.
6. Review determinism scan findings by execution boundary; retain fail-closed checks for consensus/TCB code.
7. Re-run every required workflow on the final head SHA and record job-level evidence before changing the PR from Draft.

No implementation, standard, configuration, or main-branch change is claimed by this addendum. All findings above are observations from the named run IDs and must be revalidated after remediation.


## 15. Follow-up root-cause refinement — integration target and current-head CI

### 15.1 Ecosystem integration crate is present but intentionally non-buildable

The earlier wording "package selector does not match any packages" is accurate for the workflow command, but incomplete as a root-cause statement.

Evidence from the current audit branch:
- Root `Cargo.toml` explicitly excludes `integration` from the root workspace.
- `components/a-townchain/ecosystem/integration/Cargo.toml` declares package `atc-ecosystem-integration`.
- That manifest contains a path dependency on `../../modules/atc-blockchain/kernel` and explicitly documents that this target was deleted on 2026-11-14.
- The integration crate also describes its node and SDK path dependencies.

Therefore, merely changing `cargo test -p atc-ecosystem-integration` to `cargo test --manifest-path ...` would not repair the crate: Cargo would then reach a known missing path dependency. The proper remediation is to reconcile the integration contract with canonical node/SDK ownership and the actual supported execution path, then either restore a valid integration test using canonical dependencies or keep the test target explicitly BLOCKED with a non-misleading gate. Do not recreate the deleted duplicate blockchain crate.

### 15.2 Current PR head checks

After this audit update, GitHub started a new workflow set on head `92682c6da142ec4c2ae636bf6a1d39076860cfb0`:
- Repository Governance run `47831157952`: success
- Security Assurance run `47831157956`: success
- Blockchain Core Integration run `47831157819`: failure
- Determinism Gate run `47831157829`: failure
- ATC Test Suite run `47831157965`: failure
- Ecosystem Integration run `47831157806`: failure
- Ecosystem Release Readiness run `47831158021`: in progress at observation time
- CodeQL run `47831158193`: in progress at observation time

These are the first checks observed on the updated audit head. Do not transfer conclusions from the previous head's completed runs to this head; collect final job results before any merge decision.

### 15.3 Corrective boundary

This is a documentation/control-plane repository. Its validators must verify canonical repositories and integration contracts without requiring duplicate implementation directories or manufacturing packages to satisfy hard-coded lists. The integration crate remains a real source artifact, but its declared deleted dependency means it is not presently a valid executable integration test.
