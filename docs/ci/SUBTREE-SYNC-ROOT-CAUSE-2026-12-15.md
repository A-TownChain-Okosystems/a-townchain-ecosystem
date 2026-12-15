# Subtree-Sync Root Cause (RC-14) 2026-12-15

**Status:** READ-ONLY / AUDIT EVIDENCE
**Auditzeitpunkt:** 2026-12-15, 20:30 Europe/Berlin (19:30 UTC)
**Repository:** `A-TownChain-Okosystems/a-townchain-ecosystem`
**`main`-HEAD zum Auditzeitpunkt:** `68dca501df7f76696535e074c04efe53d8b54c5a` (08.12.2026)
**Branch:** `docs/ci-subtree-sync-root-cause-2026-12-15`
**Änderungsumfang:** Dokumentation. Eine Datei. Keine Code-, Workflow- oder SSOT-Änderung.

## 1. Zweck und Grenze

Dieses Dokument führt **RC-14** als eigenständigen, systemischen Integrationsbefund. Es
erweitert die Root-Cause-Analyse um einen Mechanismus, der nicht Teil der CI-Gate-Batterie
ist: die organisationsweite Subtree-Synchronisation zwischen den kanonischen Repositories
und den Spiegeln in `components/`.

Verhältnis zum bestehenden Register:

- PR #286 und `docs/ci/CI-ROOT-CAUSE-REGISTER-2026-12-15.md` bleiben **unverändert**.
- Die Nummerierung **RC-1 bis RC-13 bleibt unverändert**. RC-14 ist eine neue
  Ursachenfamilie, keine Nachnummerierung und keine Korrektur bestehender Befunde.
- Die Querverweisung ist bewusst einseitig: dieses Dokument verweist auf das Register,
  das Register wird nicht angepasst.

Nicht enthalten und nicht behauptet:

- keine Reparatur als abgeschlossen,
- keine Einstufung von RC-1, RC-2 oder RC-8 als Folgeerscheinung (siehe Abschnitt 7),
- keine Aussage über Läufe, die nicht gemessen wurden.

CI-Grün bleibt `CI_VERIFIED`, nie `VERIFIED`.

## 2. Befund

Der Workflow `.github/workflows/ecosystem-subtree-sync.yml` hat seit seiner Einführung am
19.09.2026 **keinen einzigen erfolgreichen Lauf**.

| Kennzahl | Wert |
|---|---|
| Läufe gesamt | 102 |
| Erfolgreich | 0 |
| Fehlgeschlagen | 60 |
| Abgebrochen (cancelled) | 42 |
| Erster Lauf | 2026-09-19T07:13:53Z |
| Letzter Lauf | 2026-09-24T13:35:13Z |
| Auslöser der Läufe | 101 `push`, 1 `workflow_dispatch` |
| Branch | 102 mal `main` |
| Läufe seit dem 24.09.2026 | 0 (82 Tage) |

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
`components/atclang`. Damit wurde in keinem der 102 Läufe auch nur ein einziges Präfix
erfolgreich gepullt. Der Abbruch erfolgt vor jeder Inhaltsänderung; der Push-Schritt wurde
in keinem Lauf erreicht.

Die 42 abgebrochenen Läufe besitzen keinen Job und wurden in der Warteschlange verworfen
(Zeitraum 19.09. bis 21.09.2026, Concurrency-Gruppe `ecosystem-subtree-sync`). Sie sind
keine eigenständigen Befunde; ausgewertet werden die 60 fehlgeschlagenen Läufe.

## 3. Ursache

Der Workflow rief git-subtree mit einer Merge-Strategie-Option auf:

```
git subtree pull --prefix="${prefix}" "${repo}" main --no-squash -X theirs -m "sync: ..."
```

