# PR #69 / PR #281 – Remediation and Source Evidence

**Datum:** 2026-12-10  
**Status:** PR #69 CI-validated; PR #281 validation pending / merge blocked.  
**Scope:** Canonical Aurora source, ecosystem subtree synchronization, Markdown policy workflow, Ruff, Rust formatting, determinism and integration gates.

## 1. Canonical source revisions

| Repository | PR / branch | Source HEAD | State |
|---|---|---|---|
| `aurora-ai` | #69 `fix/node-runtime-22.22.2` | `5e98a4e7b2084aafff58ac8373ea7a0410fe442b` | Open; CI checks green on tested source revision |
| `.github` | #36 `fix/markdownlint-exclude-policy-checkout` | `1aff7994a4e9322accf3abb39f8eb6bd08f6a91e` | Open draft; reusable workflow correction |
| `a-townchain` | #135 `fix/remove-unused-pytest-import-2026-12-07` | `d5caea24f15a27219f2ccb0afb7b37e8b03befb5` | Open draft; Ruff F401 correction |
| `a-townchain` | #144 `fix/canonical-rustfmt-39-files` | `d61b74c028c5e505af96f7508cfad2aa8035b205` | Open draft; formatting-only source changes, 40 files |
| `a-townchain-ecosystem` | #281 `fix/aurora-node-runtime-22.22.2` | `e1fd0324539374aa5e3ef772b06807d9f95c9b37` | Open; CI queued |

The duplicate Ruff PR #147 was closed. Existing canonical PR #135 remains the source change; no canonical source PR was merged during this remediation.

## 2. Aurora source-to-subtree blob equality

The following canonical files and embedded copies under `components/aurora-ai/` were re-fetched and compared by Git blob SHA. All five pairs are byte-identical.

| Canonical path | Canonical = embedded blob SHA |
|---|---|
| `modules/atc-aistudio/package.json` | `d976f658f3d4b86474edf413b35fe0255fbb04a0` |
| `modules/atc-aistudio/package-lock.json` | `1b169c6f35de3b906c1641eda85e1d6bf42787c3` |
| `.github/workflows/test-suite.yml` | `0cfb5d87b3a5ffa087f5f7154cca5cf85f52e30c` |
| `.github/workflows/code-quality.yml` | `9211ef9c79372e173229b29361d8a211fea1afc1` |
| `.github/workflows/markdownlint.yml` | `60e7772bb6df78c811e5966e2a92f57cc82da5cb` |

The canonical and embedded Aurora `FILE_REGISTER.md` copies are also byte-identical at blob `e21a11e946e4a21b0b6f57c0df368993a03b3a82`.

## 3. Ruff source-to-subtree equality

The unused `pytest` import was removed from the canonical contract-registry test file in PR #135. The canonical source and embedded subtree both resolve to:

`6d83e6e9d67031e11b93de361c60f010673fc380`

Embedded path: `components/a-townchain/tools/atc-sc-validator/tests/test_contract_registry_gate.py`.  
Canonical path: `tools/atc-sc-validator/tests/test_contract_registry_gate.py`.

This is a one-line import-only change. PR #135 remains open; the mirror does not imply canonical merge acceptance.

## 4. Rust formatting source-to-subtree equality

Formatting-only files were synchronized from canonical `a-townchain` PR #144 into `components/a-townchain/`. The following blob SHAs identify the source files copied into the ecosystem subtree.

### ATC-VM

| Canonical path | Blob SHA |
|---|---|
| `components/vm/examples/exec_receipt.rs` | `64736670c982f9c7852fd0615194479e46614bcf` |
| `components/vm/src/assembler.rs` | `73c2a2940c20717b9a8acfd40fb331795d8bf13d` |
| `components/vm/src/context.rs` | `2f22ae04cb83601183f5cd53a4a91b647d3fc06a` |
| `components/vm/src/lib.rs` | `402ad91915465ce9c4030f1391351861cb003177` |
| `components/vm/src/main.rs` | `4ab309c371ed883cc88b73a10b0e84bce6ab6a3e` |
| `components/vm/tests/atcb_v2.rs` | `7a2289ab2be1cb1030dfed333e3c69625a15e2a0` |
| `components/vm/tests/exec_chain_e2e.rs` | `476d0203f6da6fcacb1d4f341fff09ff48531de9` |

