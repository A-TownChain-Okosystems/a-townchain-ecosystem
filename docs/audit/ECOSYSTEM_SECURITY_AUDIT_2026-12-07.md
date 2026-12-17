# KAI / A-TownChain Ecosystem Weakness Audit — Initial Live Triage

**Audit ID:** KAI-WEAKNESS-2026-12-07  
**Observed:** 2026-12-07  
**Repository:** a-townchain-ecosystem  
**Status:** INITIAL TRIAGE — G0 MAIN-HEAD SNAPSHOT COMPLETE; NOT A COMPLETE SECURITY AUDIT  
**Change policy:** Audit branch only; no implementation changes, no merge, no main-branch mutation.

## 1. Executive result

The organization inventory returned **33 repositories: 26 active and 7 archived**. GitHub issue search returned **13 open P0 issues and 10 open P1 issues**. The open-PR search returned its first 100 results; this is a result cap, not a verified total.

The initial pass identifies concrete, evidence-backed blockers:

1. Transaction-signature contract contradiction: frozen ATC-STD-600 v1.3.0 §5.2 explicitly specifies Ed25519; open P0 issues request a governed TX/Account secp256k1 contract.
2. ShivaCore ownership mismatch: the ecosystem README identifies globus-os as the canonical kernel implementation, while ARCHITECTURE.md still lists atc-shivacore as a primary L0 repository.
3. VM role ambiguity: the standards registry separates `vm_specification` (`atc-vm`) from `vm_runtime` (`a-townchain/components/vm`), while architecture/legacy README references do not consistently label those distinct roles.
4. Consensus role ambiguity: `consensus_algorithm` (`atc-algorithm`) and `consensus` (`a-townchain/components/algorithm`) require the specification/governance versus implementation distinction already tracked by `atc-standards` SCR-0131.
5. Archived wallet remains in architecture mapping although the standards registry identifies `a-townchain/components/wallet` as its migration successor; legacy documentation still needs correction.
6. L1 deterministic runtime, multi-node consensus, persistence and restart recovery remain open verification work.
7. TCB completion, evidence retrieval completeness, org-wide component census and CI-first gates remain open P0 work.

These are audit findings, not claims that the entire implementation is defective. Each must be closed with exact-source and test evidence.

## 2. Scope and method

Live GitHub queries covered the organization's repository inventory, open P0/P1 issue searches, open PR search, selected default-branch files, branch-name resolution and authoritative main-ref comparison for all 33 repositories.

Selected file evidence:
- a-townchain-ecosystem/README.md blob: 85eff5532d5baec29b0b08c24eab24045fc21636
- a-townchain-ecosystem/ARCHITECTURE.md blob: ea3a93cdb6f66eb33caf8fd7715e184fd524b27e
- atc-shivacore/README.md blob: 61bef10493254d9c851f6d2afee33ab701b217fa
- atc-standards/standards/os/ATC-STD-600.md blob: 7f08b2f1a9047f8843fb977ca8bdf48b9438439d

**G0 result:** All 33 repositories' `main` refs were resolved using GitHub compare with `base=main` and `head=main`. Each response returned `status=identical` and matching full base/head commit SHA. Those SHAs are recorded as `main_head_sha` in REPO_INVENTORY_2026-12-07.yaml. This is a point-in-time main-ref snapshot only. Visibility/private-fleet completeness, branch protection, workflow runs, artifacts, source-level symbols and cross-repository tests remain open. No repository is marked CI_VERIFIED, E2E_VERIFIED or VERIFIED by this audit.

## 3. P0/P1 issue baseline

### Open P0 — 13 results

- globus-os#45 — ShivaCore TCB completion (architecture delta, VMM, build, hardware, evidence)
- atc-standards#53 — frozen ATC-STD-600 transaction-signature reconciliation
- a-townchain#117 — SCR-0146 workflow permission scope
- atc-engineering#31 — CI-First Engineering Gate
- atc-engineering#13 — organization-wide function/component census
- globus-os#63 — fail-closed GitHub API retrieval
- atc-engineering#12 — machine-readable PR comments and remediation loop
- atc-engineering#10 — red-gate triage and fail-closed auto-remediation
- atc-algorithm#3 — dependency graph owner action
- a-townchain-ecosystem#87 — missing protocols, runtimes and standard library
- a-townchain#31 — canonical crypto contract reconciliation
- atc-engineering#2 — fleet audit token/private repository coverage
- atc-launchpad#3 — dependency graph owner action

### Open P1 — 10 results

- aurora-ai#35 — isolated runtime and policy-bound tool execution
- a-townchain#70 — deterministic runtime, persistence and multi-node consensus
- globus-os#57 — userspace boot, service manager, storage, networking and recovery
- atclang#12 — reference VM security and Rust production boundary
- atclang#9 — fail-closed Python reference VM crypto/auth/network stubs
- globus-os#20 — LKM dependency ordering and fail-closed imports
- globus-os#19 — LKM export builder import/export correctness
- globus-os#18 — deterministic owned dependency graph API
- a-townchain#20 — evidence binding and ZKP placeholder boundary
- atc-vm#8 — enforced gas metering and canonical bytecode verification

