# KAI Weakness Audit — Remediation Roadmap

**Audit:** KAI-WEAKNESS-2026-12-07  
**Status:** Proposed execution order; no implementation changes authorized by this document.

| Gate | Work package | Blocking evidence | Exit criterion |
|---|---|---|---|
| G0 | 33-repository evidence integrity | Exact refs/heads/main SHA, visibility, archive status, complete pagination, private fleet coverage | All 33 repositories accounted for; inaccessible or partial results explicitly blocked |
| G1 | SSOT ownership reconciliation | ShivaCore, ATC-VM, ATC-Algorithm, wallet ownership | One ratified implementation SSOT per domain; README, architecture, registry and build ownership agree |
| G2 | Cryptographic contract | ATC-STD-600 §5.2 vs P0 #53/#31 | Separate TX/Account, Identity and Consensus contracts; deterministic vectors; governed standard lifecycle |
| G3 | L1 deterministic protocol | P1 a-townchain#70 and ecosystem L1 integration contract | Multi-node deterministic state transition, state-root binding, signed votes, finality, durable persistence and restart recovery |
| G4 | ShivaCore / GlobusOS TCB | P0 globus-os#45; P1 #57 | VMM/isolation and hardware test evidence; boot-to-userspace; storage/network/recovery tests |
| G5 | Aurora / ATCLang / ATC-VM security | Aurora #35; ATCLang #9/#12; VM #8; GlobusOS #18–#20 | Fail-closed tools/stubs, enforced gas, canonical bytecode, deterministic LKM dependency and import/export validation |
| G6 | Fleet governance and CI | Engineering #2/#10/#12/#13/#31; ecosystem #87 | Complete census/dependency graph; fail-closed evidence pipeline; least-privilege automation; traceable remediation |

## Execution constraints

1. Audit and evidence collection precede implementation.
2. No mass edits, repository archival, branch protection changes, secret/token handling or merge during the audit phase.
3. All fixes must be made in the canonical source repository, not the ecosystem mirror.
4. Standards changes must use the governed standards lifecycle.
5. A green component CI run is not an ecosystem E2E proof.
6. Do not close an issue until its acceptance evidence is attached and reviewed.
7. Do not claim VERIFIED without exact source SHA, workflow evidence, artifact digests and required cross-component tests.

## First execution task

Resolve G0. For every repository, capture refs/heads/main's full SHA using an authoritative ref/commit endpoint; record fetch time, visibility, archived state, branch protection and latest workflow result. The current inventory's candidate commit-search results are explicitly not a substitute for this step.
