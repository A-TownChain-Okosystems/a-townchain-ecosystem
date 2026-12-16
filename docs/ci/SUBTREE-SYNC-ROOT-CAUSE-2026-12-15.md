# Subtree-Sync Root Cause (RC-14) 2026-12-15

**Status:** READ-ONLY / AUDIT EVIDENCE
**Revision:** 2 (2026-12-15, 20:45 Europe/Berlin). Revision 1 bewertete RC-14 als
Ausführungsfehler und empfahl das Entfernen des ungültigen Parameters. Diese Empfehlung ist
überholt. RC-14 ist ein Architektur- und Governance-Defekt der Repository-Synchronisation.
**Auditzeitpunkt:** 2026-12-15, 20:45 Europe/Berlin (19:45 UTC)
**Repository:** `A-TownChain-Okosystems/a-townchain-ecosystem`
**`main`-HEAD zum Auditzeitpunkt:** `68dca501df7f76696535e074c04efe53d8b54c5a` (08.12.2026)
**Branch:** `docs/ci-subtree-sync-root-cause-2026-12-15`
**Änderungsumfang:** Dokumentation. Eine Datei. Keine Code-, Workflow- oder SSOT-Änderung.
**Nachfolgeentscheidung:** `docs/decisions/ADR-0002-atc-ecosystem-subtree-sync-001.md`

## 1. Zweck und Grenze

Dieses Dokument führt **RC-14** als eigenständigen, systemischen Integrationsbefund. Es
liefert die Evidenz. Es trifft **keine** Architekturentscheidung: die verbindliche Regelung
von Zuordnung, Ownership, Historienmodell, Konfliktstrategie und Veröffentlichungsweg ist
Gegenstand des ADR `ATC-ECOSYSTEM-SUBTREE-SYNC-001`. Bis zu dessen Annahme wird **kein**
Synchronisationsworkflow repariert oder aktiviert.

Verhältnis zum bestehenden Register:

- PR #286 und `docs/ci/CI-ROOT-CAUSE-REGISTER-2026-12-15.md` bleiben **unverändert**.
- Die Nummerierung **RC-1 bis RC-13 bleibt unverändert**. RC-14 ist eine neue
  Ursachenfamilie, keine Nachnummerierung und keine Korrektur bestehender Befunde.
- Die Querverweisung ist bewusst einseitig: dieses Dokument verweist auf das Register,
  das Register wird nicht angepasst.

Nicht enthalten und nicht behauptet:

- keine Reparatur als abgeschlossen,
- keine Einstufung von RC-1, RC-2 oder RC-8 als Folgeerscheinung (siehe Abschnitt 7),
- keine Aussage über Sachverhalte, die nicht gemessen wurden.

CI-Grün bleibt `CI_VERIFIED`, nie `VERIFIED`.

## 2. Befund

Der Workflow `.github/workflows/ecosystem-subtree-sync.yml` hat seit seiner Einführung am
19.09.2026 **keinen einzigen erfolgreichen Lauf**.

| Kennzahl | Wert |
|---|---|
| Läufe gesamt | 102 |
| Erfolgreich | 0 |
| Fehlgeschlagen | 60 |
| Abgebrochen (Warteschlange) | 42 |
| Erster Lauf | 2026-09-19T07:13:53Z |
| Letzter Lauf | 2026-09-24T13:35:13Z |
| Läufe seit 24.09.2026 | 0 (82 Tage) |
| Zugeordnete Spiegel | 5 von 25 |
| Auslöser der Läufe | 101 `push`, 1 `workflow_dispatch` |

Letzter Lauf, vollständig belegt:

