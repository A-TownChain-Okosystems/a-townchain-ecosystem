# ADR-0002: ATC-VM-Kanonizität und Ownership-Auflösung

- Status: **Owner-Richtungsentscheidung 04.12.2026** (D-VM-1, D-VM-2, D-VM-4, D-VM-5)
- D-VM-3: Richtungsentscheidung getroffen, **formale §9-Freigabe offen**; SCR-0131 bleibt bis dahin `PROPOSED`
- Entscheider: Owner (Michael Wroblewski)
- Technische Grundlage: G0-Read-only-Befund vom 04.12.2026
- Betrifft: ATC-VM, `atc-contracts`, `atc-standards` (SCR-0131), Funktionskatalog (`FN-VM-*`, `KAI-FN-VM-*`)
- Vorgänger: ADR-0001 (System-of-Systems-Umbrella), SCR-0127 (Monorepo-Migration)

## Kontext

ADR-0001 hat in Punkt 4 bereits festgehalten, dass ATC-VM nicht separat in den Umbrella importiert wird, weil sie kanonisch im L1-Monorepo liegt (`components/a-townchain/components/vm`). SCR-0127 hat die Migration am 17.09.2026 vollzogen. Das Registry führt `atc-vm` seither als `canonical: false`, `status: frozen`, `migrated_to: a-townchain/components/vm`.

Trotzdem bestanden am 04.12.2026 drei VM-Artefakte parallel, ein Consumer baute weiter aus dem eingefrorenen Repository, und die Spezifikationsrolle war einem Repository zugeordnet, das sich selbst nicht als normative Quelle bezeichnet. Der Konflikt war dokumentiert, aber nicht entschieden: DUP-004 steht seit dem 13.10.2026 auf `GOVERNANCE BLOCKED — DO NOT DELETE`, SCR-0131 seit dem 11.10.2026 auf `PROPOSED`.

## Befund (read-only, 04.12.2026)

| Artefakt | HEAD | Dateien | `vm.rs` | Tests | Rolle im Registry |
|---|---|---|---|---|---|
| `atc-vm` | `21132a49355e`, 25.09.2026 | 49 | 410 Zeilen | 12 | `canonical: false`, `frozen` |
| `a-townchain/components/vm` | Pfad-Stand `bc8a85e40e01`, 19.11.2026 | 55 | 642 Zeilen | 68 | kanonischer Runtime-Pfad |
| `a-townchain-ecosystem/components/atc-vm` | Teil von `26d99e31` | 49 | 410 Zeilen | 12 | kein Eintrag, Workspace-exkludiert |

- 41 von 49 Dateien sind byte-identisch. Abweichend sind ausschließlich die acht Codepfade.
- Nur im kanonischen Pfad: `src/artifact.rs`, `src/envelope.rs` und vier Testdateien mit 56 zusätzlichen Tests.
- Nur in `atc-vm`: keine Datei. Einzige Rückwärtsdifferenz ist die dort definierte und nirgends verwendete Konstante `TX_DOMAIN`.
- Die drei Commits, die `atc-vm` nach der Migration noch erhalten hat (`9ef3258c`, `2eb9bb03`, `21132a49`), sind im kanonischen Pfad inhaltlich enthalten: Gas-Budget, Ressourcenlimits, Context-Test.
- Die Commit-Lineage fehlt: `21132a49` existiert in `a-townchain` nicht (API 422).
- Genau ein Pfad-Consumer: `a-townchain/components/system` mit `atc-vm = { path = "../vm" }`.
- Genau ein Consumer des eingefrorenen Repos: `atc-contracts/.github/workflows/determinism-gate.yml` checkt `A-TownChain-Okosystems/atc-vm` aus und baut `atc-vm-runner`; letzter Lauf auf `72c4fa27` am 20.11.2026: `success`.

## Entscheidungen

### D-VM-1 — Kanonische Runtime

Kanonische Runtime-Implementierung ist `a-townchain/components/vm`. Das Registry bestätigt diesen Zustand; dieser ADR macht ihn verbindlich und unumkehrbar.

