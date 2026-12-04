# KECS-001 — Acceptance Test Matrix

**Status:** PROPOSAL / NON-NORMATIVE  
**Version:** 0.1.0  
**Authority:** `atc-standards` for normative requirements; component repositories for executable tests; `a-townchain-ecosystem` for aggregation.

## 1. Matrix rules

- Every row is a proposed acceptance scenario, not evidence that the test exists or has passed.
- Test owners MUST map each row to authoritative requirement IDs, test paths and current executable workflows before it can become a release gate.
- Use `NOT_ASSESSED` until a fresh exact-SHA run exists. Never infer PASS from source presence or historical reports.
- A test is accepted only when the environment, command, expected result, actual result, source SHA, run/job/step, logs and retained artifact digest are recorded.
- 100% means all *applicable mandatory acceptance scenarios* pass. It does not mean 100% line coverage.
- Each critical integration edge requires normal, negative/security and recovery scenarios.

## 2. Universal controls

| Test ID | Requirement | Scenario / method | Expected result | Gate |
|---|---|---|---|---|
| KAI-T-001 | KAI-001 | Enumerate governed repositories from authoritative registry and compare GitHub visibility/archive/default branch | No unexplained missing/extra repository; drift recorded | P0 |
| KAI-T-002 | KAI-002/003 | Reconcile architecture, catalog, package/module and source-language census | Every production surface mapped or explicitly excluded | P0 |
| KAI-T-003 | KAI-004/005 | Compare ownership registry, canonical paths and duplicate implementation candidates | Exactly one canonical owner per capability | P0 |
| KAI-T-004 | KAI-006/007 | Trace normative requirement → implementation → test → release evidence | 100% applicable MUST requirements traceable | P0 |
| KAI-T-005 | KAI-008/009/010 | Validate API/ABI/schema versions and dependency graph | No unknown critical contract/dependency edge | P0 |
| KAI-T-006 | KAI-011 | Run security workflow and triage current findings | No open Critical; High handled by approved exception or fix | P0 |
| KAI-T-007 | KAI-012 | Validate required documentation against current source/contract | No material stale/missing required documentation | P1 |
| KAI-T-008 | KAI-013 | Clean/reproducible build in pinned environment | Reproducible result and artifact digest | P0 |
| KAI-T-009 | KAI-014 | Run mandatory unit/integration/system/regression/security tests | All applicable mandatory tests pass | P0 |
| KAI-T-010 | KAI-015 | Run declared cross-repository E2E edges | All critical edges pass all required scenarios | P0 |
| KAI-T-011 | KAI-016 | Exercise release, rollback, backup/restore and interrupted update | Recovery meets approved data-integrity objectives | P1 |

## 3. Domain test profiles