`git subtree` (Git 2.39.5 wie 2.55.0) kennt keine Merge-Strategie-Optionen. `-X` wird von
der Usage-Behandlung als unbekannter Schalter abgelehnt, die Usage wird ausgegeben, der
Prozess endet mit 129. Unter `set -euo pipefail` beendet das den Schritt.

Reproduktion des Befunds (lokal, Git 2.39.5, Wegwerf-Repositories):

| Test | Kommando | Ergebnis |
|---|---|---|
| 1 | exakter Befehl ohne `-X`, mit `--no-squash` und `-m` | Erfolg, Inhalt übernommen, Exit 0 |
| 2 | identischer zweiter Lauf | `Already up to date.`, Exit 0 |
| 3 | alter Befehl mit `-X theirs` | ``error: unknown switch `X'`` |
| 4 | Konflikt ohne `-X` | `CONFLICT (content)`, Exit 1, Arbeitsbaum bleibt `UU` |
| 5 | `pull` auf Präfix ohne Subtree-Metadaten | `fatal: refusing to merge unrelated histories`, Exit 128 |

Damit ist die Ursache des Exit 129 eindeutig und der aktuell verwendete Befehlssatz
syntaktisch gültig. Das ist die einzige Teilaussage dieses Dokuments, die als
reproduziert gilt.

## 4. Bereits erfolgte Änderungen am Workflow

Zwei Änderungen sind am `main`-Stand vorhanden und müssen bei der Bewertung mitgeführt
werden:

| Commit | Datum | Änderung | Wirkung |
|---|---|---|---|
| `d915ec326f` | 2026-09-23 | `push: branches: [main]` entfernt, nur noch `workflow_dispatch` | Rekursion verhindert, **automatischer Sync abgeschaltet** |
| `82071eacdf` | 2026-10-10 | `-X theirs` entfernt, Kommentar zur Ursache ergänzt | Exit-129-Defekt im Dateistand behoben |

Daraus folgen zwei Feststellungen, die für die Reparatur entscheidend sind:

1. **Der Exit-129-Defekt ist im Dateistand behoben, aber unbelegt.** Seit dem 10.10.2026
   existiert kein Lauf. Es gibt keinen Nachweis, dass der Workflow nach der Änderung
   überhaupt lauffähig ist. Die Korrektur ist damit formal vorhanden und evidentiell leer.
2. **Der Synchronisationsmechanismus läuft nicht mehr.** Ohne `push`-Auslöser und ohne
   Zeitplan findet kein Sync statt, unabhängig von der Korrektheit des Befehls. Der
   Zustand ist nicht "fehlerhaft synchronisierend", sondern "nicht synchronisierend".

RC-14 ist deshalb nicht mit dem Entfernen eines Parameters erledigt. Das Entfernen von
`-X theirs` hat den Abbruch in einen möglichen Konfliktabbruch verwandelt, ohne eine
Konfliktstrategie, ohne Wiederholbarkeitstest, ohne Auslöser und ohne Nachweis.

## 5. Verbleibende strukturelle Blocker

Gemessen am `main`-Stand `68dca501`:

**B1: Das Mapping deckt 5 von 25 Spiegeln ab.**
`components/` enthält 25 Verzeichnisse. Der Workflow synchronisiert
`components/atclang`, `components/a-townchain`, `components/atc-shivacore`,
`components/aurora-ai`, `components/genesis-engine`. Die übrigen 20 Spiegel haben keinen
Mechanismus. Für sie existiert weder eine Zuordnung noch ein dokumentierter Ausschluss.

**B2: `components/a-townchain` hat keine Subtree-Historie.**
In der Pfad-Historie von `components/a-townchain` (mehr als 100 Commits) findet sich kein
Commit mit `git-subtree-dir: components/a-townchain`. Für die vier übrigen Präfixe ist
Subtree-Metadaten vorhanden (`components/atclang` `2076bcc17f`, `components/atc-shivacore`
`be50bbe4bc`, `components/aurora-ai` `0150e2078f`, `components/genesis-engine`
`db9de82bd8`, jeweils 2026-09-17). Ein `subtree pull` auf ein Präfix ohne Subtree-Historie
endet nach lokaler Reproduktion (Test 5) mit `fatal: refusing to merge unrelated histories`,
Exit 128. Derselbe Fehlermodus ist für `components/globus-os` bereits im Workflow-Kommentar
dokumentiert. Für `components/a-townchain` ist das **erwartet, nicht gemessen** und muss vor
einer Freigabe gemessen werden.

**B3: Der Push-Schritt ist unter Branchschutz strukturell nicht ausführbar.**
`Push synchronized state` führt `git push origin HEAD:main` aus. `main` ist geschützt:
`required_approving_review_count = 1`, `enforce_admins = false`, `allow_force_pushes = false`.
Ein Push mit dem Workflow-Token erfüllt die Review-Anforderung nicht. Erwartet wird
`GH006: Protected branch update failed`, dieselbe Fehlerklasse wie der belegte RC-5.
**Erwartet, nicht gemessen.** Zusätzlich widerspricht ein Direkt-Push auf `main` der
PR-Pflicht, die für dieses Repository gilt.

**B4: Keine SHA-Protokollierung, kein Regressionstest, kein Auslöser.**
Der Workflow protokolliert weder Quell-HEAD noch resultierenden Ziel-HEAD, führt keinen
Selbsttest des verwendeten Git-Befehls aus und besitzt keinen Auslöser, der einen Lauf
erzwingt.

## 6. SHA-basierte Drift-Analyse

Vergleich der Blob-Mengen: kanonisches Repository auf `main` gegen den Spiegelpfad in
`a-townchain-ecosystem` auf `main` (`68dca501`). Grundlage sind die Git-Tree-Objekte
beider Seiten, keine Textsuche.

| Präfix | Kanonischer HEAD | Letzter Pfad-Commit im Spiegel | Dateien kanonisch | Dateien Spiegel | nur kanonisch | nur Spiegel | abweichende Blobs |
|---|---|---|---|---|---|---|---|
| `components/atclang` | `d27766782c` (08.12.) | `50d1f7653a` (09.11.) | 142 | 139 | 3 | 0 | 12 |
| `components/a-townchain` | `43815cc87a` (11.12.) | `ca8efe8912` (17.11.) | 11446 | 4101 | 7345 | 0 | 69 |
| `components/atc-shivacore` | `d817de2dec` (08.11.) | `b1364fa844` (09.11.) | 106 | 106 | 0 | 0 | 0 |
| `components/aurora-ai` | `e05b172b9f` (23.11.) | `19e1f4a766` (07.12.) | 556 | 535 | 21 | 0 | 3 |
| `components/genesis-engine` | `3c2be8c11c` (23.10.) | `9f8082dea7` (14.11.) | 210 | 210 | 0 | 0 | 8 |

Klassifikationsregel, damit die Zahlen nicht überdehnt werden:

- **Belegt abweichend:** Blobs, die auf beiden Seiten existieren und unterschiedliche
  SHA-1 haben. Das sind 12 (atclang), 69 (a-townchain), 3 (aurora-ai), 8 (genesis-engine),
  0 (atc-shivacore).
- **Belegt fehlend:** Dateien, die nur kanonisch existieren. 3, 7345, 0, 21, 0.
- **Nicht entscheidbar:** ob die 7345 nur-kanonischen Dateien von `a-townchain` Drift oder
  bewusste Teilspiegelung sind. Ohne Zuordnungsvertrag ist das aus den Daten nicht
  bestimmbar. Diese Lücke wird hier als Lücke geführt, nicht als Befund.
- **Nicht festgestellt:** Dateien, die nur im Spiegel existieren. Der Wert ist für alle
  fünf Präfixe 0.

Belegte Ursache für mindestens einen Teil der Abweichungen: der Spiegel enthält
umbrella-eigene Änderungen. Beispiel `components/genesis-engine/modules/atc-genesis-animation/Cargo.toml`
enthält `rust-version = "1.100"`, das kanonische `genesis-engine` nicht (Commit
`9f8082dea7`, 14.11.2026, "build(rust): rust-version = 1.100 in eigenstaendigen
Manifesten"). Jede pauschale Überschreibungsstrategie würde diese Änderungen löschen.
Das ist der sachliche Grund, warum `-X theirs` nicht durch eine andere Pauschale ersetzt
werden darf.

Die Spiegel wurden im Messzeitraum ausschließlich durch manuelle Einzelkorrekturen
aktualisiert (`fix(mirror): atclang auf kanonischen Stand angleichen`,
`sync(aurora-ai): Mirror auf Kanon e05b172`, `fix(readiness): fehlendes standards/sdk in
den a-townchain-Snapshot uebernehmen`). Der Workflow hat dazu nichts beigetragen.

## 7. Abhängigkeiten zu RC-1, RC-2 und RC-8

RC-14 kann diese Befunde erklären, ist aber **nicht** als deren Ursache klassifiziert. Die
Einstufung als Folgeerscheinung ist erst nach einem konkreten SHA- und Dateivergleich
zulässig und erfolgt nicht in diesem Dokument.

| Befund | Berührungspunkt | Status der Zuordnung |
|---|---|---|
| RC-1 | Importierte Snapshots sind nicht rustfmt-formatiert. Ohne Sync bleibt jede Formatierung im kanonischen Repo folgenlos für das Gate. | OFFEN, Vergleich erforderlich |
| RC-2 | Das Gate prüft 30 Projektpfade einschließlich archivierter Quellrepos (`atc-storage`, `atc-oracle`, `atc-interop`, `atc-mining`). Ein Sync ohne Ausschlussregel würde archivierte Spiegel weiter mitschleppen. | OFFEN, Vergleich erforderlich |
| RC-8 | 22 Ruff-Funde in importierten Python-Spiegeln. Ein Fix im kanonischen Repo erreicht das Gate nur bei funktionierendem Sync. | OFFEN, Vergleich erforderlich |

Zulässig ist heute nur die Aussage: RC-14 ist eine **notwendige Randbedingung** für die
dauerhafte Wirksamkeit der Korrekturen aus RC-1, RC-2 und RC-8. Nicht zulässig ist die
Aussage, RC-14 sei deren Ursache.

## 8. Korrigierter Q2-Status

Gemessen am 15.12.2026 gegen die tatsächlichen PR-Zustände.

| Arbeitspaket | Tatsächlicher Status |
|---|---|
| Q2.1 F401 (RC-11) | **NICHT IMPLEMENTIERT.** `a-townchain#147` (`fix(lint): remove unused pytest import`) ist am 10.12.2026 geschlossen und nicht gemergt, 1 Datei, `+0/-1`. Erforderlich ist ein neuer Ein-Zeilen-PR im kanonischen `a-townchain`; die Wirkung im Ecosystem-Gate setzt zusätzlich eine Spiegelaktualisierung voraus, also RC-14. |
| Q2.2 Docs/Vitest-Scope | **OFFEN, reviewfähig.** `a-townchain-os-docs#68` (`fix(vitest): scope root test run, restore docs test gate`) ist offen, 2 Dateien, `+38/-0`, `mergeable_state: blocked`. Reine Testabgrenzung, keine Workflow-Änderung erforderlich. |
| Q2.3 Node/undici | **KANONISCH VORBEREITET, im Hub nicht übernehmbar.** `aurora-ai#69` (`fix(ci): align Aurora Node runtime with locked dependencies`) ist offen, 7 Dateien, `+17/-8`. `a-townchain-ecosystem#281` ist offen mit 53 Dateien und `+2945/-448` und bündelt fremde Änderungen; er darf nicht als Reparatur übernommen werden. |
| Hub-Übernahme Q2.3 | **WORKFLOW-OWNER ERFORDERLICH.** Die Node-Anpassung im Hub liegt in drei Workflow-Dateien. Dem Agenten-Connector fehlt der Scope `workflow`. |
| RC-14 Subtree-Sync | **WORKFLOW-OWNER ERFORDERLICH.** Korrektur ausschließlich in `.github/workflows/ecosystem-subtree-sync.yml`. |

