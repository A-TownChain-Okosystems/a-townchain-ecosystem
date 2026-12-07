# G0 CI Failure Deep Dive — 2026-12-07

**Audit:** KAI-WEAKNESS-2026-12-07  
**Scope:** Failure-job and step-log inspection for selected workflows on recorded repository main SHAs.  
**Change policy:** Evidence only. No implementation or main-branch changes.

## Executive disposition

The second-pass log review changes several initial classifications. Some workflows labelled as test failures are actually evidence-publication failures after tests passed. Other failures are genuine lint, workspace-boundary, repository-catalog, or integration-test problems. These categories must not be conflated.

G0 remains **OPEN**. This report does not promote any repository to CI_VERIFIED, E2E_VERIFIED, or VERIFIED.

## Corrected failure classification

| Repository / workflow | Observed failure | Correct classification |
|---|---|---|
| atc-engineering / Fleet Audit | Audit job exits 1 after reporting multiple repository FINDINGS; evidence ZIP uploads successfully | Fleet findings; not a failed audit runner |
| genesis-chronicles / ATC Test Suite | pytest: 8 passed; subsequent evidence commit/push rejected by GH006 | Evidence publication failure; tests passed |
| atc-marketplace / ATC Test Suite | pytest completes successfully; subsequent evidence commit/push rejected by GH006 | Evidence publication failure; tests passed |
| atc-oracle / ATC Test Suite | cargo test step succeeds; evidence commit/push rejected by GH006 | Evidence publication failure; historical run (2026-10-07) |
| atc-contracts / Markdown Lint | Shared .org-github-policy/AGENT_MANIFEST.md violates markdownlint rules | Shared policy-document defect or lint-scope defect |
| genesis-chronicles / Ruff | Four concrete Ruff findings in tests/test_contract_suite.py | Genuine lint failure |
| a-townchain-ecosystem / Ecosystem Integration | Cargo package ID atc-ecosystem-integration resolves to no package | Workflow/package-name or workspace-target mismatch |
| a-townchain-ecosystem / repository-integrity | Required components/globus-os path absent | Canonical-repository mapping defect in mirror integrity gate |
| a-townchain-ecosystem / rust-manifests | atc-launchpad and atc-interop/modules/atc-bridge manifests are treated as root-workspace members but are not declared | Cargo workspace boundary defect; determine intended ownership before editing manifests |
| a-townchain-ecosystem / python-projects | Ruff reports unused pytest import in tools/atc-sc-validator/tests/test_contract_registry_gate.py | Genuine, narrow lint failure |
| a-townchain-ecosystem / javascript-projects | components/a-townchain-os-docs npm tests fail: missing hardhat; React component tests run without DOM (document is not defined) | Test dependency/environment configuration defect; npm build completes |
| a-townchain-ecosystem / Blockchain Core Integration | cargo fmt fails across multiple component manifests; diagnostics include workspace-membership errors and formatting diffs | Mixed workspace-boundary and formatting debt; check/test/clippy stages are skipped after fmt failures |
| a-townchain-ecosystem / Knowledge Indexer | Generated index commit succeeds locally; push to protected main rejected with GH006 | Automation violates PR-only branch policy |
| a-townchain-ecosystem / ATC Test Suite | Aurora AI Studio Vitest fork workers fail to start for multiple test files | Test-runner process/pool failure; not an assertion failure |
| a-townchain-ecosystem / Determinism Gate | Python and Rust determinism jobs fail; ShivaCore, Genesis Engine and ATCLang checks pass | Partial determinism-gate failure; isolate diagnostics before remediation |
| a-townchain-ecosystem / Rustdoc Debt Ratchet | Ratchet job fails | Documentation debt gate remains open; detailed baseline delta still needs focused review |
| a-townchain-ecosystem / L1 Network E2E | Three Cargo E2E jobs fail during Cargo invocation; available log excerpts include manifest diagnostics | E2E is not verified; resolve workspace/manifest failures before interpreting runtime behavior |

## Evidence details and corrections

### 1. Evidence publication must not fail the test verdict

- genesis-chronicles, run 44054233728, job 133939323682: pytest reports 8 passed. The next step updates .atc/evidence/evidence.yaml, creates a commit, then git push to main is rejected with GH006: changes must be made through a pull request.
- atc-marketplace, run 47782337044, job 146504077881: pytest command completes successfully; the evidence publication step then receives the same GH006 rejection.
- atc-oracle, run 37650344553, job 112891736803: Cargo test step succeeds; the subsequent evidence publication step fails on protected-branch push. This is a historical run dated 2026-10-07, not a fresh 2026-12-07 execution.

**Required correction:** Replace direct evidence commits to main with a PR-based evidence publication flow, or publish evidence as a workflow artifact and let separately authorized PR automation submit it. Preserve test outcome independently from evidence-publication outcome. Never mark evidence as bound/verified until the PR is merged and the resulting commit SHA is observed.

### 2. Fleet Audit artifact is not current fleet verification

atc-engineering run 41376352693, job 125057376216, was executed on 2026-11-02. The audit job completed repository checks, emitted both PASS and FINDINGS results, and exited 1 because findings remained. It uploaded fleet-audit-results.zip (artifact ID 13112276602) with logged SHA-256:

f4cc798c08283514e7521d826e58fd08e30bf47a36d1c9d415081933ddc559d2

The listed audit SHAs for several repositories differ from the 2026-12-07 inventory SHAs. Therefore this artifact is historical evidence only, not a current fleet verification result. A later artifact-download attempt returned HTTP 404; the logged upload digest is not independently revalidated against downloaded bytes in this pass.

### 3. Shared Markdown policy contamination

atc-contracts run 44741931581, job 136307480961, runs markdownlint against all Markdown files while checking out .org-github-policy. Diagnostics explicitly point to .org-github-policy/AGENT_MANIFEST.md, including MD022, MD058, and MD056 findings (heading spacing, table spacing, and inconsistent table column counts).

**Required correction:** Decide whether policy checkout content is part of each consumer repository's lint scope. If not, exclude the policy checkout directory from the glob. If it is intentionally in scope, fix the shared policy file centrally. Do not edit the consumer repository's unrelated documentation to mask a shared-policy failure.

### 4. Genuine Ruff defects

genesis-chronicles run 44054234516, job 133939326685, reports four Ruff findings in tests/test_contract_suite.py:
- F841: unused local variables a and b (around lines 217–218)
- E741: ambiguous variable name l (around line 300)
- One additional Ruff finding in the same file is present in the full diagnostic output and must be retained when preparing the patch.

The ecosystem mirror's Python gate reports F401 for an unused pytest import in tools/atc-sc-validator/tests/test_contract_registry_gate.py.

These are candidate source fixes, but this audit PR does not modify implementation repositories. First confirm canonical source ownership and whether the mirrored copy is generated or independently maintained.

### 5. Ecosystem repository structural defects

- Integration job 146462765423: Cargo reports package ID specification atc-ecosystem-integration did not match any packages.
- Repository-integrity job 146462324093: reports MISSING components/globus-os. The integrity check assumes a vendored directory even though GlobusOS is a separately owned repository. Replace the path assumption with a canonical repo/ownership map.
- Rust-manifests job 146462324127: components/atc-launchpad and components/atc-interop/modules/atc-bridge are treated by Cargo as belonging to the root workspace without being declared. Do not blindly add them as members: verify whether each is a canonical component, a mirror, or an independently managed workspace first.
- Blockchain Core Integration job 146462324107: cargo fmt fails on multiple files in atc-node and on workspace handling for atc-launchpad and atc-interop bridge. Since format is the first gate, subsequent check/test/clippy steps are skipped for affected packages.

### 6. Aurora AI Studio test process

Ecosystem ATC Test Suite job 146462324781 reports Vitest fork workers failing to start for multiple Aurora AI Studio test files. The npm build completes, but the test command exits non-zero. This is evidence of a test-runner/process-pool problem; it does not establish that the tests' assertions or application logic are defective. Inspect Vitest pool configuration, worker limits, and runner resource constraints before changing application code.

## Prioritized remediation register

| Priority | Finding | Required action | Owner boundary |
|---|---|---|---|
| P0 | Direct push from test/evidence workflows | PR-based evidence publication; separate test and evidence statuses | Each affected repo + shared CI pattern |
| P0 | Ecosystem Cargo package target mismatch | Reconcile workflow target with actual package/workspace manifest | a-townchain-ecosystem |
| P1 | Canonical repo integrity assumes components/globus-os | Validate canonical repository mapping, not vendored path | a-townchain-ecosystem |
| P1 | Cargo workspace membership ambiguity | Establish manifest ownership; then add member or exclude explicitly | a-townchain-ecosystem |
| P1 | L1 E2E and integration jobs blocked by Cargo failures | Resolve manifest and package-target issues, then rerun E2E | a-townchain-ecosystem |
| P1 | Aurora Vitest workers fail to start | Diagnose worker pool/resource limits and test environment | aurora-ai source + ecosystem mirror policy |
| P1 | Fleet Audit evidence is stale | Rerun against current 33 recorded main SHAs and retain artifact + digest | atc-engineering |
| P2 | Shared markdown policy lint failures | Fix central policy document or narrow lint scope | .github / policy owner |
| P2 | Ruff defects | Fix after canonical-source check; add targeted tests | genesis-chronicles / ecosystem tools |
| P2 | Rustdoc debt ratchet | Capture exact baseline delta and assign doc debt | a-townchain-ecosystem |

## Acceptance gates

1. Evidence updater creates or updates a PR and never attempts a direct protected-branch push.
2. Test verdict remains PASS when tests pass even if evidence publication fails; publication has its own explicit status.
3. Ecosystem catalog integrity checks use the authoritative 33-repository map and canonical ownership paths.
4. Every Cargo manifest is either a declared workspace member, explicitly excluded, or an independently rooted workspace with documented ownership.
5. The ecosystem package selector resolves to exactly one real package or is replaced by a manifest-path invocation.
6. L1 E2E is rerun only after compilation and workspace gates pass; runtime failures are then triaged separately.
7. Fleet Audit is rerun against current full main SHAs; artifacts are retained and downloaded for independent digest verification.
8. No implementation status is upgraded based solely on a successful workflow or a stale artifact.

## Status

**G0: OPEN.** This deep dive corrects failure attribution and adds actionable remediation targets. No source code was changed, no workflow was rerun, no PR was merged, and no main branch was modified.
