# KECS-001 — Execution Plan and Gate Register

**Status:** EXECUTION PLAN / NON-NORMATIVE  
**Version:** 0.1.0  
**Snapshot date:** 2026-12-04  
**Control plane:** `a-townchain-ecosystem`  
**Normative authority:** `atc-standards`  
**Related proposal:** `docs/governance/KECS-001-PROPOSAL.md`  
**Related matrix:** `docs/integration/KECS-001-TEST-MATRIX.md`  
**Machine register:** `docs/audit/KECS-001-IMPLEMENTATION-REGISTER.json`

## 1. Purpose and operating rule

This file turns the KECS-001 proposal into a tracked execution sequence. It is not a new normative standard and does not authorize implementation changes in component repositories. Each work package must first inspect the current default branch, exact HEAD, canonical owner, normative contract, existing tests and open PRs/issues. Changes are made in the owning repository through isolated branches and reviewable PRs.

**No green status from file presence or historical evidence.** Every closure must cite exact source SHA, path/symbol, executable test, workflow run/job/step, exit result and artifact digest where applicable. Unknown evidence remains `NOT_ASSESSED`, `RESIDUAL` or `BLOCKED`.

## 2. Live organization census — 2026-12-04

The GitHub organization query returned 33 repositories. The default-branch refs below were read individually. All currently report `main` as the default branch.

- Observed repositories: **33**
- Observed active repositories: **26**
- Observed archived repositories: **7**
- Repositories with an exact main HEAD captured: **33/33**
- Module/source inventories completed by this census: **0/33**
- Functional completion status inferred from this census: **NONE**

