# ADR-0002: ATC-ECOSYSTEM-SUBTREE-SYNC-001

**Canonical Source Mapping, Mirror Ownership and Synchronization Policy**

- **Status:** Proposed. **D1, D4 und D6 sind am 15.12.2026 durch Owner-Direktive
  entschieden.** D2, D3, D5, D7 und D8 bleiben offen. Die Annahme des ADR als Ganzes
  (Status `Accepted`) ist damit ausdrücklich **nicht** ausgesprochen.
- **Entscheider:** Owner
- **Datum:** 2026-12-15
- **Evidenz:** `docs/ci/SUBTREE-SYNC-ROOT-CAUSE-2026-12-15.md` (PR #287, RC-14)
- **Verhältnis zu ADR-0001:** Klausel 2 (Sync-Kommando) wird durch D4, D5 und D6 ersetzt,
  sobald der ADR als Ganzes angenommen ist. Bis dahin bleibt ADR-0001 formal gültig und
  faktisch nicht ausführbar.
- **Geltungsbereich:** `a-townchain-ecosystem`, Verzeichnis `components/`, sowie alle
  Mechanismen, die Inhalte aus kanonischen Repositories dorthin übertragen.

## 1. Kontext

ADR-0001 hat am 17.09.2026 fünf Komponenten-Repositories als `git subtree` mit voller
Historie importiert und den Sync über
`git subtree pull --prefix=components/<name> <repo> main` festgelegt. Der zugehörige
Workflow hat seit seiner Einführung **keinen erfolgreichen Lauf** (102 Läufe, 0 erfolgreich,
letzter Lauf 24.09.2026). Der auslösende Fehler war ein ungültiger Parameter, der am
10.10.2026 entfernt wurde. Seitdem existiert kein Lauf mehr, weil der Auslöser am 23.09.2026
entfernt wurde.

Die Messung am Stand `68dca501` zeigt, dass die Reparatur des Kommandos den Zustand nicht
behebt. Es liegen drei unabhängige Blocker vor:

1. **Zuordnung:** 25 Spiegel in `components/`. 5 sind als `git subtree` importiert und im
   `MIGRATION_MANIFEST.yaml` mit Quelle, Quell-Commit und Commit-Anzahl belegt. 20 wurden am
   18.09.2026 in einem Einzelcommit als einfache Kopien abgelegt, ohne Vertrag, ohne
   Historienbezug, ohne Aussage über erlaubte Verzeichnisse.
2. **Historien und Ownership:** `components/` ist kein passiver Quellcode-Spiegel. Belegt:
   `components/genesis-engine/modules/atc-genesis-animation/Cargo.toml` enthält
   `rust-version = "1.100"`, das kanonische Repository nicht.
3. **Veröffentlichung:** Der Push-Schritt `git push origin HEAD:main` kollidiert mit dem
   Branchschutz (`required_approving_review_count = 1`). Derselbe Fehlermodus ist bei RC-5
   belegt (`GH006`).

**Messgrundlage, dauerhaft zu berücksichtigen.** Die Blob-Analyse über alle 25 Spiegel
ergibt 8818 Dateien nur in den Quellen, 170 abweichende Blobs und 0 Dateien ausschließlich im
Spiegel. Diese Zahlen sind keine Drift-Aussage: 8818 Dateien nur in den Quellen sind **nicht
automatisch Drift**, sie können bewusste Teilspiegelung oder Ausschluss sein. Die 170
abweichenden Blobs sind konkret zu untersuchen. 7 der 25 Spiegel stammen aus archivierten
Quellrepositories.

## 2. Grundsatz

> Kein automatischer Repository-Sync ohne nachgewiesene Source-Zuordnung, geklärte
> Datei-Ownership und reproduzierbare SHA-Evidenz.

Fehlt eine der drei Voraussetzungen, wird **nicht** synchronisiert.

## 3. Leitsätze

- **Standalone First, Native Implementation, Ecosystem Second.** Die Entwicklung findet in
  den kanonischen Repositories statt. Der Umbrella integriert, er implementiert nicht.
- **Keine zweite Implementierung und keine parallele SSOT.** Eine Wahrheit je
  Funktionalität gilt auch für die Zuordnung: ein Spiegel, eine Quelle, eine Autorität.
- **Keine automatische Synchronisation ohne nachgewiesenen Vertrag.**
- **Die Annahme dieses ADR ist keine Freigabe zur Workflow-Änderung.** Sie ist die
  Voraussetzung dafür, dass eine Workflow-Änderung überhaupt beantragt werden darf.

## 4. Entscheidungspunkte

### D1: Mapping-Autorität

**Status: ENTSCHIEDEN (Owner, 15.12.2026).**

Eine zentrale, versionierte Mapping-Datei im `a-townchain-ecosystem` ist die technische
Autorität für die Spiegelzuordnung. Jeder Spiegel erhält **genau eine** explizite
Canonical-Source-Zuordnung mit mindestens diesen Feldern:

| Feld | Inhalt |
|---|---|
| `source_repository` | kanonisches Repository, Organisation und Name |
| `default_branch` | Default-Branch der Quelle |
| `source_path` | Pfad in der Quelle |
| `target_path` | Zielpfad im Umbrella, zum Beispiel `components/<name>` |
| `source_head_sha` | gebundene Quell-SHA des letzten belegten Stands |
| `sync_model` | `SUBTREE_FULL_HISTORY`, `LEGACY_COPY`, `EXCLUDED` oder `BLOCKED` |
| `history_status` | belegt, nicht belegt oder nicht vorhanden |
| `file_ownership` | Muster und Dateien, die dem Umbrella gehören |
| `exclusions` | Pfade, die nicht synchronisiert werden |
| `repository_owner` | verantwortlicher Repository-Owner |

Festlegungen:

- Das Mapping ist die technische Autorität. Workflow-Konfigurationen lesen das Mapping und
  definieren **keine eigene** Zuordnung.
- `atc-standards` bleibt normative SSOT für Standards und Architekturvorgaben. Das Mapping
  regelt Spiegelzuordnung, nicht Normativität.
- Das bestehende `MIGRATION_MANIFEST.yaml` wird **nicht** zu einer zweiten
  Mapping-Autorität ausgebaut. Es bleibt Import-Historie und Beleg.
- Fehlervermeidung: Manifest, Mapping-Datei und Workflow-Konfiguration dürfen nicht
  unabhängig voneinander dieselbe Zuordnung definieren.
- Unbekannte oder widersprüchliche Zuordnungen führen zu `BLOCKED`, **niemals** zu
  automatischer Auflösung.

### D2: Erlaubte und ausgeschlossene Verzeichnisse

**Status: OFFEN.**

Zu entscheiden ist mindestens: `.github/workflows/`, Build-Artefakte (`target/`, `dist/`,
`node_modules/`), generierte Register (`FILE_REGISTER.md`, Kataloge), Archiv- und
Legacy-Verzeichnisse, Secrets-Dateien. Die Ausschlussfelder aus D1 (`exclusions`) sind ohne
diese Entscheidung nicht befüllbar.

### D3: Umbrella-eigene Änderungen

**Status: OFFEN.**

Zu entscheiden ist, wie Änderungen, die nur im Umbrella existieren, identifizierbar und
erhalten bleiben. Der belegte Fall `rust-version = "1.100"` zeigt, dass solche Änderungen
existieren und derzeit nicht verzeichnet sind. Ohne diese Entscheidung ist das Feld
`file_ownership` aus D1 nicht befüllbar.

### D4: Historienmodell für 5 Importe und 20 Kopien

**Status: ENTSCHIEDEN (Owner, 15.12.2026).**

**Historie erhalten, nicht künstlich rekonstruieren.**

| Bestand | Entscheidung |
|---|---|
| 5 echte Subtree-Importe | Historie und Import-Metadaten erhalten |
| 20 einfache Kopien | Als `LEGACY_COPY` klassifizieren |
| 7 Kopien aus archivierten Quellen | `BLOCKED` bis zur expliziten Owner-Entscheidung |
| Fehlender Historiennachweis | Keine automatische Pull-Freigabe |

Für die 20 Kopien gilt:

- Kein künstlicher Import-Commit.
- Keine nachträgliche Behauptung einer vorhandenen Subtree-Historie.
- Keine pauschale Löschung oder Überschreibung.
- Migration nur nach Prüfung von Ownership, Drift und Quellhistorie.
- Bis zur Migration ausschließlich kontrollierte Bestandsführung.

Die fünf importierten Spiegel sind ebenfalls **nicht automatisch
synchronisationsfähig**: seit September fehlt ein erfolgreicher Pull als Betriebsnachweis.

`LEGACY_COPY` ist zunächst ein historischer Zustand, **kein** dauerhaft akzeptierter
Synchronisationsvertrag.

### D5: Konfliktstrategie

**Status: OFFEN.**

Zu entscheiden ist, was passiert, wenn Quelle und Spiegel dieselbe Datei unterschiedlich
enthalten. Ausgeschlossen ist eine pauschale Bevorzugung einer Seite: `-X theirs` darf nicht
ersatzlos durch eine andere Pauschale ersetzt werden (`--strategy-option=theirs`,
`git checkout --theirs`, `rsync`-Overlay ohne Konflikterkennung). Nicht aufgelöste
Ownership-Konflikte dürfen nicht zu einem Sync führen.

### D6: Veröffentlichungsweg

**Status: ENTSCHIEDEN (Owner, 15.12.2026).**

**PR-basierte Veröffentlichung unter Beibehaltung des Branchschutzes.** Verbindlicher Ablauf:

1. Source-HEAD und Target-HEAD erfassen.
2. Synchronisationsänderung reproduzierbar erzeugen.
3. Datei-Ownership und Konflikte prüfen.
4. SHA-gebundene Evidenz erzeugen.
5. CI- und Governance-Prüfungen ausführen.
6. Änderungen als Pull Request veröffentlichen.
7. Review durch den zuständigen Repository-Owner.
8. Merge ausschließlich über den bestehenden branchgeschützten Weg.

Nicht zulässig:

- Direkte Pushes auf geschützte Default-Branches.
- Pauschale Überschreibung von Zielverzeichnissen.
- Automatisches Merge ohne erforderliche Reviews.
- Sync bei fehlender Source-Zuordnung.
- Sync bei nicht aufgelösten Ownership-Konflikten.

Ein fehlgeschlagener oder nicht reproduzierbarer Lauf muss `BLOCKED` melden.

### D7: SHA-basierte Synchronisationsevidenz

**Status: OFFEN.**

Zu entscheiden ist, welche Evidenz ein Lauf erzeugen muss und wie die Zustände geführt werden.
Mindestens zu protokollieren: Quell-HEAD je Spiegel, Ziel-HEAD vor und nach dem Lauf, Liste
der geänderten Pfade, Konfliktliste, Zustand je Spiegel. Vorgesehen sind die Zustände
`IN_SYNC`, `DRIFT`, `UNMAPPED`, `BLOCKED`, `EXCLUDED`. Ohne diese Entscheidung ist die
Evidenzstufe aus D6 Schritt 4 nicht definiert.

### D8: Verhalten bei fehlender oder veralteter Zuordnung

**Status: OFFEN.**

Zu entscheiden ist das Verhalten, wenn ein Präfix keinen Vertrag hat oder der Vertrag nicht
zur Quelle passt. Der Grundsatz aus Abschnitt 2 legt bereits fest, dass in beiden Fällen
nicht synchronisiert wird. Offen ist die genaue Zustandsführung und Meldung. Namensgleichheit
darf keinen Vertrag ersetzen.

## 5. Entscheidungsstand

| Entscheidung | Festlegung | Status |
|---|---|---|
| D1 | Zentrale Mapping-Datei als technische Autorität | ENTSCHIEDEN 15.12.2026 |
| D2 | Erlaubte und ausgeschlossene Verzeichnisse | OFFEN |
| D3 | Umbrella-eigene Änderungen und Ownership | OFFEN |
| D4 | 5 Importe erhalten, 20 Kopien als `LEGACY_COPY` kontrolliert migrieren | ENTSCHIEDEN 15.12.2026 |
| D5 | Konfliktstrategie | OFFEN |
| D6 | PR-basierte, branchgeschützte Veröffentlichung | ENTSCHIEDEN 15.12.2026 |
| D7 | SHA-basierte Synchronisationsevidenz | OFFEN |
| D8 | Verhalten bei fehlender oder veralteter Zuordnung | OFFEN |

Der ADR bleibt insgesamt `Proposed`. Drei entschiedene Punkte ergeben noch keine
angenommene Richtlinie, weil D2 und D3 die Felder `exclusions` und `file_ownership` aus D1
überhaupt erst befüllbar machen.

## 6. Phasen

Die Reihenfolge ist bindend. Phase C beginnt nicht vor A und B.

| Phase | Aufgabe | Verantwortlichkeit | Austrittskriterium |
|---|---|---|---|
| A | 25 Zuordnungsverträge nach D1 erstellen und validieren. Die 20 Kopien erhalten **keine** automatische Sync-Freigabe. | Architektur- und Repository-Owner | 25 von 25 Verträgen vorhanden und validiert, archivierte Quellen als `EXCLUDED` oder `BLOCKED` geführt |
| B | Historie, Ownership, Konfliktregeln und Migration verbindlich festlegen (D2, D3, D5) | Architektur-Owner | Entscheidungen dokumentiert, Ownership-Register angelegt, Migrationsplan je `LEGACY_COPY` |
| C | Erst danach Workflow-Implementierung, CI-Integration und kontrollierter Betrieb (D6, D7, D8) | Workflow-Owner | ein Lauf mit Exit 0, protokollierten SHAs, unverändertem `main` außerhalb freigegebener Präfixe |

Phase C wird gemeinsam mit RC-3 und RC-5 an den Workflow-Owner adressiert. Phase A und B sind
keine Workflow-Frage und dürfen nicht dorthin delegiert werden.

## 7. Was bis zur Annahme gilt

- **Kein automatischer Sync.** Der Workflow bleibt ohne Auslöser. Er wird nicht repariert und
  nicht aktiviert.
- **Keine Workflow-Änderung.** Auch die drei entschiedenen Punkte sind keine Freigabe für
  einen Eingriff in `.github/workflows/`.
- **Keine pauschale Spiegelbereinigung.** Die 8818 nur in den Quellen vorhandenen Dateien
  werden nicht als Drift behandelt und nicht gelöscht oder überschrieben.
- **Keine Bewertung als Workflow-Bug.** RC-14 bleibt ein Architektur- und Vertragsproblem und
  `BLOCKED`, bis die Richtlinie angenommen ist.
- **Register unverändert.** RC-1 bis RC-13 und PR #286 bleiben unangetastet, keine
  rückwirkende Umnummerierung.
- **Evidenz bleibt Evidenz.** Der Befundbericht `docs/ci/SUBTREE-SYNC-ROOT-CAUSE-2026-12-15.md`
  (PR #287) wird als eigenständige Evidenzänderung separat reviewt.
- **Q2.1 entfällt.** F401 ist kanonisch behoben; RC-14 dokumentiert die fehlende
  Hub-Übernahme.

## 8. Konsequenzen

- Ohne Annahme dieses ADR bleibt der Hub auf dem Stand manueller Einzelkorrekturen. Das ist
  der heutige Zustand und ausdrücklich besser als ein unkontrollierter Sync.
- Mit D1 entsteht Arbeit in Phase A: 25 Verträge, ein Ausschlussfeld je Spiegel und eine
  Ausschlussliste für 7 archivierte Quellen. Diese Arbeit ist Voraussetzung, nicht
  Nebenbedingung.
- Mit D4 bleibt der Hub für 20 Spiegel zunächst reine Bestandsführung. Es gibt dort bis zur
  Migration keinen Mechanismus, der Inhalte überträgt. Das wird nicht als gelöst dargestellt.
- Mit D6 entfällt `git push origin HEAD:main` in jedem Fall. Jede Synchronisation wird zu
  einem reviewpflichtigen PR und damit zu einem Vorgang mit menschlicher Abnahme.
- Die Gates, die über Spiegel laufen (RC-1, RC-2, RC-8), bleiben bis Phase C von manuellen
  Nachbesserungen abhängig. Die Einordnung als Folgeerscheinung von RC-14 bleibt offen, bis
  der SHA- und Dateivergleich vorliegt.

## 9. Offener Entscheidungsbedarf

Vor Phase A sind D2 und D3 zu entscheiden, weil sie die Felder `exclusions` und
`file_ownership` aus D1 befüllen. Vor Phase C sind D5, D7 und D8 zu entscheiden.

1. D2: Welche Verzeichnisse und Dateiklassen sind je Spiegel ausgeschlossen?
2. D3: Wie werden umbrella-eigene Änderungen verzeichnet und geschützt?
3. D5: Welche Konfliktstrategie gilt, und wer entscheidet im Konfliktfall?
4. D7: Welche Zustände und welche Evidenz führt ein Lauf?
5. D8: Wie werden `UNMAPPED` und `BLOCKED` gemeldet und nachgehalten?

Zusätzlich außerhalb dieses ADR: Sollen die 25 Spiegel langfristig bestehen bleiben, wenn das
Monorepo die alleinige Entwicklungsablage ist?