## 9. Reparaturpriorität

Abhängigkeitssortiert. Q1 blockiert die Wirksamkeit aller inhaltlichen Korrekturen.

| ID | Arbeitspaket | Abhängigkeit |
|---|---|---|
| Q1.1 | RC-3: Contract-Test-Workflow korrigieren | keine |
| Q1.2 | RC-5: Knowledge Indexer auf zulässigen Veröffentlichungsmechanismus umstellen | keine |
| Q1.3 | RC-14: Subtree-Synchronisation reparieren | Branchschutz-Entscheidung (B3), Subtree-Historie (B2) |
| Q2.1 | `a-townchain-os-docs#68` reviewen und abnehmen | keine |
| Q2.2 | `aurora-ai#69` als kanonische Node-Version übernehmen | keine |
| Q2.3 | Hub-Synchronisation: Spiegel nach erfolgreicher Workflow-Reparatur kontrolliert aktualisieren | Q1.3 |

`a-townchain-ecosystem#281` wird in dieser Reihenfolge nicht als Bündel geführt. Die
Node-Anpassung wird aus Q2.2 heraus einzeln übernommen, unabhängig von den 53 Dateien.

## 10. Sicherheitsanforderungen an den Workflow-Fix

Der Fix darf nicht nur den ungültigen Parameter entfernen. Jede Anforderung ist mit
Prüfmethode und heutigem Stand geführt.