| Test ID | Domain | Scenario / method | Expected result |
|---|---|---|---|
| SHIVA-T-001 | ShivaCore | Repeated boot across declared QEMU CPU/firmware matrix | All supported profiles boot; unsupported profiles fail explicitly |
| SHIVA-T-002 | ShivaCore | SMP/AP startup and scheduler stress | All configured CPUs online; no lost tasks or unexplained deadlock |
| SHIVA-T-003 | ShivaCore | Memory/page permission and invalid mapping tests | Invalid access rejected; isolation invariant preserved |
| SHIVA-T-004 | ShivaCore | IPC/capability grant, deny and revoke tests | Only authorized operations succeed; revocation takes effect |
| SHIVA-T-005 | ShivaCore | Syscall ABI compatibility and malformed arguments | Version contract enforced; errors deterministic |
| SHIVA-T-006 | ShivaCore | Interrupt/exception and fault injection | Defined recovery or safe halt; no silent corruption |
| SHIVA-T-007 | ShivaCore | Soak under declared workload | Approved stability profile passes |
| GOS-T-001 | GlobusOS | Boot image to login on QEMU and declared physical HCL | Login reached; environment and hardware recorded |
| GOS-T-002 | GlobusOS | ELF positive/negative corpus | Valid contract-compliant ELF loads; malformed/overlapping/permission-invalid ELF rejected |
| GOS-T-003 | GlobusOS | Filesystem CRUD and reboot persistence | Data survives reboot and integrity checks |
| GOS-T-004 | GlobusOS | NVMe/USB device discovery and fault injection | Supported devices initialize; errors/reset/hotplug handled |
| GOS-T-005 | GlobusOS | Network protocol and socket conformance | Declared protocols pass positive/negative cases |
| GOS-T-006 | GlobusOS | Secure Boot/TPM signature and attestation tests | Invalid signatures rejected; trust chain verifiable |
| GOS-T-007 | GlobusOS | Interrupted update, rollback and restore | Bootable known-good state and data integrity preserved |
| ATC-T-001 | A-TownChain | Rebuild genesis from normative configuration | Identical genesis/block/state commitments |
| ATC-T-002 | A-TownChain | Transaction Golden Vectors across wallet/SDK/node | Byte-for-byte agreement and invalid-vector rejection |
| ATC-T-003 | A-TownChain | Signature, nonce, replay and fee boundary tests | Invalid/replayed/underfunded transactions rejected |
| ATC-T-004 | A-TownChain | Multi-validator consensus and adversarial voting | Safety/liveness properties meet normative assumptions |
| ATC-T-005 | A-TownChain | VM execution through active node transaction path | Canonical VM is invoked; state transition is reproducible |
| ATC-T-006 | A-TownChain | Commit ordering, State Root and durable restart | Only finalized state becomes canonical and persists |
| ATC-T-007 | A-TownChain | RPC submit → inclusion → receipt → balance roundtrip | End-to-end result matches committed ledger state |
| ATC-T-008 | A-TownChain | Validator lifecycle/reward/slashing/economic boundaries | All normative economic invariants hold |
| ATC-T-009 | A-TownChain | Reorg/fork/restart and multi-node soak | Recovery/finality rules respected; no unexplained state divergence |
| VM-T-001 | ATC-VM | Bytecode parser/verifier valid and malformed corpus | Canonical format accepted; invalid format rejected |
| VM-T-002 | ATC-VM | Opcode, stack, memory, storage and gas boundary tests | Normative limits enforced; deterministic errors |
| VM-T-003 | ATC-VM | Cross-platform deterministic execution vectors | Identical input/context yields identical result/commitment |
| VM-T-004 | ATC-VM | Fuzz/property/differential execution | No panic/undefined behavior; mismatches triaged |
| LANG-T-001 | ATCLang | Lexer/parser/type-check positive and negative corpus | Syntax/semantic rules and diagnostics conform |
| LANG-T-002 | ATCLang | Reproducible compilation and artifact verification | Same source/toolchain produces canonical artifact |
| LANG-T-003 | ATCLang | Source → artifact → canonical VM execution | End-to-end semantics match expected vectors |
| AUR-T-001 | Aurora | Model/tokenizer/config digest and signature validation | Tampering or untrusted provenance rejected |
| AUR-T-002 | Aurora | Inference/evaluation benchmark under pinned environment | Quality/performance thresholds declared by owner met |
| AUR-T-003 | Aurora | Checkpoint save/load and interrupted training recovery | Checkpoint integrity and reproducibility maintained |
| AUR-T-004 | Aurora | Memory provenance, retention and deletion lifecycle | Ownership, retention and deletion claims evidenced |
| AUR-T-005 | Aurora | Tool side-effect authorization, denial and revocation | Unauthorized action cannot execute |
| AUR-T-006 | Aurora | Resource exhaustion and runtime isolation | Quotas enforced; host/system remains protected |
| GEN-T-001 | Genesis | Engine startup, scene load/save and deterministic simulation corpus | Declared runtime contracts pass |
| GEN-T-002 | Genesis | Rendering/input/audio/physics tests on supported profiles | Feature-specific outputs meet declared acceptance limits |
| GEN-T-003 | Genesis | Asset import/provenance and malformed asset tests | Valid assets load; malformed/untrusted assets rejected |
| GEN-T-004 | Genesis | Aurora service unavailable/unauthorized scenarios | Core engine behavior follows documented offline/failure contract |
| GEN-T-005 | Genesis | Multiplayer synchronization/security tests where applicable | State and authorization invariants hold |
| WEB3-T-001 | Wallet | Key lifecycle/recovery and signature Golden Vectors | Canonical signing/verification agreement |
| WEB3-T-002 | SDK/RPC | Submit/status/receipt/balance/error mapping | SDK results reconcile with node state |
| WEB3-T-003 | Contracts | Compile/deploy/execute/event/rollback lifecycle | Canonical VM and L1 semantics preserved |
| WEB3-T-004 | NFTs | Mint/transfer/ownership/metadata integrity | Ownership and metadata invariants hold |
| WEB3-T-005 | Explorer/indexer | Reconcile indexed views against canonical finalized state | Read models converge; never become state authority |