| Feld | Wert |
|---|---|
| Run | `36006664670` (`workflow_dispatch`, 2026-09-24T13:35:13Z) |
| Job | `107656461380`, Name `sync` |
| Fehlgeschlagener Schritt | `Sync canonical repositories` (Schritt 4) |
| Übersprungener Schritt | `Push synchronized state` (Schritt 5) |
| Fehlerausgabe | ``error: unknown switch `X'`` |
| Exit-Code | `129` |
| Runner-Git | `git version 2.55.0` |

Der Fehler tritt beim **ersten** Aufruf der Sync-Funktion auf, also bei
`components/atclang`. In keinem der 102 Läufe wurde ein Präfix gepullt; der Push-Schritt
wurde nie erreicht.

Die 42 abgebrochenen Läufe besitzen keinen Job und wurden in der Warteschlange verworfen
(Zeitraum 19.09. bis 21.09.2026, Concurrency-Gruppe `ecosystem-subtree-sync`). Sie sind
keine eigenständigen Befunde; ausgewertet werden die 60 fehlgeschlagenen Läufe.

## 3. Ausführungsfehler

Der Workflow rief git-subtree mit einer Merge-Strategie-Option auf:

```
git subtree pull --prefix="${prefix}" "${repo}" main --no-squash -X theirs -m "sync: ..."
```

`git subtree` (Git 2.39.5 wie 2.55.0) kennt keine Merge-Strategie-Optionen. `-X` wird als
unbekannter Schalter abgelehnt, der Prozess endet mit 129, unter `set -euo pipefail`
beendet das den Schritt.

Reproduktion (lokal, Git 2.39.5, Wegwerf-Repositories):

| Test | Kommando | Ergebnis |
|---|---|---|
| 1 | exakter Befehl ohne `-X`, mit `--no-squash` und `-m` | Erfolg, Inhalt übernommen, Exit 0 |
| 2 | identischer zweiter Lauf | `Already up to date.`, Exit 0 |
| 3 | alter Befehl mit `-X theirs` | ``error: unknown switch `X'`` |
| 4 | Konflikt ohne `-X` | `CONFLICT (content)`, Exit 1, Arbeitsbaum bleibt `UU` |
| 5 | `pull` auf Präfix ohne Subtree-Metadaten | `fatal: refusing to merge unrelated histories`, Exit 128 |

Der Exit 129 ist damit erklärt. Er ist aber **nicht** der Befund: er ist der Auslöser, der
einen tieferliegenden Zustand sichtbar gemacht hat. Die Tests 1 bis 5 zeigen, dass der
Befehl reparierbar ist und dass die Reparatur des Befehls den Zustand nicht behebt.

## 4. Bereits erfolgte Änderungen am Workflow

| Commit | Datum | Änderung | Wirkung |
|---|---|---|---|
| `d915ec326f` | 2026-09-23 | `push: branches: [main]` entfernt, nur noch `workflow_dispatch` | Rekursion verhindert, **automatischer Sync abgeschaltet** |
| `82071eacdf` | 2026-10-10 | `-X theirs` entfernt, Kommentar zur Ursache ergänzt | Exit-129-Defekt im Dateistand behoben |

Daraus folgen zwei Feststellungen:

1. **Der Exit-129-Defekt ist im Dateistand behoben, aber unbelegt.** Seit dem 10.10.2026
   existiert kein Lauf. Es gibt keinen Nachweis, dass der Workflow nach der Änderung
   lauffähig ist.
2. **Der Synchronisationsmechanismus läuft nicht mehr.** Ohne `push`-Auslöser und ohne
   Zeitplan findet kein Sync statt. Der Zustand ist nicht "fehlerhaft synchronisierend",
   sondern "nicht synchronisierend".

Zusätzlich ist der Workflow-Kommentar zu `components/globus-os` überholt: dieses Verzeichnis
existiert seit `3759d78a1d` (14.11.2026, "chore(e4): vendorte globus-os-Kopie entfernen",
504 Dateien) nicht mehr in `components/`. Die Ausschlussbegründung im Workflow beschreibt
einen Zustand, den es nicht mehr gibt.

## 5. Drei unabhängige Blocker

Keiner der drei Blocker ist durch die Reparatur des Git-Befehls zu beheben.