| # | Anforderung | Prüfmethode | Stand heute |
|---|---|---|---|
| S1 | Exakte Zuordnung jedes Subtree-Präfixes zum kanonischen Repository | Mapping-Tabelle Präfix zu Repository, Abgleich gegen die 25 Verzeichnisse in `components/` | OFFEN, 5 von 25 zugeordnet (B1) |
| S2 | Ausschluss archivierter Quellrepositories | Ausschlussliste mit Begründung je Pfad; Abgleich gegen `archived` der Quellrepos | OFFEN, 7 der 25 Spiegel sind archiviert (`atc-explorer`, `atc-indexer`, `atc-interop`, `atc-mining`, `atc-oracle`, `atc-storage`, `atc-wallet`), Ausschluss ist nirgends dokumentiert |
| S3 | Konfliktstrategie ohne unkontrolliertes Überschreiben lokaler Änderungen | Konfliktfall erzwingen, Verhalten und Abbruchzustand prüfen; umbrella-eigene Änderungen müssen erhalten bleiben | TEILWEISE: `-X theirs` entfernt, Konflikt bricht ab (lokal reproduziert, Exit 1, `UU`). Keine dokumentierte Auflösungsstrategie, keine Vorprüfung gegen umbrella-eigene Änderungen |
| S4 | Idempotenz wiederholter Synchronisationen | zweiter Lauf ohne Änderung muss Exit 0 liefern | LOKAL REPRODUZIERT (`Already up to date.`, Exit 0), im Workflow nicht getestet |
| S5 | Keine unkontrollierten Änderungen an `main` | Promotion über Branch und Pull Request statt Direkt-Push | OFFEN, Schritt pusht direkt auf `main`; Branchschutz erwartet `GH006` (B3) |
| S6 | SHA-Protokollierung für Quell-HEAD und resultierenden Ziel-HEAD | beide SHAs im Lauf protokollieren und im Ergebnis ausweisen | FEHLT |
| S7 | Regressionstest für den tatsächlich verwendeten Git-Befehl | Test, der den exakten Befehlssatz gegen ein Wegwerf-Repository ausführt | FEHLT, die fünf Reproduktionen aus Abschnitt 3 sind als Vorlage verwendbar |

