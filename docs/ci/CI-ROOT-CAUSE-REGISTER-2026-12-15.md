# CI Root-Cause-Register (2026-12-15)

**Status:** READ-ONLY / AUDIT EVIDENCE
**Auditzeitpunkt:** 2026-12-15, 20:05 Europe/Berlin (19:05 UTC)
**Repository:** `A-TownChain-Okosystems/a-townchain-ecosystem`
**`main`-HEAD zum Auditzeitpunkt:** `68dca501df7f76696535e074c04efe53d8b54c5a` (08.12.2026)
**Gemessener PR-Head:** #285, `50a251df06f955a946924fd10f5606b1692c4244`
**Änderungsumfang:** Dokumentation. Keine Code-, Workflow- oder SSOT-Änderung in diesem PR.

## 1. Zweck und Grenze

Dieses Register verbindet erstmals CI-Fehler, nachgewiesene Ursache, verantwortliche
Implementierungs-SSOT, Korrektur, Regressionstest, Evidenz und Merge-Entscheidung in
einer Datei. Es ist ein Audit-Artefakt, keine Freigabe.

Nicht enthalten und nicht behauptet:

- keine Reparatur als abgeschlossen,
- keine Aussage über Repositories ohne Actions-Lauf seit dem 13.12.2026,
- keine Bewertung, die über die genannten Runs und SHAs hinausgeht.

CI-Grün bleibt `CI_VERIFIED`, nie `VERIFIED`.

## 2. Ausgangslage (korrigiert)

Die vorherige Annahme eines organisationsweiten CI-Ausfalls ist widerlegt.

| Befund | Wert |
|---|---|
| Aktive Repositories | 26 |
| Davon `main`-CI grün (letzte Runs 14./15.12.) | 25 |
| `main`-CI rot | 1 Repository (`a-townchain-ecosystem`), 2 zeitgesteuerte Workflows |
| Rote Gates im Übrigen | PR-getriggert, im Hub-Repository konzentriert |
| Registerbefunde | 13, verdichtet auf sechs Ursachenfamilien |
| Offene PRs org-weit | 302 (160 Draft, 30 Dependabot, 112 inhaltlich) |

Damit ist der Engpass nicht Mainline-Integrität im Sinne defekter Hauptzweige, sondern
die Qualität und Erreichbarkeit der PR-Gates des Ecosystem-Hubs.

## 3. Klassifikationsschema

- **RC-1 bis RC-10**: Befunde an CI-Gates (Workflow, Job, Schritt).
- **RC-11 bis RC-13**: Einzel- und Governance-Befunde, die nicht Teil der Gate-Batterie sind.
  RC-11 ist ein Ein-Zeilen-Lint-Fund, RC-12 und RC-13 sind Abnahmehindernisse.

Die Nummerierung ist innerhalb dieses Registers stabil. Eine spätere Erweiterung
verwendet neue IDs, keine Umnummerierung.

## 4. Register