Begründung: Registry-Ausweis, 642 gegen 410 Zeilen `vm.rs`, 68 gegen 12 Tests, zusätzliche Runtime-Artefakte ausschließlich im kanonischen Pfad, alle drei Nachmigrations-Änderungen inhaltlich übernommen.

**Status: entschieden.**

### D-VM-2 — Archivierung von `atc-vm`

`atc-vm` wird archiviert, nicht gelöscht. Die Freigabe zur tatsächlichen Archivierung ist bedingt und gilt erst nach Erfüllung aller Bedingungen in Abschnitt „Archivierungsbedingungen".

**Status: bedingt freigegeben.** Bis dahin bleibt DUP-004 bestehen. Die Anweisung `GOVERNANCE BLOCKED — DO NOT DELETE` wird nicht umgangen.

### D-VM-3 — Spezifikationsrolle

| Element | Verbindliche Rolle |
|---|---|
| `atclang/specs/vm/SPEC.md` (ATC-VM-001) | normative Spezifikationsquelle |
| `a-townchain/components/vm` | kanonische Runtime-Implementierung |
| `atc-vm` | eingefrorenes historisches Implementierungsartefakt |
| `a-townchain-ecosystem/components/atc-vm` | historischer Snapshot ohne Autorität |
| Registry-Capability `vm_specification` | Verweis auf die normative Quelle |

Begründung: `atc-vm/docs/specs/SPEC-OVERVIEW.md` deklariert sich selbst als `0.1.0-DRAFT`, `SPEC-DRAFT — Inventur, keine Implementierungsbehauptung`, und nennt als normative Quelle ausdrücklich ATC-VM-001 in `atclang/specs/vm`. Das Artefakt beansprucht die Rolle nicht, die das Registry ihm zuweist.

SCR-0131 ist mit dem G0-Dossier und den Repository-Nachweisen zur §9-Freigabe vorzulegen.

**Status: Richtungsentscheidung. Keine erteilte Standardfreigabe. SCR-0131 bleibt `PROPOSED`, bis die §9-Freigabe dokumentiert ist.**

### D-VM-4 — Hub-Snapshot

`a-townchain-ecosystem/components/atc-vm` bleibt historischer Snapshot ohne Implementierungsautorität. Keine Weiterentwicklung, keine vierte Kopie. Die Workspace-Exklusion bleibt bestehen.

**Status: entschieden.**

### D-VM-5 — Re-Binding

Das Re-Binding der Verträge erfolgt in G1, nicht in G0: die 11 Audit-Einträge `KAI-FN-VM-01` bis `-11` und die zwei `FN-VM-SPEC-*` werden auf kanonische Pfade und exakte SHAs neu gebunden, die 29 `FN-VM-*` erhalten einen aktuellen SHA.

**Status: entschieden, Ausführung in G1.**

## Archivierungsbedingungen (D-VM-2)

Die Archivierung von `atc-vm` ist erst zulässig, wenn alle sechs Punkte mit Nachweis erfüllt sind:

1. Der Determinism-Gate-Runner in `atc-contracts` ist auf die kanonische Runtime umgestellt.
2. Der Gate läuft nach der Umstellung erfolgreich (Run-ID dokumentiert).
3. Kein aktiver Consumer verwendet mehr das eingefrorene Repository (Repo-weite Prüfung, nicht Stichprobe).
4. Abhängigkeiten, Build-Konfigurationen und Dokumentation sind bereinigt.
5. Die Migration ist mit Quell-SHA, Ziel-SHA, Testnachweisen und Actions-Run dokumentiert.
6. Die Archivierung ist im Governance-Register nachvollziehbar eingetragen.

Zusätzlich gilt: die fehlende SHA-Lineage wird als Migration mit explizitem Quell- und Ziel-SHA dokumentiert. Eine nachträglich erfundene Commit-Abstammung ist ausgeschlossen.

## Umsetzungskette