Ausdrücklich festgehalten: `-X theirs` darf **nicht** ersatzlos durch eine andere pauschale
Überschreibungsstrategie ersetzt werden, etwa `--strategy-option=theirs` am Merge, ein
`git checkout --theirs`-Nachlauf oder ein `rsync`-Overlay ohne Konflikterkennung. Grund ist
belegt: der Spiegel enthält umbrella-eigene Änderungen (Abschnitt 6, `rust-version = "1.100"`).
Eine Pauschale würde sie löschen und den Verlust nicht sichtbar machen.

## 11. Reparaturauftrag an Repository-Administration

Adressat: Repository-Administration der Organisation, vertreten durch den Owner. Grund:
die Korrektur liegt ausschließlich in `.github/workflows/`, und dem Agenten-Connector fehlt
der Scope `workflow`. Diese Grenze wird nicht umgangen, auch nicht über Ersatzänderungen an
anderen Dateien oder über Dritte.

Gegenstand des Auftrags, gemeinsam mit RC-3 (Q1.1) und RC-5 (Q1.2):

1. Subtree-Mapping vollständig definieren, mit Ausschlussliste für archivierte Quellrepos (S1, S2).
2. Entscheidung zum Branchschutz: Promotion über PR, oder dokumentierte, eng begrenzte
   Ausnahme für einen Sync-Automaten (S5).