| # | Repository | PR / HEAD | Workflow | Gate | Root Cause | Verantwortlichkeit | Korrektur | Regression Test | Evidence | Merge Decision |
|---|---|---|---|---|---|---|---|---|---|---|
| RC-1 | a-townchain-ecosystem | #285 / `50a251df` | Blockchain Core Integration | `rust-components` (5 Jobs), Schritt `Format` | Importierte Snapshots sind nie rustfmt-formatiert. `components/a-townchain/components/sdk/src/lib.rs` ist minifiziert (`pub struct Account{pub address:String,...}`), `components/atc-node/src/*.rs` unformatiert. Kein Admission-/Exclusion-Konzept für Snapshot-Subtrees. | Snapshot-SSOT (`a-townchain`), Gate-Definition | Ausschlussliste für importierte Snapshots; Formatierung ausschließlich in kanonischen Crates | Job `Format` grün, Snapshot-Pfade explizit als EXCLUDED geführt | Run 49617957492, Jobs 152805022172, 152805022089, 152805021870, 152805022302, 152805022311 | BLOCKED |
| RC-2 | a-townchain-ecosystem | #285 / `50a251df` | Ecosystem Release Readiness | `rust-manifests` | Ein Gate fährt `fmt`, `clippy`, `check`, `test` über alle Snapshots: 30 Projektpfade, 94 Einzelbefunde (30 fmt, 28 clippy, 17 check, 19 test), darunter archivierte Quellrepos (`atc-storage`, `atc-oracle`, `atc-interop`, `atc-mining`). | Snapshot-SSOT, Gate-Definition | Gate auf kanonische Crates begrenzen; archivierte Snapshots als EXCLUDED führen. Richtung existiert in PR #282 (offen seit 11.12.) | Gate grün oder EXCLUDED-Liste mit Begründung je Pfad | Run 49617957422, Job 152805022541 | BLOCKED |
| RC-3 | a-townchain-ecosystem | #285 / `50a251df` | Ecosystem Integration | `Ecosystem contract tests` | Gate strukturell unerfüllbar: `cargo test -p atc-ecosystem-integration` im Root-Workspace, während `integration/` laut eigenem Cargo-Kommentar bewusst außerhalb der Workspaces liegt und an `components/a-townchain/modules/atc-blockchain/kernel` hängt, das am 14.11.2026 mit `5c803bd517` gelöscht wurde. Ausgabe: `package ID specification 'atc-ecosystem-integration' did not match any packages`, Exit 101. | Workflow-SSOT `ecosystem-integration.yml` | `--manifest-path integration/Cargo.toml` plus Wiederherstellung der Pfad-Dependency, oder Gate als EXCLUDED mit verweisender Entscheidung | Job grün oder dokumentierte EXCLUDED-Entscheidung | Run 49617957402, Job 152805743812 | BLOCKED |
| RC-4 | a-townchain-ecosystem | `main` / `68dca501` | Rustdoc Debt Ratchet (Workspace) | `ratchet` | Debt 5887 gegen Baseline 5837. Regressionen: `atc-aurora-tokenizer` 0 auf 25, `atc-aurora-train` 0 auf 21, `atc-wallet` 52 auf 57, `standards/sdk` 0 auf 6, `atc-aurora-localization` 32 auf 35, `atc-aurora-model` 49 auf 50. Policy: Baseline wird nur gesenkt. | Crate-SSOTs (aurora-ai, atc-wallet, standards/sdk) | Doc-Kommentare an neuer öffentlicher API nachziehen, Baseline unverändert lassen | Ratchet grün auf neuem Head | Run 49403381499, Job 152058984961 | BLOCKED |
| RC-5 | a-townchain-ecosystem | `main` / `68dca501` | Knowledge Indexer | `Commit indexed knowledge` | Workflow committet generierte KMS-Records und pusht direkt auf `main`: `GH006: Protected branch update failed`, `Changes must be made through a pull request`. Betroffen sind 8 von 8 Läufen seit 08.12.2026. | Workflow-SSOT `knowledge-indexer.yml` | PR-basierte Promotion (Branch plus Pull Request) statt Direkt-Push | Lauf grün, PR entsteht statt Push-Fehler | Runs 49348904570 (Job 151864377931), 49131671431, 49000699452, 48845552894, 48598756760, 48330328373, 48069019746, 48039220205 | BLOCKED |
| RC-6 | a-townchain-ecosystem | #285 / `50a251df` | Determinism Gate | `a-townchain-rust` | 5 nicht-allowlistete Nichtdeterminismus-Quellen (REQ-ENG-002): `kernel/atc-shivacore/modules/atc-security/src/rate_limit.rs:22` (Monotonic), `tooling/atc-engineering/crates/atc-maintenance/src/repair.rs:156`, `tooling/atc-engineering/crates/atc-maintenance/src/engineering.rs:347`, `tooling/atc-engineering/crates/atc-atclang/src/lib.rs:160`, `ai/genesis-engine/modules/atc-genesis-tools/src/lib.rs:20`. Säule 2 (Reproduzierbarkeit) grün. | Crate-SSOTs | Je Fundstelle Allowlist mit Begründung oder Entkopplung über injizierte Clock | Gate grün bei unverändertem Allowlist-Umfang | Run 49617957436, Job 152805021648 | BLOCKED |
| RC-7 | a-townchain-ecosystem | #285 / `50a251df` | Determinism Gate | `a-townchain-python` | 44 Funde (Wall-Clock `datetime`, `random`). Schwerpunkte `ai/genesis-chronicles/contracts/*` inklusive doppeltem Snapshot `modules/genesis-chronicles/contracts/*`, `ai/genesis-franchise-factory/gff/*`, `tools/file_register.py:75`, `ecosystem/tools/knowledge_indexer.py:9`. Säule 2 grün. | Python-SSOTs | Allowlist oder Clock-/RNG-Injektion; Dublette `genesis-chronicles` zuerst bereinigen | Gate grün | Run 49617957436, Job 152805022075 | BLOCKED |
| RC-8 | a-townchain-ecosystem | #285 / `50a251df` | Ecosystem Release Readiness | `python-projects` | 22 Ruff-Funde (18 automatisch behebbar) in importierten Python-Snapshots, unter anderem `components/genesis-engine/modules/atc-genesis-engine/engine/tests/test_ecs.py:6` (F401 `Sprite`, I001) und `.../setup.py:4` (I001). | Python-Snapshot-SSOT | Fix im kanonischen Repo, Snapshots als EXCLUDED | Ruff-Lauf ohne Funde | Run 49617957422, Job 152805022583 | BLOCKED |
| RC-9 | a-townchain-ecosystem | #285 / `50a251df` | Ecosystem Release Readiness | `javascript-projects` | `components/a-townchain-os-docs` npm test scheitert an fehlender Browser-Umgebung: `ReferenceError: document is not defined`, `localStorage is not defined`. | JS-Projekt-SSOT | Testumgebung (`jsdom`/`environment`) im betroffenen Projekt konfigurieren | npm test grün | Run 49617957422, Job 152805021849 | BLOCKED |
| RC-10 | a-townchain-ecosystem | #285 / `50a251df` | ATC Test Suite | `aurora-tests` | `components/aurora-ai/modules/atc-aistudio`: 7 Unhandled Errors, `[vitest-pool]: Failed to start forks worker`, `TypeError: Cannot read properties of undefined (reading 'bind')`. Build war erfolgreich, Fehler liegt im Test-Setup. | aurora-ai / atc-aistudio | Vitest-Pool und Version prüfen, Ursache im Test-Setup beheben | npm test grün | Run 49617957416, Job 152805022094 | BLOCKED |
| RC-11 | a-townchain-ecosystem | #285 / `50a251df` | ATC Test Suite | `a-townchain-python` (ruff) | Genau ein Fund: `F401 'pytest' imported but unused` in `tools/atc-sc-validator/tests/test_contract_registry_gate.py:15`. Der passende Fix lag in `a-townchain` PR #147 vor und wurde am 10.12.2026 geschlossen, nicht gemergt. | `a-townchain` (Monorepo) | Ein-Zeilen-Korrektur als neuer PR, Branch von #147 ist geschlossen | Ruff-Lauf ohne Funde | Run 49617957416, Job 152805022045; historische Referenz PR #147 | BLOCKED |
| RC-12 | a-townchain-ecosystem | #268 / `9cc4b758` | Journal Schema | 4 Findings vor G1 | Event, Claim, Decision und Evidence sind nicht semantisch getrennt; Validator deckt Schema-Definitionen, aber keine Entry-Instanzen ab; keine kanonischen Records; ATC-KMS-Integration nur als Architekturgrenze. | KAI Developer Journal (Doku-SSOT) | Findings vor G1 schließen, Objekte trennen, Negativtests ergänzen | Journal-Schema-Workflow plus Negativtest-Suite | PR-Kommentar vom 15.12.2026, 13:42 | BLOCKED |
| RC-13 | a-townchain-os-docs | #67 / `f6696888` | Docs Gate | Draft, blocked | Reproduzierbarkeit des `FILE_REGISTER` offen: kein Generator mit Ein-/Ausschlussregeln, Tabelle bleibt historisch markiert. Die SHA-gebundene Baseline selbst ist belastbar (5.249 Blobs bei `a77d811d`). | Doku-SSOT | Generator mit versionierten Regeln, danach Tabelle regenerieren | Reproduzierbarer Lauf erzeugt identische Blob-Zahl | PR #67 | BLOCKED |

