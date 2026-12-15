# ADR-0002: ATC-ECOSYSTEM-SUBTREE-SYNC-001

**Canonical Source Mapping, Mirror Ownership and Synchronization Policy**

- **Status:** Proposed (Owner-Entscheid ausstehend)
- **Entscheider:** Owner
- **Datum:** 2026-12-15
- **Evidenz:** `docs/ci/SUBTREE-SYNC-ROOT-CAUSE-2026-12-15.md` (PR #287, RC-14)
- **Verhältnis zu ADR-0001:** Klausel 2 (Sync-Kommando) wird durch D4, D5 und D6 ersetzt,
  sobald dieser ADR angenommen ist. Bis dahin bleibt ADR-0001 formal gültig und faktisch
  nicht ausführbar.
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
   `rust-version = "1.100"`, das kanonische Repository nicht. 8818 Dateien existieren nur in
   den Quellen, 170 Blobs weichen ab, 0 Dateien nur im Spiegel. Ohne Ownership-Modell ist
   nicht entscheidbar, was Drift und was bewusste Teilspiegelung ist.
3. **Veröffentlichung:** Der Push-Schritt `git push origin HEAD:main` kollidiert mit dem
   Branchschutz (`required_approving_review_count = 1`). Derselbe Fehlermodus ist bei RC-5
   belegt (`GH006`).

Zusätzlich: 7 der 25 Spiegel verweisen auf archivierte Quellrepositories, ohne dass ein
Ausschluss dokumentiert ist.

Die bisherige Empfehlung, nur den ungültigen Parameter zu entfernen, ist damit überholt. Sie
hätte einen Mechanismus aktiviert, der Inhalte in 25 Spiegel überträgt, deren Zuordnung und
Ownership nicht geklärt sind.

## 2. Grundsatz

> Kein automatischer Repository-Sync ohne nachgewiesene Source-Zuordnung, geklärte
> Datei-Ownership und reproduzierbare SHA-Evidenz.

Dieser Grundsatz ist die Leitregel dieses ADR. Jede Entscheidung unten ist eine Anwendung
davon. Fehlt eine der drei Voraussetzungen, wird **nicht** synchronisiert.

## 3. Entscheidungspunkte

Jeder Punkt ist eine offene Entscheidung des Owners. Die Empfehlung ist als Empfehlung
markiert, nicht als Entscheidung.

### D1: Canonical Source pro Spiegel

**Frage:** Wie wird festgelegt und nachgewiesen, welches Repository die Quelle eines Spiegels
ist?

- **Option A:** Namensgleichheit als Vertrag festschreiben und `MIGRATION_MANIFEST.yaml` auf
  25 Einträge erweitern.
- **Option B:** Eine eigene Mapping-Datei als einzige Autorität (zum Beispiel
  `components.map.yaml`) mit Quelle, erlaubten Verzeichnissen, Ausschlüssen und Eigentümer.
- **Option C:** Spiegel auflösen, kanonische Repositories bleiben alleinige Ablage.

**Empfehlung:** Option B, mit Verweis auf `MIGRATION_MANIFEST.yaml` als Import-Historie.
Namensgleichheit ist heute die einzige Verbindung und damit ungeprüft.

**Auswirkung bei Annahme:** Kein Sync für Präfixe ohne Eintrag (siehe D8).

### D2: Erlaubte und ausgeschlossene Verzeichnisse

**Frage:** Welche Inhalte eines kanonischen Repositories dürfen in den Spiegel übertragen
werden?

Zu entscheiden ist mindestens: `.github/workflows/`, Build-Artefakte (`target/`, `dist/`,
`node_modules/`), generierte Register (`FILE_REGISTER.md`, Kataloge), Archiv- und
Legacy-Verzeichnisse, Secrets-Dateien.

**Empfehlung:** Positivliste je Spiegel, Ausschlüsse explizit und begründet. Generierte
Register und Workflow-Definitionen nicht spiegeln, solange sie im Umbrella eigene Gates
auslösen.

### D3: Umbrella-eigene Änderungen

**Frage:** Wie bleiben Änderungen, die nur im Umbrella existieren, identifizierbar und
erhalten?

- **Option A:** Verbot. Jede Änderung muss im kanonischen Repository erfolgen.
- **Option B:** Ownership-Register je Datei oder Pfadmuster, das umbrella-eigene Inhalte
  ausweist und vom Sync ausnimmt.
- **Option C:** Overlay-Mechanismus mit eigenem Manifest, das die abweichenden Dateien führt.

**Empfehlung:** Option B. Der belegte Fall `rust-version = "1.100"` zeigt, dass
umbrella-eigene Änderungen existieren und derzeit nicht verzeichnet sind. Option C ist eine
mögliche Weiterentwicklung, aber ohne Register nicht prüfbar.

**Auswirkung bei Annahme:** Dateien ohne Eintrag gelten als kanonisch und dürfen überschrieben
werden; Dateien mit Eintrag sind geschützt und ein Konflikt wird gemeldet.

### D4: Historienmodell

**Frage:** Wie werden die 20 Kopien und die 5 Subtree-Importe behandelt?

- **Option A:** Alle 25 als `git subtree` mit voller Historie neu importieren. Vereinheitlicht
  das Modell, erzeugt aber einen großen, einmaligen Umbau.
- **Option B:** 5 Subtree-Importe bleiben, 20 Kopien werden ausdrücklich als "Snapshot ohne
  Historie" deklariert und dürfen nur als Ganzes ersetzt werden, nicht gemerged.
- **Option C:** Spiegel auflösen, Monorepo als alleinige Ablage.

**Empfehlung:** Option B als Zwischenschritt, Option A nur für Spiegel, die künftig aktiv
weiterentwickelt werden. Option C ist eine Grundsatzfrage, die über diesen ADR hinausgeht.

**Auswirkung:** Ein `pull` auf ein Präfix ohne Historie ist unzulässig und muss als Fehler
gemeldet werden, nicht stillschweigend versucht werden.

### D5: Konfliktstrategie

**Frage:** Was passiert, wenn Quelle und Spiegel dieselbe Datei unterschiedlich enthalten?

- **Option A:** Fail-closed. Der Lauf bricht ab, der Konflikt wird berichtet.
- **Option B:** Auflösung nach Ownership: geschützte Dateien bleiben, ungeschützte folgen der
  Quelle.
- **Option C:** Pauschale Bevorzugung einer Seite.

**Empfehlung:** Option B, mit Option A als Rückfall für alle Fälle ohne Ownership-Eintrag.
**Option C ist ausgeschlossen.** `-X theirs` darf nicht ersatzlos durch eine andere Pauschale
ersetzt werden (`--strategy-option=theirs`, `git checkout --theirs`, `rsync`-Overlay ohne
Konflikterkennung).

### D6: Branchschutzkonformer Veröffentlichungsmechanismus

**Frage:** Wie gelangen synchronisierte Inhalte auf `main`?

- **Option A:** Der Sync erzeugt einen Branch und einen Pull Request. Ein Mensch merged.
- **Option B:** Dokumentierte, eng begrenzte Ausnahme für einen Sync-Automaten mit
  nachgewiesenen Pflicht-Checks.
- **Option C:** Kein Automatismus. Sync wird als manueller Vorgang mit PR gefahren.

**Empfehlung:** Option A. Sie erhält den Branchschutz und die PR-Pflicht und ist mit RC-5
konsistent.

**Auswirkung:** `git push origin HEAD:main` entfällt in jedem Fall.

### D7: SHA-basierte Synchronisationsevidenz

**Frage:** Welche Evidenz muss ein Sync-Lauf erzeugen?

Mindestens zu protokollieren und im Ergebnis auszuweisen: Quell-HEAD je Spiegel, Ziel-HEAD vor
und nach dem Lauf, Liste der geänderten Pfade, Konfliktliste, Zustand je Spiegel.

**Empfehlung:** Ein Zustand je Spiegel aus `IN_SYNC`, `DRIFT`, `UNMAPPED`, `BLOCKED`,
`EXCLUDED`, geführt in einem generierten Bericht. `IN_SYNC` nur bei identischen Blob-SHAs für
alle Dateien im Geltungsbereich.

### D8: Verhalten bei fehlender oder veralteter Zuordnung

**Frage:** Was passiert, wenn ein Präfix keinen Vertrag hat oder der Vertrag nicht zum
Repository passt?

**Empfehlung:** Fail-closed und sichtbar. Kein Eintrag bedeutet `UNMAPPED`, es wird nicht
synchronisiert. Ein Eintrag mit nicht mehr existierender Quelle oder abweichendem
Standard-Branch bedeutet `BLOCKED`, der Lauf wird nicht gestartet. Namensgleichheit darf
keinen Vertrag ersetzen. Archivierte Quellrepositories sind `EXCLUDED` mit Begründung.

## 4. Phasen

Die Reihenfolge ist bindend. Phase C beginnt nicht vor A und B.

| Phase | Aufgabe | Verantwortlichkeit | Austrittskriterium |
|---|---|---|---|
| A | Zuordnungsverträge für 25 Spiegel nach D1, D2, D8 | Architektur- und Repository-Owner | 25 von 25 mit Vertrag, archivierte Quellen als `EXCLUDED` |
| B | Historien- und Ownership-Modell nach D3, D4 | Architektur-Owner | Entscheidung je Spiegel, Ownership-Register angelegt |
| C | Synchronisation nach D5, D6, D7: Veröffentlichungsweg, Konfliktstrategie, Evidenz, Regressionstest | Workflow-Owner | ein Lauf mit Exit 0, protokollierten SHAs, unverändertem `main` außerhalb freigegebener Präfixe |

Phase C wird gemeinsam mit RC-3 und RC-5 an den Workflow-Owner adressiert. Phase A und B sind
keine Workflow-Frage und dürfen nicht dorthin delegiert werden.

## 5. Was bis zur Annahme gilt

- **Kein automatischer Sync.** Der Workflow bleibt ohne Auslöser. Er wird nicht repariert und
  nicht aktiviert.
- **Keine pauschale Spiegelbereinigung.** Die 8818 nur in den Quellen vorhandenen Dateien
  werden nicht als Drift behandelt und nicht gelöscht oder überschrieben.
- **Keine Bewertung als Workflow-Bug.** RC-14 bleibt `BLOCKED`, bis dieser ADR angenommen ist.
- **Register unverändert.** RC-1 bis RC-13 und PR #286 bleiben unangetastet, keine
  rückwirkende Umnummerierung.
- **Evidenz bleibt Evidenz.** Der Befundbericht `docs/ci/SUBTREE-SYNC-ROOT-CAUSE-2026-12-15.md`
  wird als eigenständige Evidenzänderung separat reviewt.

## 6. Konsequenzen

- Ohne Annahme dieses ADR bleibt der Hub auf dem Stand manueller Einzelkorrekturen. Das ist
  der heutige Zustand und ausdrücklich besser als ein unkontrollierter Sync.
- Mit Annahme entsteht Arbeit in Phase A: 25 Verträge und eine Ausschlussliste für 7
  archivierte Quellen. Diese Arbeit ist Voraussetzung, nicht Nebenbedingung.
- Die Gates, die über Spiegel laufen (RC-1, RC-2, RC-8), bleiben bis Phase C von manuellen
  Nachbesserungen abhängig. Das wird nicht als gelöst dargestellt.
- Die Einordnung von RC-1, RC-2 und RC-8 als Folgeerscheinung von RC-14 bleibt offen, bis der
  SHA- und Dateivergleich vorliegt.

## 7. Entscheidungsbedarf des Owners

1. D1: Mapping-Datei als Autorität (Option B) oder Manifest-Erweiterung (Option A)?
2. D4: Bleiben 20 Kopien als deklarierte Snapshots (Option B) oder werden alle Spiegel auf
   Subtree umgestellt (Option A)?
3. D6: Sync über PR (Option A) oder dokumentierte Automaten-Ausnahme (Option B)?
4. Grundsatzfrage außerhalb dieses ADR: Sollen die 25 Spiegel langfristig bestehen bleiben,
   wenn das Monorepo die alleinige Entwicklungsablage ist?

Ohne Antwort auf 1 bis 3 kann Phase A nicht beginnen.