This is a point-in-time GitHub inventory snapshot. The 33 repository names and all 7 GitHub archive flags match `atc-standards/registry/repositories.yaml` (33 entries; lifecycle split: 20 ACTIVE, 6 FROZEN, 7 ARCHIVED). It is not yet a complete repository audit and does not assess branch protection, code ownership, module inventory, CI, tests, vulnerabilities or documentation completeness. Summary-level inventory/tier statements in several governance documents remain inconsistent and are tracked in [atc-standards#141](https://github.com/A-TownChain-Okosystems/atc-standards/issues/141).

| Repository | Lifecycle | main HEAD |
|---|---|---|
| a-townchain | ACTIVE | `bd79758a6045bef09472e2dc1fce98551f15fb04` |
| atclang | ACTIVE | `516482abbfa93196ed44ed4c718d63ca43654d5f` |
| a-townchain-os-docs | ACTIVE | `35aa1492f947249ff680b4e0a42f6c1105c7467e` |
| a-townchain-os | ACTIVE | `8dbbb5ddfad1c170b30f3307fd9a646426d05b97` |
| atc-shivacore | ACTIVE | `d817de2deccb348f7f3bc82eb13ec015992aa7b8` |
| atc-contracts | ACTIVE | `72c4fa27427b02d1c55e1802978c59b78dc2d266` |
| atc-engineering | ACTIVE | `0f94b4f7cc7fb5bfc22cd82fc923e168b16288a1` |
| atc-node | ACTIVE | `821d049efc5b592e4728b36b64038d4ce5e7d2c6` |
| atc-algorithm | ACTIVE | `f25b43383433766c43df6c5c494ecb70cdb4a4b7` |
| atc-compute | ACTIVE | `89d833edf338085d6141b0c703ebf92a0db83a5e` |
| a-townchain-ecosystem | ACTIVE | `26d99e31ff2b4160e767df9fcacdecfe053fbd7b` |
| genesis-engine | ACTIVE | `3c2be8c11c00bf5b6a1a4de87760004e9c5d35ef` |
| atc-oracle | ARCHIVED | `8087d34ddb8c2d40a60178e8f3b4c52ea67d52a8` |
| globus-os | ACTIVE | `b4d506cbff0c0d370fe0ef5507114b66159f175f` |
| atc-ide | ACTIVE | `84a233b4fbe559b37e3db2e6633f6b30aa443380` |
| atc-wallet | ARCHIVED | `812a31d292364304c72cae8be6f448c130d7428e` |
| atc-vm | ACTIVE | `21132a49355eb5fd6ea4b8a7b4e4deb5d9be60f0` |
| atc-sdk | ACTIVE | `11e18587a4c2ada631af88f99e74c7582bccb92b` |
| atc-marketplace | ACTIVE | `2e2bc090c982f189566b67af9847043c59f7c103` |
| atc-toolchain | ACTIVE | `e42aed3ece0e84c8ff59bc7000720ff3a7cf549a` |
| atc-zkp | ACTIVE | `a284eeab3dfea29ad4fd56855541978e229e5dbc` |
| aurora-ai | ACTIVE | `e05b172b9fe65a5fd7b5e27f8c77558422e67cf6` |
| demo-repository | ACTIVE | `58c6bf577cee26163f44ccb417f5411cfd79e937` |
| genesis-chronicles | ACTIVE | `361dbc0a9e4340713c63894d5f4fb8e5bf031fb9` |
| atc-storage | ARCHIVED | `230746c1dc5e4c1355c2707368de50d6c1008660` |
| genesis-franchise-factory | ACTIVE | `673fa560322b1449e8f23cc38bf839de1b246361` |
| .github | ACTIVE | `7f76c5092ceeadb2bd5be4cc4a1161decd53f1a8` |
| atc-mining | ARCHIVED | `227f2d700307191f59596c5a78ccfd3a4b657aa9` |
| atc-explorer | ARCHIVED | `c4da05304f214bb68bd942e7705c96c35d9a18ae` |
| atc-standards | ACTIVE | `5ef28537b8d076dd9548b86ca53819d869a34d1a` |
| atc-interop | ARCHIVED | `5905fca02274704a00bdf708948180bc211a46d3` |
| atc-launchpad | ACTIVE | `83067c0bd13e8d2f0db81bbd2e203e3da9ae94d9` |
| atc-indexer | ARCHIVED | `7f3da49f30464471c8c1597ed59f6223050e79e4` |

## 3. Work packages and acceptance gates

| WP | Priority | Scope | Exit criteria | Initial status |
|---|---|---|---|---|
| WP-00 | P0 | Organization census | 33/33 default-branch refs captured; lifecycle counts recorded; source and limitations documented | COMPLETE — inventory only |
| WP-01 | P0 | Normative inventory reconciliation | Compare census with standards registry, repository audit and organization baseline; resolve missing/extra/archived lifecycle discrepancies | PARTIAL — names/lifecycle reconcile; summary/tier drift open (#141) |
| WP-02 | P0 | Architecture, ownership and SSOT | Every active capability mapped to exactly one implementation owner; duplicate and ambiguous owners dispositioned by approved ADR/SCR | NOT ASSESSED |
| WP-03 | P0 | Contract closure | Critical API/ABI/wire/data/crypto contracts have approved normative source, version policy and shared vectors | BLOCKED pending WP-01/02 |
| WP-04 | P1 | Functional test binding | Every applicable mandatory requirement maps to real executable test target and negative test | NOT ASSESSED |
| WP-05 | P1 | Cross-repository E2E | Every critical integration edge passes normal, negative/security and recovery scenarios on pinned endpoint SHAs | NOT ASSESSED |
| WP-06 | P1 | Security and operations | Threat model, SBOM/provenance, vulnerability disposition, soak, backup/restore and fault-injection evidence accepted | NOT ASSESSED |
| WP-07 | P1 | Release readiness | Reproducible build, signed artifacts, installation/update/rollback and independent release approval | BLOCKED until prior gates |

### WP-01 — immediate actions and observed result

**Documentation directory presence scan — completed 2026-12-04:** all 26 GitHub non-archived repositories returned a `docs/` directory from the GitHub Contents API (26/26 present, 0 missing). This is a presence-only check. It does not establish that the required documents exist, are current, accurate, traceable to standards, or match implementation. Repository-specific documentation coverage remains an open audit item.

**Completed on 2026-12-04:** the live GitHub repository name set matches `registry/repositories.yaml` 33/33; all 7 archived flags match. Registry lifecycle split is 20 ACTIVE, 6 FROZEN and 7 ARCHIVED. No repository lifecycle mutation is needed from this comparison.

**Open governance discrepancy — tracked by [atc-standards#141](https://github.com/A-TownChain-Okosystems/atc-standards/issues/141):** `registry/repositories.yaml` machine count is 33 but its header comment says 31; `AGENT_MANIFEST.md` §5 says 31; `ORG_ACTIVE_STATE_2026-09-15.md` says 31; `ATC-ORG-BASELINE-001` describes 27 governed repositories and omits six registry entries in its tier summary. The distinction between non-archived (26), lifecycle ACTIVE (20), FROZEN (6) and ARCHIVED (7) must be made explicit. `ATC-STD-REPO-AUDIT-001`'s 26-repository scope needs confirmation against that definition.



1. Read the current repository inventory and lifecycle requirements from `atc-standards`; this comparison is now performed against `registry/repositories.yaml` at blob `81cb6898001804d9a1c774e302cf39248d7860fc`.
2. Names and GitHub archive flags already match 33/33. Reconcile stale count/tier summaries and confirm the semantics of governed vs non-archived vs ACTIVE/FROZEN/ARCHIVED.
3. Identify the 26 non-archived repositories' default branch, protection status, CODEOWNERS/ownership metadata, required workflows and documentation structure.
4. Reconcile all seven archived repositories and verify whether any active capability still depends on archived code.
5. Publish a discrepancy table with evidence and owners; do not archive, unarchive, rename or delete repositories as part of the audit.

### WP-02 — immediate known review boundaries

- ShivaCore implementation authority remains `globus-os/modules/atc-shivacore/kernel/`; `atc-shivacore` must not become a second kernel.
- The system architecture review separates the OS/platform path from the deterministic L1 execution path.
- ATC-VM ownership/canonicality is under ADR-0002 / PR #264 review. The proposed decision must not be treated as merged normative authority; no `atc-vm` archival or duplicate removal before the governance gates are closed.
- Wallet, algorithm and VM paths must be bound to the approved source contracts before implementation work.
- Aurora memory lifecycle, side-effect authorization and runtime/tool-execution ownership remain explicit acceptance areas.

### WP-03 — known P0 contract risks to revalidate

- Transaction encoding/signature/amount-width agreement across standards, node, SDK and wallet.
- ATC-VM bytecode envelope, verifier, execution context and gas/resource semantics.
- L1 execution order, canonical State Root, atomic ledger commit and durable finality evidence.
- RPC submission-to-receipt roundtrip and replay/nonce/fee behavior.
- Aurora tool authorization and memory retention/deletion guarantees.

These are audit targets, not declarations that every current source has been re-read at the census snapshot. Each must be revalidated against live source files and normative standards before a fix is proposed.

## 4. Global stop conditions

- Any unresolved P0 normative conflict affecting consensus, cryptography, kernel isolation, signing authority or canonical state.
- Any critical capability with multiple competing implementation owners.
- Missing exact-SHA evidence for a claimed test or integration result.
- Unknown applicability or missing mandatory acceptance tests.
- Open Critical security finding or unapproved High finding.
- Failed rollback, recovery, state-integrity or deterministic execution test.

A stop condition keeps the affected release gate `BLOCKED`; it must not be averaged away by unrelated passing domains.

## 5. Evidence and status rules

For each requirement/test record:

`requirement_id`, `test_id`, repository, branch, full commit SHA, path/symbol/test target, blob SHA, environment, command, workflow run ID, job, step, exit code, log URL, artifact URL, artifact SHA-256, reviewer, timestamp, applicability decision and residual IDs.

Permitted test results: `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `NOT_ASSESSED`, `EXCLUDED`.

- `PASS` requires executable evidence at the pinned SHA.
- `EXCLUDED` requires an approved applicability decision and never counts as PASS.
- `CI_VERIFIED` does not imply `E2E_VERIFIED`.
- `E2E_VERIFIED` does not imply overall `VERIFIED` if security/governance/release evidence is missing.
- Completion percentage remains null until the mandatory denominator and applicability decisions are approved.

## 6. First canonical source audit — 2026-12-04

The read-only first-pass audit is recorded in [`KECS-001-CANONICAL-SYSTEMS-SOURCE-AUDIT-2026-12-04.md`](../audit/KECS-001-CANONICAL-SYSTEMS-SOURCE-AUDIT-2026-12-04.md). It inspected current source trees and selected source/evidence files for `a-townchain`, `globus-os`, `atclang`, `aurora-ai`, `genesis-engine` and `a-townchain-os`.

Observed blockers/residuals:

- A-TownChain active Node still runs empty transaction slices and inspected RPC dispatch has no transaction-submit method; existing [a-townchain#125](https://github.com/A-TownChain-Okosystems/a-townchain/issues/125) tracks the P0.
- `atc-standards/registry/repositories.yaml` declares `atc-shivacore` as canonical kernel repository while GlobusOS contains the kernel crate and its STATUS identifies the GlobusOS path as canonical. New P0 governance issue [atc-standards#142](https://github.com/A-TownChain-Okosystems/atc-standards/issues/142).
- GlobusOS Service Space exports a separately built contract VM, contract executor, mempool, blockchain and consensus modules. Canonical runtime ownership is registered in `a-townchain`; intended scope/reachability require owner review under [globus-os#45](https://github.com/A-TownChain-Okosystems/globus-os/issues/45). No deletion or migration authorized.
- GlobusOS architecture file tree still lists moved modules under kernel paths while current tree exports them from `service_space`.
- Current `.atc/evidence` records for L1, GlobusOS, ATCLang, Aurora and Genesis bind older commits; `a-townchain-os` has `bound_commit: pending` and tests `not_run`.
- ATCLang release gate explicitly remains NO-GO; Aurora AURORA-001 records multiple architecture-only components; Genesis release readiness lists pending SBOM/reproducibility/signing/runtime integration.

**Execution status:** source triage only. No local builds/tests or current Actions run/job/step evidence were executed in this pass. None of these findings is marked VERIFIED or closed.

## 7. Secondary repository source audit — 2026-12-04

The second read-only source triage is recorded in [`KECS-001-SECONDARY-REPOSITORY-SOURCE-AUDIT-2026-12-04.md`](../audit/KECS-001-SECONDARY-REPOSITORY-SOURCE-AUDIT-2026-12-04.md). Eight additional repositories were inspected: `atc-contracts`, `atc-sdk`, `atc-vm`, `atc-algorithm`, `atc-engineering`, `atc-compute`, `atc-node` and `atc-shivacore`.

New findings:

- Frozen `atc-vm` and `atc-algorithm` evidence still declares `canonical: true`, while the normative registry says both are frozen/non-canonical and migrated into `a-townchain`; tracked at [atc-standards#143](https://github.com/A-TownChain-Okosystems/atc-standards/issues/143).
- `atc-node` source explicitly identifies itself as Devnet-only, with read-only RPC, no TLS/authentication, no block production and no transaction submission in the inspected methods.
- `atc-compute` implements a bounded FIFO scheduler only; its own matrix says job schema, worker, metering, attestation, verification and settlement remain specification-only.
- Contract, SDK, VM, algorithm, node and engineering evidence files bind older commits, not current main HEADs. Historical PASS records do not establish current verification.
- `atc-shivacore` evidence agrees with GlobusOS support-repository ownership, but normative registry still conflicts; tracked at [atc-standards#142](https://github.com/A-TownChain-Okosystems/atc-standards/issues/142).

This remains source triage only. No local builds/tests or current Actions job logs were executed for these eight repositories. No source, registry, ownership or lifecycle changes were made.

## 8. Current overall decision

**KECS framework:** PROPOSAL / NON-NORMATIVE.  
**Repository ref census:** COMPLETE for 33 visible organization repositories at the recorded snapshot; registry names/archive flags match 33/33.  
**Repository inventory summary consistency:** RESIDUAL — atc-standards#141.  
**Documentation directory presence:** 26/26 non-archived repositories have `docs/`; content-level compliance NOT ASSESSED.  
**Repository/module audit:** PARTIAL — source triage on 14 repositories; full 16-area audit and 12 remaining non-archived repositories NOT COMPLETE.  
**Architecture and contract closure:** RESIDUAL / BLOCKED.  
**Functional integration:** NOT ASSESSED.  
**Production readiness:** NOT VERIFIED; no release claim is authorized.

Next gate: WP-02 canonical ownership/evidence reconciliation (#142 and #143), then continue the 16-area read-only audit across the remaining 12 non-archived repositories. Do not start broad implementation or change repository lifecycle before the P0 ownership and normative gates are complete.