| Schritt | Inhalt | Status |
|---|---|---|
| 1 | D-VM-1 bis D-VM-5 dokumentieren | dieser ADR |
| 2 | Contracts-Gate auf kanonische Runtime migrieren | offen |
| 3 | Migration verifizieren (CI, Determinismus, Golden Vectors, Abhängigkeiten) | offen |
| 4 | `atc-vm` nach erfüllten Bedingungen archivieren | blockiert durch Schritt 2–3 |
| 5 | SCR-0131 §9-freigeben, Registry-Capability korrigieren | offen, Owner |
| 6 | G1-Re-Binding der 13 VM-Verträge und 11 Audit-Einträge | offen |

## Konsequenzen für Register und Verträge

- **Funktionskatalog:** 29 `FN-VM-*` zeigen bereits auf den kanonischen Pfad, aber auf einen veralteten SHA. Zwei `FN-VM-SPEC-001/002` zeigen auf `atc-vm` und müssen nach D-VM-3 auf die normative Quelle umgebunden werden. Beides ist G1.
- **Blocker-Register:** BLK-P0-02, BLK-P0-03 und BLK-P0-04 führen `atc-vm@21132a4935` als `source_sha`. Diese Referenzen sind nach der Gate-Migration auf den kanonischen Pfad umzustellen. Sie werden durch diesen ADR nicht geschlossen.
- **Ownership-Matrix:** Zeile 17 (`Bytecode-Ausfuehrung` → `a-townchain/components/vm`, Hinweis `atc-vm FREEZE, nicht wiederbeleben`) bleibt unverändert gültig.
- **Registry:** `vm_runtime` bleibt wie geführt. `vm_specification` wird erst nach §9-Freigabe geändert.

## Was dieser ADR nicht entscheidet

- Keine §9-Freigabe für D-VM-3.
- Keine Archivierung vor dem Nachweis. DUP-004 bleibt offen.
- Keine Codeänderung, kein Merge, kein Release.
- **G0 gilt nicht als bestanden.** Offen bleiben die ATCLang-Dreifachzuordnung, die ATCFS-Aufteilung, die übrigen fehlerhaften Owner-Felder, die 77 Main-Verträge ohne Audit-Gegenstück und die 101 Audit-Fähigkeiten ohne Vertragszuordnung.
- Keine Aussage über Laufzeitkorrektheit. 68 vorhandene Tests sind Testcode, kein Testergebnis auf dem heutigen HEAD.
- Keine Aussage, dass `atc-vm` ungenutzt ist. Es wird von `atc-contracts` gebaut.

## Evidenz

- `atc-vm` HEAD `21132a49355eb5fd6ea4b8a7b4e4deb5d9be60f0`, `src/vm.rs` Blob `57a919d911…`
- `a-townchain` HEAD `bd79758a6045bef09472e2dc1fce98551f15fb04`, `components/vm/src/vm.rs` Blob `54904bfd…`, Pfad-Stand `bc8a85e40e01`
- `a-townchain-ecosystem` HEAD `26d99e31ff2b4160e767df9fcacdecfe053fbd7b`, `components/atc-vm` 49 Blobs
- Registry `atc-standards/registry/repositories.yaml`: Capability `vm_runtime` (Zeile 80–83), `vm_specification` (Zeile 33–36), Inventar `atc-vm` (Zeile 163)
- SCR-0131 `atc-standards/change-requests/SCR-0131.md`, Status `PROPOSED`, 11.10.2026
- DUP-004 `a-townchain/ecosystem/docs/audit/2026-10-13-duplicate-code-cleanup.md`
- Consumer `a-townchain/components/system/Cargo.toml`: `atc-vm = { path = "../vm" }`
- Consumer `atc-contracts/.github/workflows/determinism-gate.yml`, Lauf auf `72c4fa27` am 20.11.2026: `success`
- `atc-vm/docs/specs/SPEC-OVERVIEW.md`: `version: 0.1.0-DRAFT`, normative Quelle ATC-VM-001 (`atclang/specs/vm`)
- Vollständiger Read-only-Befund: `docs/audit/G0-VM-CANONICALITY-2026-12-04.md` (Belegdatei zu diesem ADR, gleicher PR)
- Alle Kennzahlen dieses ADR sind aus den oben genannten SHAs reproduzierbar; es wurden keine Läufe, Tests oder Gates ausgeführt