Issue state and labels must be refreshed before remediation because they can change after this observation.

## 4. Security and architecture assessment

### 4.1 Cryptographic contract

ATC-STD-600 v1.3.0 is marked approved/frozen and §5.2 explicitly defines Ed25519. The open P0 reconciliation requests a separate secp256k1 TX/Account contract while retaining Ed25519 for other identity domains. Do not silently rewrite the frozen standard or change wallet/SDK implementations before a governed contract, key-domain separation, serialization and positive/negative vectors are ratified.

### 4.2 Kernel ownership

The ecosystem README and atc-shivacore README state that the active kernel source is globus-os/modules/atc-shivacore/kernel. ARCHITECTURE.md still lists atc-shivacore as a primary L0 repository. This is a normative ownership/documentation conflict. Correct the architecture and registry only after validating the standards registry and all actual source paths.

### 4.3 VM and algorithm ownership

The standards registry already distinguishes VM specification (`atc-vm`) from VM runtime (`a-townchain/components/vm`). The consensus capability pair remains semantically ambiguous: `consensus_algorithm` points to `atc-algorithm`, while `consensus` identifies the monorepo implementation path. Existing `atc-standards` SCR-0131 explicitly tracks this as a specification/governance-versus-implementation clarification requiring owner decision and §9 approval. Architecture tables and legacy READMEs must label these roles rather than flatten them into one canonical-repository claim. Do not archive repositories, change standards, or migrate code as part of this audit.

### 4.4 Blockchain runtime

The ecosystem README explicitly describes the transaction-to-finality-to-persistence-to-restart path as an integration contract, not proof of verification. Open P1 a-townchain#70 reinforces that deterministic runtime, persistence and multi-node consensus evidence remain required.

### 4.5 Aurora, OS and VM security

Open P1 issues identify specific outstanding boundaries: Aurora's isolated inference and policy-bound tools; GlobusOS user-space and recovery; ATCLang Python reference stubs; LKM dependency/import/export correctness; ATC-VM gas enforcement and canonical bytecode verification. Treat all placeholders and reference-only code as non-production until proven otherwise.

### 4.6 Audit pipeline integrity

Open P0 issues identify incomplete evidence retrieval, private fleet token coverage, missing component census, and CI-first gate enforcement. The audit pipeline itself must fail closed: inaccessible repositories, truncated pagination, empty responses and missing artifacts must be explicit blockers, never interpreted as clean results.

## 5. Immediate remediation order

1. **G0 — Evidence integrity:** MAIN HEAD snapshot complete for 33/33; remaining G0 sub-gates are visibility/private-fleet coverage, branch protection, latest workflow status, artifact digests and complete pagination.
2. **G1 — SSOT ratification:** resolve ShivaCore, VM, algorithm and wallet ownership conflicts across README, ARCHITECTURE, standards registry and source repositories.
3. **G2 — Cryptographic contract:** ratify TX/Account, Identity and Consensus signing domains; define canonical serialization and conformance vectors.
4. **G3 — L1 protocol:** verify deterministic execution, state-root binding, signed validator votes, finality, durable commit and restart recovery.
5. **G4 — TCB/OS:** complete ShivaCore VMM and isolation evidence; verify boot, userspace, drivers, storage, network and recovery.
6. **G5 — Runtime security:** close Aurora tool authorization, ATCLang fail-closed stubs, VM gas and bytecode verification, LKM dependency correctness.
7. **G6 — Fleet governance:** complete component census, dependency graph, CI evidence pipeline and remediation controls.

## 6. Acceptance rules

A finding is not closed by a documentation statement alone. Closure requires:
- canonical repository and full source commit SHA;
- exact path/symbol and blob SHA for changed implementation;
- normative standard/ADR reference;
- relevant tests and negative tests;
- GitHub Actions run/job/step/log tied to the exact SHA;
- artifact digest where applicable;
- cross-repository conformance evidence for shared contracts;
- explicit residual risk and reviewer/owner approval.

Status vocabulary: OPEN, IN_PROGRESS, IMPLEMENTED, TESTED, CI_VERIFIED, E2E_VERIFIED, VERIFIED, RESIDUAL, BLOCKED, EXCLUDED. CI_VERIFIED does not imply E2E_VERIFIED or VERIFIED.

## 7. Files in this audit set

- WEAKNESS_REGISTER.yaml — issue-backed weakness register.
- SSOT_CONFLICT_REGISTER.yaml — explicit source-of-truth conflicts.
- REPO_INVENTORY_2026-12-07.yaml — 33-repository inventory and candidate commit references.
- REMEDIATION_ROADMAP.md — ordered closure plan.

**Conclusion:** The organization remains in Pre-Alpha for release decision purposes. The current evidence is sufficient to block production-readiness claims, but insufficient to certify the absence of further vulnerabilities. This report is an initial triage and must be extended by exact-HEAD, code, dependency, workflow and artifact audits.