**B1: Unvollständige Zuordnung, 5 von 25 Spiegeln.**
`components/` enthält 25 Verzeichnisse. Nur 5 davon sind als `git subtree` mit voller
Historie importiert und in `MIGRATION_MANIFEST.yaml` mit `source_repo`, `source_commit` und
`commits_imported` belegt:

| Spiegel | Import-Commit | Quelle im Manifest |
|---|---|---|
| `components/atclang` | `2076bcc17f` (17.09.) | `atclang` |
| `components/a-townchain` | `57bcb01fdc` (17.09.) | `a-townchain` |
| `components/atc-shivacore` | `be50bbe4bc` (17.09.) | `atc-shivacore` |
| `components/aurora-ai` | `0150e2078f` (17.09.) | `aurora-ai` |
| `components/genesis-engine` | `db9de82bd8` (17.09.) | `genesis-engine` |

Die übrigen **20** Verzeichnisse wurden am 18.09.2026 mit dem Einzelcommit `a59df9c5e0`
("chore(migration): consolidate organization repositories", 1.125.952 Zeilen) als einfache
Kopien abgelegt. Für sie existiert **kein** Zuordnungsvertrag: kein Eintrag im Manifest,
keine Subtree-Metadaten, keine Aussage über erlaubte oder ausgeschlossene Verzeichnisse.
Die Zuordnung ist heute nur über Namensgleichheit zwischen Verzeichnis und Repository
herstellbar, also implizit und ungeprüft.

**B2: Fehlende Historienkompatibilität ist nicht auf einen Spiegel begrenzt.**
Für alle 5 importierten Spiegel ist Subtree-Metadaten vorhanden (`git-subtree-dir`,
`git-subtree-mainline`, `git-subtree-split`). Die Historienkompatibilität ist damit für
diese 5 formal angelegt, aber seit September **nicht mehr nachgewiesen**: kein Lauf hat
einen `pull` erfolgreich ausgeführt. Für die 20 Kopien existiert überhaupt keine
gemeinsame Historie; ein `pull` auf ein solches Präfix endet nach lokaler Reproduktion
(Test 5) mit `fatal: refusing to merge unrelated histories`, Exit 128. Dieser Fehlermodus
ist im CI **nicht gemessen**, weil der Workflow diese 20 Präfixe nie anfasst.

**B3: Unzulässiger Veröffentlichungsweg.**
`Push synchronized state` führt `git push origin HEAD:main` aus. `main` ist geschützt:
`required_approving_review_count = 1`, `enforce_admins = false`, `allow_force_pushes = false`.
Ein Push mit dem Workflow-Token erfüllt die Review-Anforderung nicht. Erwartet wird
`GH006: Protected branch update failed`, dieselbe Fehlerklasse wie der belegte RC-5.
**Erwartet, nicht gemessen.** Der Direkt-Push widerspricht zusätzlich der PR-Pflicht, die in
diesem Repository gilt.

**B4: Keine Evidenz.**
Der Workflow protokolliert weder Quell-HEAD noch resultierenden Ziel-HEAD, führt keinen
Selbsttest des verwendeten Git-Befehls aus und besitzt keinen Auslöser, der einen Lauf
erzwingt. Es gibt damit keine reproduzierbare Aussage über den Synchronisationszustand.

## 6. SHA-basierte Drift-Analyse

Vergleich der Blob-Mengen: kanonisches Repository auf `main` gegen den gleichnamigen
Spiegelpfad in `a-townchain-ecosystem` auf `main` (`68dca501`). Grundlage sind die
Git-Tree-Objekte beider Seiten, keine Textsuche.

