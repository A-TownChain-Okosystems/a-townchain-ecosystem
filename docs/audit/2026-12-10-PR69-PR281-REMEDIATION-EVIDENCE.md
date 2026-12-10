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