### ATC-Governance

| Canonical path | Blob SHA |
|---|---|
| `modules/atc-governance/src/delegation.rs` | `a64fc940c50cd638802246d04a1fc9d76c8267e0` |
| `modules/atc-governance/src/lib.rs` | `67b1b6b76772db6cc43f70c4c77146587434f0fe` |
| `modules/atc-governance/src/proposal.rs` | `53e7a24e309c798955e8080b17993376e14066d7` |
| `modules/atc-governance/src/timelock.rs` | `737763ac249762897374abe5144cf64bfd33c3c3` |
| `modules/atc-governance/src/treasury.rs` | `07c7c26674225d60ae6341847ba20d38c6b23008` |
| `modules/atc-governance/src/voting.rs` | `a1bfbbf2a941f977e24e3e938c2e32c1e85612c7` |

### Nested canonical SDK

| Canonical path | Blob SHA |
|---|---|
| `components/sdk/modules/atc-sdk/rust/src/lib.rs` | `0dc551b76b238fecb943caf7cab32a1c29548d0d` |

The 14 listed files are formatting-only source changes; no protocol or runtime behavior change is intended. PR #144 remains open. Its exact-head CI still needs to validate the added nested SDK file.

## 5. Cargo workspace boundary

The umbrella repository's root `Cargo.toml` excludes the entire imported `components/a-townchain` subtree. Reason: `components/a-townchain/Cargo.toml` owns a nested workspace. The parent umbrella workspace must not claim nested package manifests or cause Cargo to resolve them against the wrong workspace root.

Umbrella root manifest blob: `1fdf16d63da533f991a94320b305bf0d0412f0ac`.

## 6. CI evidence

### Aurora PR #69

| Check | Run ID | Result |
|---|---:|---|
| ATC Test Suite (npm, Rust, pytest) | `48587808918` | PASS — all three jobs |
| Markdown Lint | `48587809514` | PASS |
| SDK Build and Test | `48587808882` | PASS |
| Aurora AI Code Quality | `48587809140` | PASS |
| CodeQL | `48587808879` | PASS |
| Dependency Review | `48587808861` | PASS |
| Repository Governance | `48587809126` | PASS |

The test-suite evidence commit is `5e98a4e7b2084aafff58ac8373ea7a0410fe442b`; its recorded test binding points to tested merge commit `f8b545e1c32d580a0d5f39a669f40436bbb0563b`. SCR-0086 is verified on run `48587808918`: npm, Rust and pytest all passed, and the evidence update was pushed successfully.

Markdown lint initially scanned the checked-out `.org-github-policy/**` tree. PR #36 adds an explicit exclusion while retaining caller Markdown lint. That exposed a real Aurora MD028 finding in `FILE_REGISTER.md`, which was corrected and then passed on run `48587809514`.

### Ecosystem PR #281

At the time this record was written, current exact-head CI on `e1fd0324539374aa5e3ef772b06807d9f95c9b37` was queued/pending:

- Blockchain Core Integration: `48588827108`
- Determinism Gate: `48588827343`
- Ecosystem Integration: `48588827046`
- Ecosystem Release Readiness: `48588827063`
- ATC Test Suite: `48588827110`
- Rustdoc Debt Ratchet: `48588827114`
- Repository Governance: `48588827119`
- Security Assurance: `48588827268`
- CodeQL: `48588827143`
- Code Quality: `48588812673`

No PASS status is claimed for these queued runs. Re-fetch the exact PR head and all run/job/step logs before any merge decision.