| Spiegel | Quelle | Import | archiviert | Dateien Quelle | Dateien Spiegel | nur Quelle | nur Spiegel | abweichend |
|---|---|---|---|---|---|---|---|---|
| `atclang` | `atclang` | subtree | nein | 142 | 139 | 3 | 0 | 12 |
| `a-townchain` | `a-townchain` | subtree | nein | 11446 | 4101 | 7345 | 0 | 69 |
| `atc-shivacore` | `atc-shivacore` | subtree | nein | 106 | 106 | 0 | 0 | 0 |
| `aurora-ai` | `aurora-ai` | subtree | nein | 556 | 535 | 21 | 0 | 3 |
| `genesis-engine` | `genesis-engine` | subtree | nein | 210 | 210 | 0 | 0 | 8 |
| `a-townchain-os` | `a-townchain-os` | Kopie | nein | 133 | 132 | 1 | 0 | 11 |
| `a-townchain-os-docs` | `a-townchain-os-docs` | Kopie | nein | 5249 | 3823 | 1426 | 0 | 6 |
| `atc-algorithm` | `atc-algorithm` | Kopie | nein | 56 | 54 | 2 | 0 | 1 |
| `atc-compute` | `atc-compute` | Kopie | nein | 46 | 45 | 1 | 0 | 0 |
| `atc-contracts` | `atc-contracts` | Kopie | nein | 128 | 127 | 1 | 0 | 5 |
| `atc-explorer` | `atc-explorer` | Kopie | ja | 70 | 70 | 0 | 0 | 0 |
| `atc-indexer` | `atc-indexer` | Kopie | ja | 59 | 59 | 0 | 0 | 0 |
| `atc-interop` | `atc-interop` | Kopie | ja | 69 | 69 | 0 | 0 | 0 |
| `atc-launchpad` | `atc-launchpad` | Kopie | nein | 46 | 46 | 0 | 0 | 1 |
| `atc-marketplace` | `atc-marketplace` | Kopie | nein | 94 | 94 | 0 | 0 | 4 |
| `atc-mining` | `atc-mining` | Kopie | ja | 48 | 48 | 0 | 0 | 1 |
| `atc-node` | `atc-node` | Kopie | nein | 45 | 45 | 0 | 0 | 1 |
| `atc-oracle` | `atc-oracle` | Kopie | ja | 44 | 44 | 0 | 0 | 0 |
| `atc-sdk` | `atc-sdk` | Kopie | nein | 111 | 111 | 0 | 0 | 3 |
| `atc-standards` | `atc-standards` | Kopie | nein | 2178 | 2160 | 18 | 0 | 32 |
| `atc-storage` | `atc-storage` | Kopie | ja | 49 | 49 | 0 | 0 | 0 |
| `atc-vm` | `atc-vm` | Kopie | nein | 49 | 49 | 0 | 0 | 1 |
| `atc-wallet` | `atc-wallet` | Kopie | ja | 99 | 99 | 0 | 0 | 3 |
| `atc-zkp` | `atc-zkp` | Kopie | nein | 61 | 61 | 0 | 0 | 8 |
| `genesis-chronicles` | `genesis-chronicles` | Kopie | nein | 92 | 92 | 0 | 0 | 1 |

Summe: 8818 Dateien nur in der Quelle, 170 abweichende Blobs, 0 Dateien nur im Spiegel.

Klassifikationsregel, damit die Zahlen nicht überdehnt werden:

- **Belegt abweichend:** Blobs, die auf beiden Seiten existieren und unterschiedliche SHA-1
  haben. 170 über alle 25 Spiegel.
- **Belegt fehlend:** Dateien, die nur in der Quelle existieren. 8818 über alle 25 Spiegel.
- **Nicht entscheidbar:** ob eine fehlende Datei Drift, bewusste Teilspiegelung oder
  absichtlicher Ausschluss ist. Ohne Zuordnungsvertrag ist das aus den Daten nicht
  bestimmbar. Besonders betroffen: die 7345 Dateien von `a-townchain` und die 1426 von
  `a-townchain-os-docs`. Diese Lücken werden als Lücken geführt, **nicht als Drift**.