## 4. Cross-system E2E matrix

| Edge ID | Producer → Consumer | Normal case | Negative/security case | Recovery case |
|---|---|---|---|---|
| INT-001 | ShivaCore → GlobusOS | Service uses syscall/IPC contract | Unauthorized capability/IPC denied | Service restart after kernel-reported fault |
| INT-002 | GlobusOS → Node | Node starts with declared storage/network services | Missing dependency/invalid config fails closed | Restart/recover node service |
| INT-003 | L1 → ATC-VM | Valid transaction executes | Invalid bytecode/context rejected | Failed execution leaves no partial committed state |
| INT-004 | ATCLang → ATC-VM | Compiler artifact executes | Tampered/incompatible artifact rejected | Recompile with pinned compatible toolchain |
| INT-005 | Wallet/SDK → RPC | Signed transaction submitted and receipt returned | Invalid signature/replay/unauthorized call rejected | Retry/idempotency and status reconciliation |
| INT-006 | RPC → Ledger/State | Committed balance/nonce/State Root reconcile | Invalid state transition rejected | Node restart restores canonical committed state |
| INT-007 | Consensus → Finality → Storage | Valid block finalized and persisted | Invalid/insufficient quorum rejected | Crash/restart preserves finality and state |
| INT-008 | Aurora → GlobusOS | Authorized scoped service call | Expired/revoked capability denied | Runtime reconnects without privilege escalation |
| INT-009 | Aurora → Genesis | Authorized engine command validated | Malformed/unauthorized side effect denied | Engine recovers from AI service loss |
| INT-010 | Contracts/NFT → VM/L1 | Deploy, execute, transfer and query | Unauthorized transfer/replay rejected | Failed transaction rolls back atomically |
| INT-011 | Standards → CI | Normative conformance check runs | Deliberate invalid fixture fails gate | Corrected contract passes without gate weakening |
| INT-012 | Deployment → Recovery | Install/update succeeds | Corrupt/tampered package rejected | Interrupted update rolls back to known-good image |

## 5. Performance, security and reliability measurements

These are measurement obligations, not universal numeric targets.

| ID | Measurement | Required report fields |
|---|---|---|
| PERF-T-001 | Boot-to-login | Hardware/profile, cold/warm, p50/p95, timeout |
| PERF-T-002 | API/RPC latency | Workload, concurrency, p50/p95/p99, error rate |
| PERF-T-003 | CPU/RAM | Workload, peak/steady-state, limits |
| PERF-T-004 | Storage | Device, read/write throughput, IOPS, durability |
| PERF-T-005 | Network | Link/profile, throughput, packet loss, latency |
| PERF-T-006 | Blockchain | TPS, block interval, finality latency, validator count |
| PERF-T-007 | AI | Model/runtime, tokens/sec, TTFT, memory, batch size |
| PERF-T-008 | Rendering/simulation | Hardware, resolution, FPS, frame-time percentiles |
| SEC-T-001 | Threat model | Assets, trust boundaries, threats, mitigations, residual risk |
| SEC-T-002 | Supply chain | SBOM, dependency scan, provenance and artifact digest |
| SEC-T-003 | Penetration/fuzz | Scope, version/SHA, corpus, findings and retest |
| REL-T-001 | Component soak | Workload, duration, resource trend, failure count |
| REL-T-002 | Testnet soak | Node/validator topology, duration, divergence/finality/restart |
| REL-T-003 | Power-loss/fault injection | Injection point, data integrity, recovery result |
| REL-T-004 | Backup/restore | RPO/RTO target, restored data verification, artifact identity |

## 6. Evidence record template

Each executed test MUST produce a record with:

```yaml
test_id: KAI-T-000
requirement_ids: []
repository: owner/repository
branch: main
commit_sha: "<full-40-character-sha>"
path_or_test_target: "<path::test>"
environment:
  os: ""
  architecture: ""
  hardware_or_runner: ""
  toolchain: ""
command: ""
workflow_run_id: null
job: null
step: null
exit_code: null
result: NOT_ASSESSED
log_url: null
artifact_url: null
artifact_sha256: null
reviewer: null
verified_at: null
residual_ids: []
notes: ""
```

Allowed result values: `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `NOT_ASSESSED`, `EXCLUDED`. An `EXCLUDED` result requires an approved applicability decision and is never counted as PASS.