3. Konfliktstrategie festlegen, die umbrella-eigene Änderungen erhält (S3).
4. Auslöser wiederherstellen, ohne die Rekursion vom 19.09. bis 23.09. erneut zu erzeugen.
5. SHA-Protokollierung und Regressionstest ergänzen (S6, S7).
6. Erster Nachweis: ein Lauf mit Exit 0, protokollierten SHAs und unverändertem
   `main`-Baum außerhalb der synchronisierten Präfixe.

Bis zur Owner-Entscheidung bleibt RC-14 `BLOCKED`.

## 12. Grenzen der Erhebung

- Die 102 Läufe wurden über die Actions-API des Repositories erhoben (Läufe, Jobs,
  Conclusions, Events, Branch). Der letzte Lauf wurde im Job-Log im Wortlaut ausgewertet.
  Die übrigen 101 Läufe wurden nicht einzeln im Log gelesen; ihre Conclusions stammen aus
  der API.
- Die Tests 1 bis 5 aus Abschnitt 3 liefen lokal auf Git 2.39.5 mit Wegwerf-Repositories,
  nicht auf einem Runner mit Git 2.55.0 und nicht gegen die echten Repositories.
- Die Drift-Analyse vergleicht Blob-Mengen auf `main`. Sie sagt nichts über Branches,
  Tags oder Release-Stände.
- Ob die 7345 nur-kanonischen Dateien von `a-townchain` Drift sind, ist nicht entschieden.
- Für B2 und B3 ist der Fehlermodus erwartet, nicht gemessen.
- Zeitangaben: Auditzeitpunkt in Ortszeit und UTC getrennt, Läufe in UTC.

## 13. Abnahmekriterien dieses PRs

Dieser PR ist ein Dokumentations-PR. Er darf gemergt werden, sobald
Dokumentationsvalidierung, SHA-Konsistenz und Review erfolgreich sind. Er darf
ausdrücklich **nicht** von der vorherigen Behebung der CI-Befunde abhängig gemacht werden.

Nicht Teil der Abnahme: RC-14 als gelöst zu erklären, RC-1 bis RC-13 zu verändern, PR #286
zu ändern oder eine Statusänderung im Register vorzunehmen. Jede Statusänderung erfolgt in
einem eigenen PR mit eigenem Lauf und eigener SHA-Bindung.