## 7. Remaining blockers

1. **Determinism:** The previous exact-log review reported 43 Python clock/random findings and 5 Rust clock findings. These need call-path review and justified treatment; no blanket allowlist was introduced.
2. **Integration crate:** The workflow's `cargo test -p atc-ecosystem-integration` targets a package not in the umbrella workspace. The canonical nested `components/a-townchain/ecosystem/integration/Cargo.toml` is excluded because its dependency points to the deleted `modules/atc-blockchain/kernel` path. The legacy root `integration/Cargo.toml` also references a missing path. This is a genuine integration boundary defect; do not convert it into a silent skip or a false green.
3. **Canonical PR dependencies:** PR #36, PR #135 and PR #144 remain open. The ecosystem mirror must be reconciled against their final merged source SHAs before PR #281 can be considered for merge.
4. **Evidence status:** The umbrella `.atc/evidence/evidence.yaml` remains unchanged and is not upgraded to VERIFIED. Exact source blob equality is recorded here; it does not establish integration, E2E or release verification.

## 8. Merge decision

- **PR #69:** GitHub reports mergeable; exact-head CI is green. Merge dependency: shared workflow PR #36 must be merged or its immutable workflow commit otherwise made durable in the organization default branch.
- **PR #281:** GitHub reports mergeable, but exact-head CI is pending and determinism/integration blockers remain. **Do not merge.**
- No merge action was performed during this remediation.


---

## 9. Live exact-head checkpoint — 2026-12-10 17:35 CET

This section supersedes the pending/queued status statements in §6–§8 for the PR revisions identified below. Earlier run IDs and source revisions remain historical evidence only.

### 9.1 Current pull-request and canonical source heads

| Repository | PR | Current branch | Exact head | State |
|---|---:|---|---|---|
| `aurora-ai` | #69 | `fix/node-runtime-22.22.2` | `5e98a4e7b2084aafff58ac8373ea7a0410fe442b` | OPEN, mergeable=true |
| `a-townchain-ecosystem` | #281 | `fix/aurora-node-runtime-22.22.2` | `bafe42725fe96cc10bc12e37f45f2bdbe989b7e7` | OPEN, mergeable=true, technical BLOCKED |
| `a-townchain` | #135 | `fix/remove-unused-pytest-import-2026-12-07` | `bc0493ed362c117e03fc3567b8f8157c6c5d45e9` | OPEN, DRAFT, unmerged |
| `a-townchain` | #144 | `fix/canonical-rustfmt-39-files` | `39ca8e30acf33c5cea535783f525b92ed9aa6fd6` | OPEN, DRAFT, unmerged |

### 9.2 PR #69 exact-head qualification

The successful validation set recorded in §6 ran against `38a9faacda12c8a990313a206bf1110bf8a16f2e`. GitHub compare confirms current head `5e98a4e7b2084aafff58ac8373ea7a0410fe442b` is exactly one commit ahead, with only `.atc/evidence/evidence.yaml` changed (4 additions / 4 deletions). A fresh Actions run set could not be retrieved for the current evidence-only head.

SCR-0086 remains fixed and the prior test evidence remains valid for the code-identical parent. Markdown Lint also passed on that tested parent after the shared workflow scope correction and MD028 cleanup. Do not call the current head exact-SHA CI-verified until its own required checks are recorded.

### 9.3 Canonical Aurora source-to-subtree verification

The six pairs below were fetched again from canonical Aurora branch `fix/node-runtime-22.22.2` and ecosystem branch `fix/aurora-node-runtime-22.22.2`. Every pair has identical Git blob SHA:

| Canonical path | Canonical = embedded blob SHA |
|---|---|
| `modules/atc-aistudio/package.json` | `d976f658f3d4b86474edf413b35fe0255fbb04a0` |
| `modules/atc-aistudio/package-lock.json` | `1b169c6f35de3b906c1641eda85e1d6bf42787c3` |
| `.github/workflows/test-suite.yml` | `0cfb5d87b3a5ffa087f5f7154cca5cf85f52e30c` |
| `.github/workflows/code-quality.yml` | `9211ef9c79372e173229b29361d8a211fea1afc1` |
| `.github/workflows/markdownlint.yml` | `60e7772bb6df78c811e5966e2a92f57cc82da5cb` |
| `FILE_REGISTER.md` | `e21a11e946e4a21b0b6f57c0df368993a03b3a82` |

This establishes exact content equality for these six files only; it is not full Aurora integration verification.

### 9.4 PR #281 current-head Actions evidence

The PR head above was tested through merge ref `23283acd0756aadf92a2443b7bf4bb6ce863434b`, merging it into base `68dca501df7f76696535e074c04efe53d8b54c5a`.

| Gate | Run / job | Result and exact finding |
|---|---|---|
| ATC Test Suite | Run `48594000556` | PASS; includes scoped `a-townchain-python` Ruff and Aurora npm test/build |
| Repository Governance | Run `48594000750` | PASS |
| Security Assurance | Run `48594001032` | PASS |
| Rustdoc Debt | Run `48594000797`, job `149321395058` | FAIL; 5,927 against baseline 5,837 (+90). Regressions: Node +16, SDK +12, VM +3, Governance +9, standards SDK +6, wallet +5, Aurora localization +3, model +1, tokenizer +25, train +21. Baseline is not to be raised. |
| Ecosystem Integration | Run `48594000801`, job `149322581006` | FAIL; `cargo test -p atc-ecosystem-integration --all-targets`; Cargo: package ID does not match any workspace package. The separate Rust workspace check/test job in this run passed. |
| Blockchain Core Integration — Node | Run `48594000775`, job `149321395700` | FAIL; rustfmt cannot resolve `mod import`: `components/a-townchain/components/node/src/import.rs` does not exist in the checked-out subtree. |
| Blockchain Core Integration — Mining | Run `48594000775`, job `149321395135` | FAIL at Clippy after format/check/tests pass; `clippy::needless_bool` is denied in dependency `atc-algorithm`. |
| Blockchain Core Integration — VM | Run `48594000775`, job `149321395806` | FAIL at compile/check; unresolved `dekodiere_strom`, `HEAD_LEN`, `StromFehler`, `operandenbreite`; private `schreibe_op`; missing `code` and `offset` methods on `ArtifactError`. |
| Blockchain Core Integration — SDK | Run `48594000775`, job `149321395713` | PASS |
| Blockchain Core Integration — Governance | Run `48594000775`, job `149321395884` | PASS |
| Determinism — Python | Run `48594000603`, job `149321395778` | FAIL; wall-clock and random-module findings in Genesis/Chronicles and tooling paths. |
| Determinism — Rust | Run `48594000603`, job `149321395877` | FAIL; wall-clock finding at `tooling/atc-engineering/crates/atc-atclang/src/lib.rs:160`. |
| Determinism — ShivaCore / ATCLang | Run `48594000603`, jobs `149321395079` / `149321395784` | PASS |
| Determinism — Genesis Engine | Run `48594000603`, job `149321395677` | PASS |
| CodeQL | Run `48594000939` | IN_PROGRESS at query time |
| Release Readiness | Run `48594000940` | IN_PROGRESS at query time |

### 9.5 Ruff scope and historical evidence

The older broad validation run `48592734529`, job `149316843131`, is not current-head evidence. Its log shows much broader lint debt than the earlier 22-finding summary: one Genesis Engine path alone reports 183 Ruff findings; further findings occur across SDK, contracts, Chronicles and other Python projects. Rules include E701/E702, I001, F401, E401, E741 and BLE001. The current-head ATC Test Suite's narrower kernel-scoped Ruff job passed, but the broad all-project Python validation has not been demonstrated green on the current head. Do not represent the historical 22 count as a complete inventory.

