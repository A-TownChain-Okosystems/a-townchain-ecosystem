# G0 VM-Kanonizität — Read-only-Befund (04.12.2026)

Belegdatei zu [ADR-0002](../decisions/ADR-0002-vm-canonicality-and-ownership-resolution.md). Reine Bestandsaufnahme ohne Ausführung: keine Tests, keine Builds, keine Gate-Läufe. Alle Angaben sind aus den genannten SHAs und Blobs reproduzierbar.

 

## 1. Ausgangslage: es sind drei Artefakte, nicht zwei

| Artefakt | HEAD | Dateien | Rust-Quellen | Tests | Registry-Rolle |
|---|---|---|---|---|---|
| `atc-vm` (Repo) | `21132a49`, 25.09.2026 | 49 | 6 Module, `vm.rs` 410 Zeilen | 12 (1 Datei) | `canonical: false`, `status: frozen`, `migrated_to: a-townchain/components/vm` |
| `a-townchain/components/vm` | Pfad-Stand `bc8a85e4`, 19.11.2026 | 55 | 8 Module, `vm.rs` 642 Zeilen | 68 (5 Dateien) | kanonischer Runtime-Pfad über `vm_runtime` → `a-townchain` |
| `a-townchain-ecosystem/components/atc-vm` | Teil von eco-main `26d99e31` | 49 | identisch zu `atc-vm` | 12 | kein Registry-Eintrag, aus dem Root-Workspace ausgeschlossen |

Die dritte Kopie ist der bekannte Import-Snapshot im Hub-Repo. Sie ist **byte-identisch** zu `atc-vm`: alle 49 Dateien gleich, einzige Abweichung ist `Cargo.toml` (284 statt 261 Bytes, zusätzlich `rust-version = "1.100"`).

## 2. Der Byte-Vergleich zwischen den beiden echten Implementierungen

| Kategorie | Anzahl |
|---|---|
| gemeinsame Dateien | 49 |
| davon byte-identisch | 41 |
| davon abweichend | 8 |
| nur in `a-townchain/components/vm` | 6 |
| nur in `atc-vm` | 0 |

Byte-identisch sind **alle** Governance-, Metadaten- und Workflow-Dateien: `.atc/*`, `.github/*`, `AGENT_MANIFEST.md`, `README.md`, `ARCHITECTURE.md`, `STATUS.md`, `LICENSE`, `Cargo.toml`, `Cargo.lock`, `docs/*`. Der Fork hat also die komplette Repository-Hülle mitgenommen, nicht nur den Code.

Abweichend sind ausschließlich die acht Codepfade: `src/vm.rs`, `src/ops.rs`, `src/assembler.rs`, `src/context.rs`, `src/main.rs`, `src/lib.rs`, `examples/exec_receipt.rs`, `tests/exec_chain_e2e.rs`.

Nur im kanonischen Pfad: `src/artifact.rs` (33.632 B), `src/envelope.rs` (16.926 B), `tests/atcb_v2.rs` (26 Tests), `tests/gas_table_v1.rs` (27 Tests), `tests/atce_corpus.rs` (3 Tests), `tests/stage1_parser_corpus.rs`.

Öffentliche API: der kanonische Pfad ist eine Obermenge. Er ergänzt `GAS_TABLE_ID`, `GAS_TABLE_V1`, `from_artifact`, `from_artifact_with_context`, `generation`, `gueltiger_ruecklauf_code`. Rückwärts fehlt genau eine Konstante: `pub const TX_DOMAIN: &str = "ATC-TX-DOMAIN";` in `context.rs`, die in `atc-vm` definiert und **nirgends verwendet** wird.

## 3. Die fünf G0-Prüfpunkte, beantwortet

### 3.1 Welche Implementierung ist tatsächlich vollständig?

`a-townchain/components/vm`. Belege: 642 gegen 410 Zeilen `vm.rs`, 8 gegen 6 Module, 68 gegen 12 Tests, 6 zusätzliche Dateien, keine rückwärts fehlende Funktionalität außer einer ungenutzten Konstante.

Entscheidend für die Stilllegungsfrage: die drei Commits, die `atc-vm` **nach** der Migration vom 17.09.2026 noch erhalten hat, sind im kanonischen Pfad inhaltlich vorhanden.

| atc-vm-Commit | Inhalt | im kanonischen Pfad |
|---|---|---|
| `9ef3258c`, 20.09.2026 | Bytecode-Verifikation, explizites Gas-Budget, `execute_state_transition_with_gas` | vorhanden (`verify`, `run_with_gas`, `execute_state_transition_with_gas`) |
| `2eb9bb03`, 25.09.2026 | Ressourcenlimits, atomare Zustandsübergänge, `MAX_PROGRAM_OPS`, `MAX_STORAGE_SLOTS`, `StorageLimitExceeded`, `ProgramTooLarge` | vorhanden (7 bzw. 9 Treffer) |
| `21132a49`, 25.09.2026 | Testkorrektur `identity_mismatch_fails_closed` auf `Err(ContextError::InvalidNetworkId)` | vorhanden, identischer Testtext |

