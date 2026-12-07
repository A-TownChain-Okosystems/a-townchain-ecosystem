# G1 PoH Normative Conformance Gap — 2026-12-07

**Classification:** P0 / BLOCKED — consensus specification and implementation are not demonstrably aligned.  
**Scope:** Audit-only. No code or normative standard changed.

## 1. Authoritative evidence

| Evidence | Path / identifier | Exact evidence |
|---|---|---|
| Accepted PoH standard | `atc-standards/atc/ATC-81-PROOF_OF_HISTORY.md` | Blob `c6dc010276ecaa224370740c1f199d7de3f1f702`, status ACCEPTED, v1.0.0 |
| Consensus backlog | `atc-standards/registry/findings.yaml` | Blob `abb72e3308fdd6093517c1c34972ff7993b6a126`, F-067 severity P0, status OPEN |
| Spec backlog execution | `atc-standards/change-requests/SCR-0071.md` | Blob `48f56024658c44634076d41fff12794e80bbb7ce`; ATC-CONSENSUS-301..307 + DET + ENC remain 0.1.0-DRAFT; owner review / Spec-Freeze required |
| MVP implementation record | `atc-standards/change-requests/SCR-0083.md` | Blob `c73e67a347a9ab11681d2219a52c0b6c8257b8e9`; explicitly describes FNV-1a as non-cryptographic placeholder and SHA-256 after F-067 Spec-Freeze |
| Current PoH source | `a-townchain/components/algorithm/src/poh.rs` | Blob `75a62238e2a3e4083caa6e420c2de3f215e28450` |
| Current hash source | `a-townchain/components/algorithm/src/hash.rs` | Blob `97d3bee54f95caf2439765383041b0e120d1ab46` |
| Current proposer source | `a-townchain/components/algorithm/src/selection.rs` | Blob `eab1723f3a3652df84a6c676bd252c9880469d9c` |
| Protocol family draft | `atc-standards/docs/SPEC-ATC-PROTOCOL-FAMILY-001.md` | Blob `1e9043f129438e98452cdaf609811fd5280786c1`; 0.1.0-DRAFT, OEP-1..6 open, F-069 gate |

## 2. Material conformance mismatch

The accepted ATC-81 v1.0.0 describes PoH as a SHA-256 hash-sequence / VDF primitive:
- `poh_init(seed: Hash)`
- `poh_advance(state, n)` performs n SHA-256 iterations
- `poh_verify(sequence)` verifies the hash sequence
- configuration includes `iterations_per_slot: 1000`, `slot_duration_ms: 400`, and `seed: genesis_hash`

The current Rust MVP is materially different:
- `PohChain` stores `slot: u64` and `hash: u64`, not a 256-bit SHA-256 chain state.
- It truncates the first 8 bytes of the custom `ATC-HASH-001` digest to a u64.
- Each tick performs one custom-hash step over the previous u64; there is no iterations-per-slot parameter, no repeated SHA-256 VDF advance, and no elapsed-work / iteration proof interface.
- The implementation itself calls the chain a simplified MVP and states ATC-HASH-001 is not cryptographically analyzed / Devnet-grade.
- ATC-81's listed API and configuration do not define the current Rust `PohChain` API or its u64 tick representation.

This is not merely the earlier genesis-slot edge case. The algorithm, digest width, state model, and time/work semantics differ. The accepted ATC-81 document may be a legacy or superseded primitive, but no approved supersession or compatibility decision was evidenced in this audit.

## 3. F-067 remains open — draft status must not be mistaken for freeze

F-067 is P0 / OPEN. SCR-0071 records the specification work as SPEC-DRAFT and says implementation follows after owner review / Spec-Freeze. SCR-0083 explicitly says the MVP uses non-cryptographic placeholder hashing and canonical PoH requires SHA-256 after F-067 Spec-Freeze. The current source's switch from FNV-1a to custom ATC-HASH-001 does not by itself close F-067.

ATC-HASH-001 source explicitly says it has not been cryptographically analyzed and is Devnet-grade only. Golden vectors, determinism tests, and avalanche smoke tests are not a cryptographic security review.

## 4. Proposer selection is also not a ratified consensus contract

The current `selection.rs` uses:
- u128 stake,
- ATC-HASH-001(slot LE) as ticket input,
- first 16 digest bytes interpreted little-endian,
- modulo total stake,
- ordered cumulative stake selection.

Existing tests establish repeatability for the same input and boundary handling. They do not establish:
- a ratified selection algorithm or version,
- unbiasedness / modulo-bias acceptability,
- canonical validator ordering and duplicate-ID handling,
- deterministic vectors shared across implementations,
- epoch / validator-set binding,
- protocol activation and backward-compatibility rules.

SCR-0071 lists consensus specifications as 0.1.0-DRAFT, not approved. Therefore source comments referencing ATC-CONSENSUS-304 do not prove normative approval.

## 5. Required decisions and remediation sequence

1. Standards owner must decide whether ATC-81 is retained, superseded, or split into a legacy SHA-256 VDF primitive and a separately named consensus clock/tick-chain primitive. Do not silently rewrite an ACCEPTED standard.
2. Freeze the consensus family (ATC-CONSENSUS-301..307, DET, ENC) through the required owner-review / §9 process, resolving OEPs and recording exact version and activation semantics.
3. Decide whether TownHash-256 is permitted in consensus-critical paths. Complete independent cryptographic analysis or select a reviewed standard hash; do not infer security from test vectors.
4. Define PoH state representation, hash width, iteration count, per-slot semantics, genesis invariant, empty-chain behavior, overflow behavior, and canonical encoding.
5. Define proposer selection completely: validator ordering, stake width, duplicate IDs, total-stake overflow, ticket derivation, modulo bias, epoch binding, and deterministic vectors.
6. Implement only after freeze; add shared Rust/reference vectors and differential tests. Preserve the current MVP as Devnet-only until the gate is satisfied.
7. Update F-067 with evidence only after approved spec, implementation conformance, independent cryptographic review (if custom hash retained), and reproducible test artifacts.

## 6. Release disposition

- PoH normative conformance: **NOT ESTABLISHED**
- Consensus spec freeze: **OPEN / BLOCKED (F-067 P0)**
- ATC-HASH-001 cryptographic suitability: **NOT ESTABLISHED**
- Proposer-selection conformance: **NOT ESTABLISHED**
- Mainnet use: **BLOCKED**
- Implementation changes in this audit: **NONE**

The earlier nonzero-genesis-slot observation remains a secondary regression candidate. It must be resolved only after the owner ratifies the intended genesis/slot contract; it is not the primary P0 issue.