### 9.6 Merge disposition and required remediation

- PR #69: SCR-0086 and Markdown Lint are fixed on the tested parent revision; current evidence-only head still needs exact-head Actions validation. No merge recommendation until that is recorded.
- PR #281: BLOCKED. The canonical dependencies #135 and #144 remain open and unmerged. Do not merge an ecosystem mirror as if those source PRs were accepted releases.
- Resolve the missing Node `import.rs` source synchronization against canonical source; do not fabricate a stub.
- Resolve mining Clippy at the canonical `atc-algorithm` source, then mirror the accepted source SHA.
- Resolve ATC-VM artifact API divergence against its canonical implementation; do not create a second artifact implementation in the umbrella.
- Review every determinism finding by execution path and inject deterministic clocks/RNG where required; no blanket allowlist.
- Repair the integration boundary using the actual canonical node/blockchain dependency graph; do not silently skip `atc-ecosystem-integration`.
- Remediate Rustdoc regressions at source; never increase the baseline to obtain a green gate.
- Re-run broad Ruff, Rustfmt, Clippy, determinism, integration, release readiness and all required checks after source fixes. Record the resulting exact source SHAs, run IDs, job IDs and outcomes.

No merge was performed. GitHub `mergeable=true` is metadata, not technical acceptance.


---

## 10. Follow-up canonical remediation checkpoint — 2026-12-10

### 10.1 Canonical PR #144: new source commit

A precise Clippy correction was committed on the canonical `a-townchain` PR #144 branch:

- Branch: `fix/canonical-rustfmt-39-files`
- New head: `e0c153fd4b9562097dc8437fd542a4f817524b10`
- File: `components/algorithm/src/poh.rs`
- Previous blob: `75a62238e2a3e4083caa6e420c2de3f215e28450`
- New blob: `9d1e9b19f4367335050ab33e74da9ad816e8f055`
- Root cause: `clippy::needless_bool` at line 80, proven by ecosystem run `48595004352`, job `149325057574`.
- Correction: return the negated terminal-slot predicate directly; this is logically equivalent and does not change consensus behavior.

No fresh workflow runs were returned for this new commit at query time. It is a committed correction, not yet CI-verified. PR #144 remains OPEN/DRAFT.

### 10.2 Canonical PR #144: other exact source validation blockers

Run `48593168532` failed in canonical package validation:
- Mining job `149318426275`: `cargo check --locked --manifest-path components/mining/Cargo.toml --all-targets` failed because Cargo would need to update the root `Cargo.lock`; the workflow passes `--locked`. The PR explicitly excludes lockfile changes, so its current acceptance command cannot pass until lockfile provenance is reconciled.
- Node job `149318426830`: source package validation failed; inspect its complete log before treating Node as accepted.
- The canonical branch does contain `components/node/src/import.rs` (blob `4a3c91193322c08c7d83bf8289035b8deb5c3209`) and `components/node/src/lib.rs` references `pub mod import`. The missing `import.rs` reported in the ecosystem mirror is a subtree synchronization omission, not a missing canonical source module.

### 10.3 Canonical PR #144: full Ruff and determinism debt

- Ruff run `48593169190`, job `149318428903`: **5,846 findings**, of which 2,343 are marked safe auto-fixable and 158 additional fixes require unsafe mode. Findings span multiple repository domains and include E701/E702, I001, F401, E741 and E731 among others. This is not a 22-finding problem and not limited to PR #135's changed test file. No blanket unsafe fix or CI scope reduction is permitted.
- Determinism run `48593168825`, job `149318437706`: **48 non-allowlisted Python findings**; two byte-identical test runs passed, but the source scan failed. Findings include Genesis Chronicles contracts/engine, Genesis franchise factory, ATC engineering scripts, standards tools, file register and ecosystem knowledge indexer.
- Markdown Lint run `48593169199`: FAIL.
- ATC Code Quality run `48593168658`: FAIL.
- SDK Build and Test run `48593168507`: PASS.
- Repository Governance run `48593168790`: PASS.
- CodeQL run `48593168544`: PASS.