- **Nicht festgestellt:** Dateien, die nur im Spiegel existieren. Der Wert ist für alle 25
  Spiegel 0.

Belegte Ursache für einen Teil der Abweichungen: der Spiegel enthält umbrella-eigene
Änderungen. Beispiel `components/genesis-engine/modules/atc-genesis-animation/Cargo.toml`
enthält `rust-version = "1.100"`, das kanonische `genesis-engine` nicht (Commit `9f8082dea7`,
14.11.2026, "build(rust): rust-version = 1.100 in eigenstaendigen Manifesten"). Jede
pauschale Überschreibungsstrategie würde diese Änderungen löschen, ohne den Verlust
sichtbar zu machen. `components/` ist damit **kein passiver Quellcode-Spiegel**.

Die Spiegel wurden im Messzeitraum ausschließlich durch manuelle Einzelkorrekturen
aktualisiert (`fix(mirror): atclang auf kanonischen Stand angleichen`,
`sync(aurora-ai): Mirror auf Kanon e05b172`, `fix(readiness): fehlendes standards/sdk in den
a-townchain-Snapshot uebernehmen`). Der Workflow hat dazu nichts beigetragen.

## 7. Abhängigkeiten zu RC-1, RC-2 und RC-8

RC-14 kann diese Befunde erklären, ist aber **nicht** als deren Ursache klassifiziert. Die
Einstufung als Folgeerscheinung ist erst nach einem konkreten SHA- und Dateivergleich
zulässig und erfolgt nicht in diesem Dokument.

| Befund | Berührungspunkt | Status der Zuordnung |
|---|---|---|
| RC-1 | Importierte Snapshots sind nicht rustfmt-formatiert. Ohne Sync bleibt jede Formatierung im kanonischen Repo folgenlos für das Gate. | OFFEN, Vergleich erforderlich |
| RC-2 | Das Gate prüft 30 Projektpfade einschließlich archivierter Quellrepos (`atc-storage`, `atc-oracle`, `atc-interop`, `atc-mining`). 7 der 25 Spiegel sind archiviert. | OFFEN, Vergleich erforderlich |
| RC-8 | 22 Ruff-Funde in importierten Python-Spiegeln. Ein Fix im kanonischen Repo erreicht das Gate nur bei funktionierendem Sync. | OFFEN, Vergleich erforderlich |

Zulässig ist heute nur die Aussage: RC-14 ist eine **notwendige Randbedingung** für die
dauerhafte Wirksamkeit der Korrekturen aus RC-1, RC-2 und RC-8.

## 8. Korrigierter Q2-Status

Gemessen am 15.12.2026 gegen die tatsächlichen PR- und Repository-Zustände.

| Arbeitspaket | Tatsächlicher Status |
|---|---|
| Q2.1 F401 (RC-11) | **KANONISCH BEHOBEN am 11.12.2026**, `a-townchain` Commit `5fb2d9dc85` ("fix(python): remove unused pytest import from contract registry tests"). Kein neuer Q2-Patch. Der Hub-Spiegel ist veraltet: `components/a-townchain/tools/atc-sc-validator/tests/test_contract_registry_gate.py` enthält weiterhin `import pytest`. Die fehlende Hub-Übernahme ist ein **Synchronisationsproblem** (RC-14), kein offener Fix. `a-townchain#147` bleibt als geschlossene, nicht gemergte historische Referenz geführt. |
| Q2.2 Docs/Vitest-Scope | **OFFEN, reviewfähig.** `a-townchain-os-docs#68` (`fix(vitest): scope root test run, restore docs test gate`) ist offen, 2 Dateien, `+38/-0`, `mergeable_state: blocked`. Reine Testabgrenzung, keine Workflow-Änderung erforderlich. |
| Q2.3 Node/undici | **KANONISCH VORBEREITET, im Hub nicht übernehmbar.** `aurora-ai#69` ist offen, 7 Dateien, `+17/-8`. `a-townchain-ecosystem#281` ist offen mit 53 Dateien und `+2945/-448` und bündelt fremde Änderungen; er ist nicht isoliert und wird nicht als Bündel übernommen. |
| Hub-Übernahme Q2.3 | **WORKFLOW-OWNER ERFORDERLICH.** Die Node-Anpassung im Hub liegt in drei Workflow-Dateien; dem Agenten-Connector fehlt der Scope `workflow`. Zusätzlich von RC-14 abhängig, weil die Übernahme in die Spiegel derzeit keinen Mechanismus hat. |
| RC-14 | **ARCHITEKTUR- UND WORKFLOW-BLOCKER.** Nicht als Workflow-Bug schließbar. |