## 5. Evidence-Index

| Run | Workflow | SHA | Ergebnis |
|---|---|---|---|
| 49617957492 | Blockchain Core Integration | `50a251df` | 5 von 5 `rust-components` rot im Schritt `Format`, `sdk-e2e` übersprungen |
| 49617957402 | Ecosystem Integration | `50a251df` | `Rust workspace check and tests` grün, `Ecosystem contract tests` rot (Exit 101) |
| 49617957422 | Ecosystem Release Readiness | `50a251df` | `repository-integrity` grün, `rust-manifests`, `python-projects`, `javascript-projects` rot |
| 49617957436 | Determinism Gate | `50a251df` | `atclang-rust`, `shivacore-rust`, `genesis-engine-python` grün, `a-townchain-rust`, `a-townchain-python` rot |
| 49617957416 | ATC Test Suite | `50a251df` | `atclang-quality`, `genesis-engine-check`, `shivacore-tests` grün, `aurora-tests`, `a-townchain-python` rot |
| 49617957517 | Security Assurance Pipeline | `50a251df` | alle 6 Gates grün |
| 49403381499 | Rustdoc Debt Ratchet (Workspace) | `68dca501` | rot, 5887 gegen 5837 |
| 49348904570 | Knowledge Indexer | `68dca501` | rot, GH006 |