Grenze der Aussage: die **Commit-Identität** fehlt. `21132a49` existiert in `a-townchain` nicht (API-Antwort 422, kein Commit). Der Subtree hat die Historie bis zum Migrationspunkt, die drei späteren Commits nicht. Es ist also kein Codeverlust, aber eine fehlende Lineage.

### 3.2 Welche Implementierung wird von Node, SDK und anderen Komponenten verwendet?

Genau ein Pfad-Consumer und genau ein CI-Consumer.

| Consumer | Art | zeigt auf | Status |
|---|---|---|---|
| `a-townchain/components/system` | `atc-vm = { path = "../vm" }` | kanonisch | aktiv, nutzt `atc_vm::` in `state.rs`, `seal.rs`, `backend.rs`, `system.rs` |
| `atc-contracts/.github/workflows/determinism-gate.yml` | `actions/checkout` von `A-TownChain-Okosystems/atc-vm`, dann `cargo build --bin atc-vm-runner` | **eingefrorenes Repo** | letzter Lauf auf `72c4fa27` am 20.11.2026: `success` |

Node, SDK, Contracts-Code und `a-townchain-os` hängen **nicht** direkt an der VM-Crate. Die Kette läuft über `components/system`. Damit ist die Aussage „Node-Integration offen" präziser: die VM ist über `components/system` eingebunden, aber `atc-contracts` baut seinen Determinism-Gate-Runner weiter aus dem eingefrorenen Repo.

Der Grund für die Blockade ist bereits dokumentiert: `ecosystem/docs/audit/2026-10-13-duplicate-code-cleanup.md`, Finding **DUP-004** steht auf `GOVERNANCE BLOCKED — DO NOT DELETE / DO NOT ARCHIVE`, weil ein Consumer-Repository und ein Workflow das eigenständige `atc-vm` noch namentlich referenzieren.

### 3.3 Welche Verträge gehören ausschließlich zur kanonischen VM?

| Vertragsgruppe | Anzahl | gebunden an | Bewertung |
|---|---|---|---|
| `FN-VM-001` bis `FN-VM-029` | 29 | `a-townchain/components/vm`, SHA `a70b16f2` | korrekter Pfad, veralteter SHA (am Live-HEAD gedriftet), 15 davon `PRIVATE_SYMBOL_NOT_IN_PUBLIC_CENSUS` |
| `FN-VM-SPEC-001`, `-002` | 2 | `atc-vm`, SHA `21132a49` | Pfad im eingefrorenen Repo |
| `KAI-FN-VM-01` bis `-11` (Audit) | 11 | `atc-vm`, SHA `21132a49` | Audit-Evidenz beschreibt die nicht-kanonische Implementierung |

Der Katalog mischt also beide Epochen: 29 Verträge zeigen auf die kanonische Kopie, 2 auf die eingefrorene. Genau diese Zweideutigkeit beschreibt SCR-0131.

### 3.4 Welche Fähigkeiten aus atc-vm fehlen im kanonischen Pfad?

Keine. Alle elf Audit-Symbole sind im kanonischen Pfad vorhanden:

`pub enum Op` (ops.rs und vm.rs), `pub struct Vm`, `MAX_STACK_ITEMS`, `fn gas_cost`, `Load(usize)`, `#[test]` in `exec_chain_e2e.rs` (12 Tests, identisch), `pub enum VmError`, `pub fn execution_gate` (context.rs), `OutOfGas`, `pub fn execute_state_transition`.

Einzige Rückwärtsdifferenz bleibt die ungenutzte Konstante `TX_DOMAIN`.

### 3.5 Welche Migration oder Stilllegung ist ohne Funktionsverlust möglich?

Eine Stilllegung von `atc-vm` als **Implementierung** ist ohne Codeverlust möglich, unter zwei Bedingungen:

1. Der Determinism-Gate in `atc-contracts` wird auf den kanonischen Pfad umgestellt. Solange er `atc-vm` auscheckt, ist die Stilllegung nicht vollzogen, sondern nur erklärt.
2. Die drei Post-Migrations-Commits werden als Referenz dokumentiert, weil ihre SHA-Lineage im Monorepo fehlt.

Was **nicht** stillgelegt werden kann, ohne vorherige Entscheidung: die Rolle `vm_specification`. Sie ist im Registry separat geführt und ausdrücklich nicht identisch mit `vm_runtime`.

## 4. Was das Registry bereits entschieden hat

`atc-standards/registry/repositories.yaml` ist an dieser Stelle eindeutig:

- Zeile 80–83, Capability `vm_runtime`: `canonical_repo: a-townchain`, Note: „Monorepo-Migration 2026-09-17 (SCR-0127): kanonischer Standort ist `a-townchain/components/vm` (git subtree, volle Historie, a-townchain PR #22). Quellrepo `atc-vm`: Migration abgeschlossen, **Stilllegung (Archivierung) als Owner-Aktion ausstehend**."
- Zeile 163, Inventar: `{name: atc-vm, …, canonical: false, status: frozen, migrated_to: 'a-townchain/components/vm'}`
- Zeile 33–36, Capability `vm_specification`: `canonical_repo: atc-vm`, `role: canonical`, Note: „Owner-Benennung 06.10. — NICHT `vm_runtime` (bleibt kanonisch `a-townchain/components/vm`, SCR-0127); Namensähnlichkeit darf SSOT nicht kippen"

Die Runtime-Frage ist damit normativ beantwortet. Offen ist die Spezifikationsfrage, und dort widerspricht die Artefakt-Evidenz dem Registry-Eintrag: `atc-vm/docs/specs/SPEC-OVERVIEW.md` deklariert sich selbst als `version: 0.1.0-DRAFT`, `status: SPEC-DRAFT — Inventur, keine Implementierungsbehauptung`, und nennt als normative Quelle „ATC-VM-001 (atclang/specs/vm)". `atc-vm` beansprucht also keine Spezifikationsautorität, wird im Registry aber als solche geführt.

`SCR-0131` (Reconcile canonical capability ownership after SCR-0127, 11.10.2026) adressiert genau diesen Punkt und steht seit dem auf **PROPOSED** — Owner-Entscheidung und §9-Freigabe fehlen.

## 5. Offene Blockaden für G0

| ID | Blockade | Beleg |
|---|---|---|
| B-1 | `atc-contracts` baut den Runner aus dem eingefrorenen `atc-vm` | `determinism-gate.yml`, Lauf `success` am 20.11.2026 |
| B-2 | `SCR-0131` seit 11.10.2026 PROPOSED | `atc-standards/change-requests/SCR-0131.md`, Statuszeile |
| B-3 | Repo-Metadaten widersprechen dem Registry: `atc-vm/.atc/repository.yaml` sagt `classification: CORE`, `status: experimental`, ohne `frozen`/`migrated_to` | identischer Blob `062b79e3` in allen drei Kopien |
| B-4 | Hub-Snapshot `a-townchain-ecosystem/components/atc-vm` hat keine Registry-Rolle, ist aber im Root-Workspace als „Legacy duplicate snapshot" ausgeschlossen | `Cargo.toml` eco-root, DUP-003 |
| B-5 | Katalog und Audit binden auf beide Epochen: 29 Verträge kanonisch (alter SHA), 2 Verträge und 11 Audit-Einträge auf das eingefrorene Repo | Katalog `f6c84201`, Audit `3ccee0a` |
| B-6 | Die drei Post-Migrations-Commits haben keine SHA-Lineage im Monorepo | `21132a49` → HTTP 422 in `a-townchain` |

## 6. Entscheidungsvorlage

| ID | Entscheidung | Status |
|---|---|---|
| D-VM-1 | Runtime-Autorität ist `a-townchain/components/vm`. Das Registry bestätigt das bereits; der Owner-Entscheid macht es explizit und unumkehrbar. | entscheidungsreif |
| D-VM-2 | `atc-vm` wird als Implementierung stillgelegt (Archivierung), **nachdem** B-1 behoben und die drei Post-Migrations-Commits als Referenz dokumentiert sind. Reihenfolge: Gate umstellen, dann archivieren. | entscheidungsreif, abhängig von B-1 |
| D-VM-3 | `vm_specification` wird von `atc-vm` auf die normative Quelle `atclang` (ATC-VM-001, ATCB) umgehängt. SCR-0131 wird dafür mit dieser Evidenz zur §9-Freigabe vorgelegt statt unverändert übernommen. | braucht Owner-Entscheidung |
| D-VM-4 | Der Hub-Snapshot `a-townchain-ecosystem/components/atc-vm` bleibt Snapshot ohne Registry-Rolle. Keine vierte Kopie, keine Weiterentwicklung dort. | entscheidungsreif |
| D-VM-5 | Re-Binding als G1-Aufgabe: die 11 Audit-Einträge und die 2 `FN-VM-SPEC-*` werden auf kanonische Pfade und exakte SHAs neu gebunden; die 29 `FN-VM-*` erhalten einen aktuellen SHA. | folgt nach D-VM-1 |

Kernaussage in einem Satz: **die Runtime-Frage ist bereits entschieden und der kanonische Pfad ist der stärkere, aber die Stilllegung ist nicht vollzogen, weil ein Consumer sie blockiert und die Spezifikationsrolle noch offen ist.**

## 7. Nicht behauptet

- Kein `CI_VERIFIED`, `E2E_VERIFIED`, `VERIFIED`, `PRODUCTION_READY` für irgendeinen VM-Pfad.
- Keine Aussage über Laufzeitkorrektheit. 68 vorhandene Tests sind Testcode, kein Testergebnis auf dem heutigen HEAD.
- Keine Aussage, dass `atc-vm` ungenutzt ist. Es wird von `atc-contracts` gebaut.
- Keine Aussage, dass der Hub-Snapshot entbehrlich ist. Er ist Provenienz, nicht Implementierung.