## 9. Drei Arbeitsphasen statt einer Reparatur

Die Reihenfolge ist bindend. Phase C darf nicht vor A und B beginnen.

| Phase | Aufgabe | Verantwortlichkeit | Austrittskriterium |
|---|---|---|---|
| A | Zuordnungsverträge für 25 Spiegel: Quelle, erlaubte und ausgeschlossene Verzeichnisse, Eigentümer je Datei | Architektur- / Repository-Owner | 25 von 25 Spiegeln mit belegtem Vertrag, archivierte Quellen ausgeschlossen |
| B | Historien- und Ownership-Modell: Subtree-Import, Kopie oder Auflösung des Spiegels; Umgang mit umbrella-eigenen Änderungen | Architektur-Owner | Entscheidung je Spiegel, dokumentiert im ADR |
| C | Branchschutzkonforme Synchronisation: Veröffentlichungsweg, Konfliktstrategie, SHA-Evidenz, Regressionstest | Workflow-Owner | ein Lauf mit Exit 0, protokollierten SHAs und unverändertem `main` außerhalb der freigegebenen Präfixe |

**Vor Phase C wird kein automatischer `git subtree pull`-Workflow aktiviert.** Zuerst muss
feststehen, welche Dateien überhaupt synchronisiert werden dürfen.

Die bisherige Reparatur-Queue wird damit ersetzt:

| alt | neu |
|---|---|
| Q1.1 RC-3 Contract-Test-Workflow | unverändert offen, Workflow-Owner |
| Q1.2 RC-5 Knowledge Indexer | unverändert offen, Workflow-Owner |
| Q1.3 RC-14 Subtree-Sync | **aufgeteilt in Phase A, B, C** |
| Q2.1 `a-townchain-os-docs#68` reviewen | unverändert offen |
| Q2.2 `aurora-ai#69` übernehmen | unverändert offen |
| Q2.3 Hub-Synchronisation | **blockiert durch Phase C** |
| Q2.1 F401 | entfällt als Arbeitspaket, kanonisch erledigt (Abschnitt 8) |

## 10. Abnahmekriterien für die spätere Workflow-Implementierung

Diese Anforderungen gelten für Phase C, nicht für dieses Dokument. Sie sind hier geführt,
damit die Implementierung nicht hinter den bereits erarbeiteten Stand zurückfällt.

| # | Anforderung | Prüfmethode | Stand heute |
|---|---|---|---|
| S1 | Exakte Zuordnung jedes Spiegel-Präfixes zum kanonischen Repository | Vertrag je Präfix, Abgleich gegen die 25 Verzeichnisse | OFFEN, 5 von 25 belegt (B1) |
| S2 | Ausschluss archivierter Quellrepositories | Ausschlussliste mit Begründung je Pfad | OFFEN, 7 der 25 Spiegel sind archiviert, Ausschluss ist nirgends dokumentiert |
| S3 | Konfliktstrategie ohne unkontrolliertes Überschreiben lokaler Änderungen | Konfliktfall erzwingen; umbrella-eigene Änderungen müssen erhalten bleiben | TEILWEISE: `-X theirs` entfernt, Konflikt bricht ab (Exit 1, `UU`). Keine dokumentierte Auflösungsstrategie |
| S4 | Idempotenz wiederholter Synchronisationen | zweiter Lauf ohne Änderung muss Exit 0 liefern | LOKAL REPRODUZIERT, im CI nicht getestet |
| S5 | Keine unkontrollierten Änderungen an `main` | Promotion über Branch und Pull Request statt Direkt-Push | OFFEN, Schritt pusht direkt auf `main` (B3) |
| S6 | SHA-Protokollierung für Quell-HEAD und resultierenden Ziel-HEAD | beide SHAs im Lauf protokollieren und im Ergebnis ausweisen | FEHLT |
| S7 | Regressionstest für den tatsächlich verwendeten Git-Befehl | Test gegen ein Wegwerf-Repository | FEHLT, die Tests 1 bis 5 aus Abschnitt 3 sind als Vorlage verwendbar |