## 6. Reparatur-Queue

Reihenfolge nach Abhängigkeit, nicht nach Aufwand.

**Q1: strukturelle Gate-Defekte (höchste Priorität)**

1. RC-3 Contract-Test-Workflow.
2. RC-5 Knowledge-Indexer-Push.
3. RC-1 und RC-2 Snapshot-Admission.

Ohne Q1 erzeugt jede inhaltliche Korrektur neue Arbeit an 30 Pfaden und jeder PR-Lauf
verbrennt Rechenzeit an einem strukturell unerfüllbaren Gate.

**Q2: kleine, isolierte Korrekturen (parallel vorbereitbar)**

4. RC-11 `F401 pytest`, Fix aus PR #147 liegt inhaltlich vor.
5. RC-9 jsdom in `components/a-townchain-os-docs`.
6. RC-10 Vitest-Fork-Worker in `atc-aistudio`.
7. RC-8 22 Ruff-Funde in `genesis-engine`-Snapshots.

**Q3: semantische Qualität (nach Q2)**

8. RC-6 5 Rust-Nichtdeterminismus-Fundstellen.
9. RC-7 44 Python-Nichtdeterminismus-Funde, Dublette `genesis-chronicles` zuerst.
10. RC-4 Rustdoc-Debt in 5 Crates.

**Q4: Governance-Abnahmen (parallel zu Q1 bis Q3)**

11. RC-12 Journal-Findings vor G1.
12. RC-13 `FILE_REGISTER`-Generator.

## 7. Workflow-Owner und Berechtigungsgrenze

Für RC-3 und RC-5 wird ausdrücklich ein **Workflow-Owner** benannt: die
Repository-Administration der Organisation, vertreten durch den Owner, weil die
Korrektur ausschließlich in `.github/workflows/` liegt.

Begründung: dem Agenten-Connector fehlt der GitHub-Scope `workflow`. Diese Grenze wird
nicht umgangen. Insbesondere erfolgen keine Ersatzänderungen an Workflow-Dateien über
andere Pfade, keine Neuinstallation von Workflows durch Dritte und keine Auslagerung
der Korrektur in Nicht-Workflow-Dateien. Bis zur Owner-Entscheidung bleiben RC-3 und
RC-5 `BLOCKED`.

## 8. Historische Referenzen

Diese PRs sind geschlossen oder nicht gemergt und dienen nur als Nachweis, nicht als
gültige Reparatur:

| PR | Repository | Stand | Bedeutung für dieses Register |
|---|---|---|---|
| #147 | a-townchain | geschlossen 10.12.2026, nicht gemergt | enthielt den heute noch fehlenden `F401`-Fix (RC-11) |
| #67 | a-townchain-ecosystem | geschlossen 15.12.2026, Netto-Diff leer | Queue-Triage, keine Inhaltsänderung |
| #282 | a-townchain-ecosystem | offen seit 11.12.2026 | Richtung für Snapshot-Ausschluss (RC-1, RC-2) |

## 9. Abnahmekriterien dieses PRs

Dieser PR ist ein Dokumentations-PR. Er darf gemergt werden, sobald
Dokumentationsvalidierung, SHA-Konsistenz und Review erfolgreich sind. Er darf
ausdrücklich **nicht** von der vorherigen Behebung der CI-Befunde abhängig gemacht
werden.

Nicht Teil der Abnahme: RC-1 bis RC-13 als gelöst zu erklären. Jede Statusänderung
erfolgt in einem eigenen PR mit eigenem Run und eigener SHA-Bindung.

## 10. Grenzen der Erhebung

- Logs der Repositories `a-townchain` und `atc-standards` wurden nicht einzeln geprüft.
  Deren `main` ist grün, die PR-Ebene bleibt offen.
- `a-townchain-os` ruht seit 14.12.2026, keine Aussage über dessen PR-Ebene.
- Die Job-Logs der hier genannten Runs wurden im Wortlaut ausgewertet; Auszüge sind im
  Register zitiert, nicht vollständig eingebettet.
- Zeitangaben: Auditzeitpunkt in Ortszeit und UTC getrennt ausgewiesen, alle Runs in UTC.
