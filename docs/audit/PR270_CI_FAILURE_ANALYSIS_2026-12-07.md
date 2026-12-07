# PR #270 CI Failure Analysis — 2026-12-07

**Repository:** A-TownChain-Okosystems/a-townchain-ecosystem  
**PR:** #270 — draft, not merged  
**PR head:** 1daae2564d7ea7da18ceddf0adb400c242aeba2f  
**PR base:** 19e1f4a7660bec84a97416258b96d3e85b0c49b8  
**Workflow checkout:** synthetic merge commit 7d34e53efa37c6463cbf32b655609a01a9aa5047  
**Policy:** diagnostics only; no implementation changes.

## Check snapshot

At the observed check-runs API read, 34 checks were present:
- 4 completed successfully
- 5 completed with failure
- 8 in progress
- 13 queued
- 4 statuses were subsequently represented by the API in a non-terminal state; do not infer completion from this snapshot.

The audit job itself passed. This does not establish G0 closure.

## Confirmed failure causes

### 1. Python lint gate — job 146628614325

The gate reports **22 Ruff errors**, of which 18 are auto-fixable. Findings span multiple embedded Python projects, not a single package.

Confirmed diagnostics include:
- Genesis Franchise Factory: E701/E702 one-line statements in `components/a-townchain/ai/genesis-engine/franchise_factory/gff/workflows.py`.
- Genesis Engine ECS: unused `dataclasses.field` import in `engine/core/ecs.py`.
- Genesis Engine tests: multiple imports on one line, import-order violations, unused `Sprite` import.
- ATC CLI REPL: combined imports, unused `sys` and `time`, one-line statements, ambiguous variable `l`, and broad `except Exception` handlers.
- Genesis Chronicles: two E741 ambiguous variable names and two F841 unused local variables in `tests/test_contract_suite.py`.

**Classification:** genuine lint debt across several embedded projects. Do not apply a blanket `ruff --fix` to the whole ecosystem mirror: first establish canonical ownership and whether each path is maintained source or a generated/subtree mirror.

### 2. Python contract gate — job 146628615109

The targeted `ruff check tools specs` fails on one F401: unused `pytest` import in `tools/atc-sc-validator/tests/test_contract_registry_gate.py`.

**Classification:** narrow lint defect. Removal is a candidate one-line fix, but canonical ownership and source/mirror status must be checked first.

### 3. Rust governance component — job 146628614688

The component workflow fails at formatting verification. The log shows `rustfmt` diffs in governance sources, including treasury and voting code. The failure is formatting-only in the captured diagnostics; it is not evidence of failed Rust tests or a compiler defect.

**Classification:** formatting debt in the ecosystem checkout. Do not change semantics to satisfy this gate.

### 4. ATC-VM Rust component — job 146628614237

The VM component workflow fails at formatting verification. The diagnostics show formatting diffs in:
- `components/a-townchain/components/vm/src/main.rs`
- `components/a-townchain/components/vm/tests/exec_chain_e2e.rs`
- Additional VM test source sections.

The observed differences are rustfmt layout changes (expanded match/if blocks and multiline assertions). The log does not show a VM assertion failure or compiler error.

**Classification:** formatting debt only, based on the captured failure output. The canonical VM source must be verified before applying any formatting patch; the ecosystem mirror must not become a second source of truth.

### 5. Determinism gate — job 146628614245

The Rust determinism checker reports five non-allowlisted clock-source findings:
- `kernel/atc-shivacore/modules/atc-security/src/rate_limit.rs:22` — monotonic clock
- `tooling/atc-engineering/crates/atc-maintenance/src/repair.rs:156` — wall clock
- `tooling/atc-engineering/crates/atc-maintenance/src/engineering.rs:347` — wall clock
- `tooling/atc-engineering/crates/atc-atclang/src/lib.rs:160` — wall clock
- `ai/genesis-engine/modules/atc-genesis-tools/src/lib.rs:20` — monotonic clock

The same run confirms two repeated test executions produced byte-identical evidence. The gate fails only because the source scan found five clock references.

**Critical distinction:** clock APIs are not automatically protocol nondeterminism. Rate limiting, maintenance operations, diagnostics, and build/tooling metadata may legitimately use clocks outside consensus execution. The checker must distinguish consensus/VM/state-transition code from host-side operational code. Do not remove clock usage or blanket-allowlist paths without tracing call graphs and the deterministic execution boundary.

### 6. Other completed failures

The check snapshot also shows failures in:
- `a-townchain-python` — detailed above.
- `python-projects` — detailed above.
- `rust-components (atc-governance)` — formatting.
- `a-townchain-rust` — determinism scanner.
- `rust-components (a-townchain-vm)` — formatting.

The Rust workspace check, Miri configured-target check, ShivaCore tests, and audit job were successful at the time of the snapshot. Their success is limited to the configured scope and this PR merge commit.

## Corrective design decisions

1. **Canonical-source gate:** before any lint/format fix, resolve each flagged path to its authoritative repository and exact current HEAD. Treat subtree copies as mirrors unless the ownership registry says otherwise.
2. **Formatting gate:** run rustfmt check only against canonical Rust workspaces or ensure mirrors are generated/synchronized from the canonical source. Formatting must not silently mutate mirrored code independently.
3. **Python lint gate:** scope Ruff to maintained project roots and pin each root's configuration; avoid a single broad root-level scan that mixes canonical, generated, vendored, and archived code.
4. **Determinism gate:** classify each clock call by execution domain. Protocol consensus, VM deterministic execution, state transition, and reproducible artifact generation must be clock-independent unless time is an explicit deterministic input. Host operations such as rate limiting or maintenance scheduling may use clocks, but must be excluded from consensus-critical call paths and explicitly justified.
5. **Evidence:** retain full logs and rerun checks after changes. CI success alone does not promote implementation status to E2E_VERIFIED or VERIFIED.

## Status

**PR #270 remains draft and unmerged. G0 remains OPEN.** No source files, workflow definitions, or canonical repositories were changed by this analysis.