Ausdrücklich festgehalten: `-X theirs` darf **nicht** ersatzlos durch eine andere pauschale
Überschreibungsstrategie ersetzt werden, etwa `--strategy-option=theirs` am Merge, ein
`git checkout --theirs`-Nachlauf oder ein `rsync`-Overlay ohne Konflikterkennung. Grund ist
belegt: der Spiegel enthält umbrella-eigene Änderungen (Abschnitt 6).

## 11. Reparaturauftrag

Adressat der ersten Stufe: Architektur- und Repository-Owner, für Phase A und B. Erst danach
Workflow-Owner, für Phase C, gemeinsam mit RC-3 und RC-5.

Grund für die Trennung: die Korrektur von Phase C liegt ausschließlich in
`.github/workflows/`, und dem Agenten-Connector fehlt der Scope `workflow`. Die
Entscheidungen aus Phase A und B sind keine Workflow-Frage und dürfen nicht an den
Workflow-Owner delegiert werden. Diese Grenze wird nicht umgangen, auch nicht über
Ersatzänderungen an anderen Dateien.

Bis zur Annahme des ADR bleibt RC-14 `BLOCKED`.

## 12. Grenzen der Erhebung

- Die 102 Läufe wurden über die Actions-API erhoben (Läufe, Jobs, Conclusions, Events,
  Branch). Der letzte Lauf wurde im Job-Log im Wortlaut ausgewertet, die übrigen 101 nicht
  einzeln.
- Die Tests 1 bis 5 liefen lokal auf Git 2.39.5 mit Wegwerf-Repositories, nicht auf einem
  Runner mit Git 2.55.0 und nicht gegen die echten Repositories.
- Die Drift-Analyse vergleicht Blob-Mengen auf `main`. Sie sagt nichts über Branches, Tags
  oder Release-Stände.
- Die Zuordnung Quelle zu Spiegel ist über Namensgleichheit angenommen, nicht vertraglich
  belegt. Sie ist damit eine Messgrundlage, kein Nachweis.
- Ob fehlende Dateien Drift oder bewusste Teilspiegelung sind, ist nicht entschieden.
- Für B3 und den 128er-Fehlermodus der 20 Kopien ist der Fehler erwartet, nicht im CI
  gemessen.
- Zeitangaben: Auditzeitpunkt in Ortszeit und UTC getrennt, Läufe in UTC.

## 13. Abnahmekriterien dieses PRs

Dieser PR ist ein Dokumentations-PR. Er darf gemergt werden, sobald
Dokumentationsvalidierung, SHA-Konsistenz und Review erfolgreich sind. Er ist eine
eigenständige Evidenzänderung und wird separat reviewt. Er darf ausdrücklich **nicht** von
der vorherigen Behebung der CI-Befunde abhängig gemacht werden.

Nicht Teil der Abnahme: RC-14 als gelöst zu erklären, RC-1 bis RC-13 zu verändern, PR #286
zu ändern, einen Workflow zu reparieren oder eine Statusänderung im Register vorzunehmen.
Jede Statusänderung erfolgt in einem eigenen PR mit eigenem Lauf und eigener SHA-Bindung.
