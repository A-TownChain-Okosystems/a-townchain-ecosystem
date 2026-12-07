# G0 Fleet and CI Evidence Snapshot

**Audit:** KAI-WEAKNESS-2026-12-07  
**Observed:** 2026-12-07  
**Scope:** 33 organization repositories; exact `main` SHAs are in `REPO_INVENTORY_2026-12-07.yaml`.

## Repository visibility and lifecycle

The authenticated GitHub repository listing returned 33/33 organization repositories in one page. All report `default_branch=main`. Visibility: **32 public, 1 private** (`demo-repository`). Lifecycle: **26 active, 7 archived**. The seven archived repositories are `atc-wallet`, `atc-explorer`, `atc-indexer`, `atc-mining`, `atc-interop`, `atc-oracle`, and `atc-storage`.

This establishes what the linked GitHub integration can see in the organization listing. It does not prove that the organization has no other repositories outside the returned accessible set, nor that external secrets/tokens have complete private-repository coverage.

## Workflow evidence

Workflow-run lookup was performed for the recorded main SHA in each repository, using the `push` event filter. Results below are an observed run inventory, not a complete CI policy assessment. Zero returned runs means no matching push-event run was returned for that SHA; it does not prove that the repository has no workflows.

| Repository | Runs returned | Observed findings |
|---|---:|---|
| a-townchain-os | 1 | startup_failure |
| atclang | 3 | Governance success; one startup_failure |
| a-townchain-os-docs | 4 | Docs Gate, smoke test, governance and CodeQL success |
| atc-shivacore | 1 | startup_failure |
| a-townchain | 17 | Recent SDK Build/Test and governance runs include success |
| globus-os | 8 | System CI, Rust CI, ATC tests, CodeQL and RustSec success |
| aurora-ai | 10 | SDK Build/Test and governance success in returned runs |
| genesis-engine | 0 | No matching push run returned |
| atc-sdk | 5 | CodeQL, governance, SDK, RustSec and ATC tests success |
| atc-node | 9 | Successful determinism/test/security runs; startup_failure also present |
| atc-contracts | 5 | Markdown Lint failure; governance, determinism and tests success |
| atc-wallet (archived) | 11 | Governance success in returned runs |
| atc-explorer (archived) | 0 | No matching push run returned |
| atc-indexer (archived) | 3 | CodeQL, governance and ATC tests success |
| atc-mining (archived) | 0 | No matching push run returned |
| atc-interop (archived) | 0 | No matching push run returned |
| genesis-chronicles | 5 | Ruff, ATC Test Suite and code-quality failures |
| atc-oracle (archived) | 4 | ATC Test Suite failure; governance, RustSec and CodeQL success |
| atc-storage (archived) | 0 | No matching push run returned |
| atc-launchpad | 4 | CodeQL, governance and RustSec success |
| atc-marketplace | 4 | ATC Test Suite workflow failure; see classification below |
| atc-compute | 0 | No matching push run returned |
| atc-standards | 29 | Code quality, SDK, registry consistency and naming/governance successes |
| atc-vm | 10 | Governance success in returned runs |
| atc-algorithm | 5 | RustSec, governance, tests and CodeQL success |
| atc-zkp | 6 | ZKP quality, RustSec, determinism and tests success |
| .github | 1 | Code quality success |
| demo-repository (private) | 1 | startup_failure |
| atc-ide | 1 | startup_failure |
| genesis-franchise-factory | 5 | Governance, code quality, Ruff and GFF quality gates success |
| atc-engineering | 4 | Fleet Audit failure; Markdown lint, policy and engineering CI success |
| a-townchain-ecosystem | 13 | Ecosystem Integration, Release Readiness and Rustdoc Debt Ratchet failures among returned runs |
| atc-toolchain | 0 | No matching push run returned |

## Failure triage from workflow job logs

### Confirmed actionable findings

1. **a-townchain-ecosystem — Ecosystem Integration:** Cargo cannot resolve package ID `atc-ecosystem-integration`. The workflow references a package target that does not exist under that name in the workspace.
2. **a-townchain-ecosystem — repository-integrity:** required component directory `components/globus-os` is missing. This is a mirror/catalog assumption conflict: GlobusOS is its own repository, not a component directory in the ecosystem mirror. The gate must validate the canonical repository mapping rather than assume every repo is vendored under `components/`.
3. **a-townchain-ecosystem — rust-manifests:** `components/atc-interop/modules/atc-bridge/Cargo.toml` believes it belongs to the root Cargo workspace but is not declared as a workspace member or excluded. Fix the workspace boundary or explicitly exclude it according to ownership.
4. **a-townchain-ecosystem — python-projects:** Ruff reports 22 errors, 18 auto-fixable, including import ordering in Genesis Engine's `setup.py`. Do not mass-apply auto-fixes without reviewing the canonical source and mirror policy.
5. **a-townchain-ecosystem — javascript-projects:** the gate's npm ci attempt can fall back to npm install; the job ultimately fails because tests in components/a-townchain-os-docs fail (missing hardhat module and React tests execute without a DOM, producing document is not defined). The production build completes. Treat this as test dependency/environment configuration, not simply an npm lockfile failure.
6. **atc-marketplace — ATC Test Suite:** the pytest job log shows an automated evidence update attempting to push directly to protected `main`; GitHub rejects it with GH006 because changes must go through a PR. This is a workflow governance defect, not evidence that pytest assertions failed.
7. **atc-engineering — Fleet Audit:** artifact `fleet-audit-results.zip` was uploaded (artifact ID `13112276602`) with SHA-256 `f4cc798c08283514e7521d826e58fd08e30bf47a36d1c9d415081933ddc559d2`; job nevertheless concluded failure. Root failure step must be isolated before treating the artifact as complete or authoritative.

### Incomplete diagnostic evidence

- `atc-contracts` Markdown Lint job failed, but the retrieved log tail did not contain the lint diagnostic.
- `genesis-chronicles` Ruff job failed, but the retrieved log tail did not contain the lint diagnostic. Other test and code-quality workflows also failed.
- `atc-oracle` cargo-tests failed, but the retrieved log tail did not contain the compiler/test diagnostic.
- `a-townchain-ecosystem` Release Readiness failed in four jobs; the Javascript, repository-integrity, Rust-manifest and Python diagnostics above are available. Root causes for every step still require complete step logs.

## G0 controls not verified

- **Branch protection:** the available GitHub connector exposes branch-name search but no branch-protection/ruleset read operation. Do not infer protection state from CI or push failures alone. One workflow log proves `atc-marketplace/main` rejected a direct push at that time; it does not replace a full policy read.
- **Artifact coverage:** only the atc-engineering artifact above was identified in this pass. A complete artifact inventory, retention status and digest verification for all required workflows remain open.
- **Pagination/completeness:** the repository listing returned 33 in one page; the open-PR search previously returned a capped first 100 results and must not be reported as a complete PR count.
- **Private fleet:** `demo-repository` is the only private repository returned by the connected organization listing. Confirm independently that the linked integration has complete org installation scope and no private repositories are omitted.

## G0 disposition

**Main HEAD snapshot:** complete, 33/33.  
**Repository metadata snapshot:** 33/33 returned; 32 public, 1 private; 26 active, 7 archived.  
**CI evidence:** collected for 33 main SHAs; multiple missing runs, startup failures and workflow failures remain.  
**Branch protection / full artifact inventory / full PR pagination:** blocked or incomplete.  
**Overall G0:** **OPEN**. No repository is promoted to CI_VERIFIED, E2E_VERIFIED or VERIFIED by this snapshot.