PR #135 only removes one unused pytest import and fixes one import-block issue in `tools/atc-sc-validator/tests/test_contract_registry_gate.py`. It is not a complete Ruff remediation. PR #135 remains OPEN/DRAFT.

### 10.4 Latest PR #281 matrix at head `f71a693df31bced6bc6001cdbf4e750d6b5e19e4`

| Gate | Run / job | Result |
|---|---|---|
| ATC Test Suite | `48595004908` | PASS |
| Rustdoc Debt | `48595004346`, job `149325057417` | FAIL: 5,927 vs 5,837 (+90) |
| Ecosystem Integration | `48595004446`, job `149326901693` | IN_PROGRESS at query time; Rust workspace tests passed, integration contract job running and package-ID error reported |
| Determinism Python | `48595004401`, job `149325056307` | FAIL: 48 non-allowlisted source findings |
| Determinism Rust | `48595004401`, job `149325057049` | FAIL: five findings, including ATCLang `lib.rs:160`, ShivaCore rate-limit clock, maintenance clocks and Genesis tools clock |
| Blockchain VM | `48595004352`, job `149325057010` | FAIL: embedded `envelope.rs` references APIs missing from embedded `artifact.rs` |
| Blockchain Mining | `48595004352`, job `149325057574` | FAIL: canonical algorithm Clippy `needless_bool`; corrected in canonical PR #144 but not yet validated |
| Blockchain Node | `48595004352`, job `149325057985` | FAIL |
| Blockchain Governance / SDK | `48595004352`, jobs `149325057981` / `149325058014` | PASS |
| Repository Governance | `48595004358` | PASS |
| Security Assurance | `48595004499` | PASS |
| CodeQL / Release Readiness | `48595004433` / `48595004635` | IN_PROGRESS at query time |

### 10.5 Integration boundary: architectural disposition

The canonical root workspace deliberately excludes both `ecosystem/integration` and `modules/atc-blockchain/kernel` under FV-002. Inspection confirms:
- `modules/atc-blockchain/kernel/Cargo.toml` declares a library path at `src/blockchain.rs` and no dependencies.
- Its only visible source file is an incomplete monolithic module, not a complete canonical blockchain crate.
- `ecosystem/integration/Cargo.toml` depends on that incomplete kernel crate.
- `ecosystem/integration/src/lib.rs` expects legacy `atc_blockchain::Node`, mempool/state/consensus APIs and `atc_node::runtime::Runtime`.
- Canonical `components/node/src/lib.rs` exposes bootstrap, chain, config, consensus, DID, discovery, gossip, identity, import, mempool, peers, RPC and validator modules; it does not expose a `runtime` module, and `components/node/src/runtime.rs` does not exist.

Therefore this is not solved by adding `ecosystem/integration` to the root workspace, suppressing the failing Cargo command, or restoring the incomplete kernel crate. The demonstrator must be rebuilt to compose the actual canonical Node and SDK public interfaces, or a separately specified canonical runtime API must be implemented and accepted first. This architectural work remains BLOCKED pending a reviewed API contract; no speculative shim was added.

### 10.6 Synchronization and merge decision

- Do not synchronize the VM/Node/Mining subtree from a non-accepted canonical head.
- Do not sync the canonical `poh.rs` Clippy fix until fresh canonical PR #144 package tests and Clippy pass.
- Do not raise the Rustdoc baseline.
- Do not apply 158 unsafe Ruff fixes without file-by-file review and regression tests.
- Do not convert determinism findings to allowlist entries without call-path and semantic justification.
- PR #281 remains technically BLOCKED; PR #144 and #135 remain OPEN/DRAFT.
- No merge performed.
