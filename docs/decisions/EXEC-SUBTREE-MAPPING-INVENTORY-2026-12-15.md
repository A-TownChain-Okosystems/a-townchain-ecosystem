# Subtree-Mapping-Inventur 2026-12-15

**Bestandsaufnahme für D2 und D3, read-only**

- **Status:** READ-ONLY / EVIDENCE. Keine Entscheidung, kein Freigabedokument.
- **Datum:** 2026-12-15, 22:50 Europe/Berlin
- **Repository:** `A-TownChain-Okosystems/a-townchain-ecosystem`
- **`main`-HEAD:** `68dca501df7f76696535e074c04efe53d8b54c5a`
- **Bezug:** ADR-0002 `ATC-ECOSYSTEM-SUBTREE-SYNC-001` (PR #288), Evidenzbericht RC-14 (PR #287)
- **Änderungsumfang:** Dokumentation, eine Datei. Keine Änderung an Workflows, Manifesten oder
  Synchronisationsmechanismen.
- **Wirkung auf den ADR:** D2 und D3 bleiben **offen**. Dieses Dokument liefert die Grundlage
  für die Entscheidung, es trifft sie nicht.

## 1. Zweck und Grenze

Phase A braucht für jeden der 25 Spiegel einen individuell prüfbaren Vertrag. Dafür fehlen
zwei Dinge: die tatsächlichen Pfade je Spiegel (D2) und die Zuordnung der Dateien zu Quelle
oder Umbrella (D3).

Dieses Dokument erhebt beides am realen Bestand. Es enthält **keine erfundenen
Standardpfade**: jede genannte Pfadklasse kommt in mindestens einem der 25 Quell-Repositories
tatsächlich vor, und jede Ausschlussempfehlung ist mit einem gemessenen Fall belegt.

Nicht enthalten:

- keine Entscheidung zu D2, D3, D5, D7 oder D8,
- keine Freigabe eines Spiegels für Synchronisation,
- keine Aussage über Dateien, die nicht in den Git-Trees von `main` liegen.

## 2. Messgrundlage

- Vergleich der Git-Tree-Objekte (Blob-SHAs) von `main` in `a-townchain-ecosystem` gegen `main`
  in jedem der 25 gleichnamigen Quell-Repositories, Stand `68dca501`.
- Für jede abweichende Datei: Vergleich des tatsächlichen Inhalts (beide Blobs geladen) und
  Vergleich des letzten Commits, der den Pfad berührt hat, auf beiden Seiten. Daraus ergibt
  sich die Richtung: Quelle neuer (Spiegel veraltet) oder Umbrella neuer (Umbrella-Änderung).
- Vollständigkeit: 25 von 25 Spiegeln, 170 von 170 abweichenden Blobs inhaltlich geprüft.
  Keine Stichprobe.
- Nicht gemessen: Branches außer `main`, Tags, Release-Stände, Dateien außerhalb der Trees.

## 3. D2: Was tatsächlich in den 25 Spiegeln liegt

Dateizahlen und Top-Level-Verzeichnisse auf der Quellseite. Die Verteilung ist sehr
unterschiedlich: `a-townchain` hat 11446 Dateien, `atc-compute` hat 46. Eine pauschale
Verzeichnisregel für alle Spiegel wäre an diesem Bestand falsch.

| Spiegel | Dateien Quelle | Top-Level-Verzeichnisse (Dateien) |
|---|---|---|
| `a-townchain` | 11446 | `docs` 5127, `standards` 2177, `ecosystem` 1263, `components` 904, `apps` 858, `ai` 509, `modules` 208, `tooling` 164 |
| `a-townchain-os` | 133 | `kai-os` 81, `docs` 17, `(Wurzel)` 16, `.github` 9, `.atc` 6, `packaging` 3, `tests` 1 |
| `a-townchain-os-docs` | 5249 | `docs` 3765, `wiki` 865, `aistudio` 245, `modules` 119, `blockchain` 49, `module-docs` 48, `(Wurzel)` 41, `atclang` 32 |
| `atc-algorithm` | 56 | `(Wurzel)` 15, `.github` 10, `specs` 9, `.atc` 6, `docs` 6, `src` 6, `tools` 2, `schemas` 1 |
| `atc-compute` | 46 | `(Wurzel)` 14, `docs` 13, `.github` 10, `.atc` 6, `src` 2, `tests` 1 |
| `atc-contracts` | 128 | `exec_chain` 38, `modules` 35, `(Wurzel)` 20, `.github` 8, `.atc` 7, `contracts` 4, `docs` 4, `standards` 4 |
| `atc-explorer` | 70 | `(Wurzel)` 24, `modules` 24, `src` 7, `.atc` 6, `.github` 5, `docs` 3, `tests` 1 |
| `atc-indexer` | 59 | `modules` 20, `(Wurzel)` 15, `docs` 9, `.github` 8, `.atc` 6, `tests` 1 |
| `atc-interop` | 69 | `modules` 26, `(Wurzel)` 15, `.github` 10, `docs` 10, `.atc` 6, `tests` 1, `tools` 1 |
| `atc-launchpad` | 46 | `(Wurzel)` 17, `.github` 9, `docs` 7, `.atc` 6, `src` 5, `tests` 2 |
| `atc-marketplace` | 94 | `modules` 52, `(Wurzel)` 15, `docs` 12, `.github` 8, `.atc` 6, `tests` 1 |
| `atc-mining` | 48 | `(Wurzel)` 17, `.github` 10, `docs` 9, `.atc` 6, `src` 4, `tests` 1, `tools` 1 |
| `atc-node` | 45 | `(Wurzel)` 14, `.github` 9, `src` 9, `.atc` 6, `docs` 3, `tests` 2, `config` 1, `tools` 1 |
| `atc-oracle` | 44 | `(Wurzel)` 16, `docs` 10, `.github` 9, `.atc` 6, `src` 2, `tests` 1 |
| `atc-sdk` | 111 | `modules` 66, `(Wurzel)` 23, `.github` 7, `.atc` 6, `docs` 4, `typescript` 3, `tests` 2 |
| `atc-shivacore` | 106 | `modules` 37, `docs` 25, `(Wurzel)` 15, `.github` 13, `sdk` 9, `.atc` 6, `tools` 1 |
| `atc-standards` | 2178 | `standards` 1063, `registry` 585, `change-requests` 111, `atc` 104, `tools` 44, `docs` 33, `profiles` 33, `.github` 32 |
| `atc-storage` | 49 | `(Wurzel)` 17, `docs` 12, `.github` 10, `.atc` 6, `src` 2, `tests` 1, `tools` 1 |
| `atc-vm` | 49 | `(Wurzel)` 17, `.github` 11, `.atc` 7, `src` 7, `docs` 4, `tests` 2, `examples` 1 |
| `atc-wallet` | 99 | `modules` 29, `(Wurzel)` 24, `docs` 16, `src` 11, `.github` 10, `.atc` 6, `tests` 1, `tools` 1 |
| `atc-zkp` | 61 | `crates` 21, `(Wurzel)` 16, `.github` 12, `.atc` 6, `docs` 5, `tools` 1 |
| `atclang` | 142 | `crates` 55, `specs` 24, `(Wurzel)` 17, `.github` 15, `docs` 14, `examples` 7, `.atc` 6, `tools` 4 |
| `aurora-ai` | 556 | `modules` 484, `docs` 34, `(Wurzel)` 15, `.github` 8, `.atc` 6, `schemas` 4, `sdk` 2, `tests` 2 |
| `genesis-chronicles` | 92 | `modules` 45, `(Wurzel)` 23, `.github` 7, `.atc` 6, `contracts` 4, `docs` 3, `tests` 2, `api` 1 |
| `genesis-engine` | 210 | `modules` 127, `docs` 36, `(Wurzel)` 15, `.github` 14, `franchise_factory` 11, `.atc` 6, `tools` 1 |

## 4. D2: Tatsächlich vorkommende Pfadklassen

Die Musterprüfung über alle 25 Quell-Trees ergibt:

| Gesuchte Klasse | Vorkommen | Beleg |
|---|---|---|
| Build-Artefakte `target/`, `dist/`, `node_modules/`, `.venv/`, `__pycache__/`, `.next/`, `coverage/` | **nicht vorhanden** | 0 Treffer in 25 Trees |
| `build/` | 2 Dateien | einziger Build-Verzeichnistreffer |
| Secrets `.env`, `id_rsa`, `.pem`, `.key`, `.pfx`, `.npmrc` | **nicht vorhanden** | 0 Treffer |
| `.github/` | in 25 von 25 Spiegeln | 5 bis 32 Dateien je Spiegel |
| `.atc/` Governance-Metadaten | in 25 von 25 Spiegeln | 6 bis 7 Dateien je Spiegel |
| Generierte Register (`FILE_REGISTER*.md`, `STATUS.md`, `CHANGELOG.md`, `MILESTONES.md`, `REALITY_STATUS.md`, `DECISIONS_REGISTER.md`, `ENGINEERING_AUDIT.md`, `AGENT_MANIFEST.md`) | 25 abweichende Dateien in 7 Spiegeln | siehe Abschnitt 7 |
| Lockfiles (`package-lock.json`) | 5 abweichende Dateien in 3 Spiegeln | siehe Abschnitt 7 |
| `registry/` in `atc-standards` | 585 Dateien | normative Registry, SSOT-Rolle |
| Dokumentation | 5127 Dateien allein in `a-townchain/docs` | größte Einzelklasse |

Damit ist eine Aussage möglich, die ohne Messung falsch gewesen wäre: die üblichen
Build-Artefakt-Ausschlüsse sind für diesen Bestand **gegenstandslos**. Wer sie als
Hauptbegründung einer D2-Regel nimmt, schützt nichts. Die realen Konflikte liegen in
`.github/`, `.atc/`, generierten Registern, Lockfiles und in den `Cargo.toml`-Dateien.

## 5. D2: Regeltypen und Vorlage je Pfadklasse

Regeltypen wie vorgeschlagen: `ALLOW`, `EXCLUDE`, `BLOCKED`, `UNMAPPED`. Grundsatz: deny by
default, allow by explicit contract. Die folgende Zuordnung ist eine **Vorlage**, keine
Entscheidung.

| Pfadklasse | Vorlage | Begründung aus dem Bestand |
|---|---|---|
| Quellcode (`src/`, `crates/`, `modules/`, `components/`, `apps/`) | `ALLOW` | 62 abweichende Dateien, davon 58 mit neuerer Quelle. Die übrigen 4 sind Umbrella-Änderungen (2 `Cargo.toml`, 2 in `atc-wallet`) |
| Dokumentation (`docs/`, `wiki/`, `specs/`) | `ALLOW` | 9 abweichende Dokumente, alle mit neuerer Quelle |
| Lockfiles | `ALLOW` oder `EXCLUDE` | 5 abweichende Lockfiles, alle mit neuerer Quelle. Ein Lockfile darf nicht im Umbrella neu erzeugt werden, sonst entsteht eine zweite Abhängigkeitswahrheit |
| `.github/workflows/` | `EXCLUDE` | 8 Workflow-Dateien in `atc-standards` sind **im Umbrella neuer** (09.11. gegen 02.11.). Ein Sync würde die Umbrella-Anpassung überschreiben. Zusätzlich würden Spiegel-Workflows im Umbrella-Kontext ausgeführt |
| `.github/` sonst (`dependabot.yml`, `ai/agent.yaml`) | `EXCLUDE` | 1 Fall im Umbrella neuer (`a-townchain/.github/dependabot.yml`, 14.11.), 1 Fall Quelle neuer (`atc-standards/.github/ai/agent.yaml`) |
| `.atc/` Governance-Metadaten | `BLOCKED` | 1 abweichende Datei mit neuerer Quelle. Ob diese Dateien im Umbrella, in der Quelle oder in beiden gepflegt werden, ist nicht entschieden |
| Generierte Register | `BLOCKED` | 25 abweichende Dateien, 24 mit neuerer Quelle, 1 am selben Tag. Erzeugungsort und Erzeugungszeitpunkt sind nicht geregelt |
| `Cargo.toml` mit Build-Pin | `ALLOW` mit Ownership-Ausnahme | 52 Dateien tragen `rust-version = "1.100"` nur im Umbrella. Ohne Ausnahme würde ein Sync sie entfernen |
| `registry/` in `atc-standards` | `BLOCKED` | normative SSOT, 585 Dateien, 6 davon abweichend und teils generiert (`taxonomy.yaml`, `standard-implementation.yaml`, `registry.lock`, `GENERATED_STATE.md`) |
| Build-Verzeichnis `build/` | `EXCLUDE` | 2 Dateien, einziger tatsächlicher Build-Treffer |

Verbindliche Regeln aus der Vorlage: keine pauschale Freigabe des Repository-Roots, keine
implizite Übernahme neuer Verzeichnisse, überlappende Regeln müssen aufgelöst werden, jede
Allowlist-Änderung braucht Review, nicht klassifizierte Dateien werden nicht synchronisiert.

## 6. D3: Ownership-Kategorien und Belegfälle

Kategorien wie vorgeschlagen: `SOURCE_OWNED`, `UMBRELLA_OWNED`, `SHARED_OWNED`,
`UNASSIGNED`. Die Zuordnung der 170 abweichenden Blobs ergibt folgendes Bild:

| Kategorie | Anzahl | Beleg |
|---|---|---|
| `SOURCE_OWNED` (Quelle neuer, Spiegel veraltet) | 104 | 58 Code, 24 Register, 9 Dokumente, 5 Lockfiles, 3 `package.json`, 3 Workflows, 1 `.github`, 1 `.atc` |
| `UMBRELLA_OWNED` (Umbrella neuer, Änderung existiert nur im Umbrella) | 13 | siehe Abschnitt 7.2 |
| `SHARED_OWNED` (beide Seiten ändern dieselbe Datei) | 52 | `Cargo.toml` mit `rust-version`-Pin: Quelle hält Paketmetadaten, Umbrella hält den Build-Pin |
| `UNASSIGNED` | 1 | `a-townchain/CHANGELOG.md`, beide Seiten am 11.11.2026 |

Belegte Fälle, die eine reine Source-Ownership widerlegen:

- **`atc-wallet/src/lib.rs` und `atc-wallet/src/tx.rs`** sind im Umbrella neuer (14.11. gegen
  18.09.). Das Quell-Repository ist **archiviert**. Die einzige lebende Fassung liegt damit im
  Umbrella. Nach D4 ist der Spiegel `BLOCKED`, nach D3 ist er `UMBRELLA_OWNED`. Beides
  gleichzeitig ist kein Widerspruch, sondern zeigt, dass D4 und D3 zusammen gelesen werden
  müssen.
- **`atc-standards/.github/workflows/*`**: acht Dateien, im Umbrella am 09.11. angepasst, in
  der Quelle am 02.11. zuletzt berührt. Ein Sync würde acht Workflow-Anpassungen entfernen.
- **`a-townchain/ecosystem/integration/Cargo.toml`**: fünf Zeilen, die nur im Umbrella
  existieren, mit dem Hinweis "HINWEIS 14.11.2026" zur Pfad-Dependency. Die Quelle kennt
  diesen Hinweis nicht.
- **`a-townchain/Cargo.toml`**: drei Zeilen nur im Umbrella, vier Zeilen nur in der Quelle. Die
  Wurzel-Manifestdatei wird auf beiden Seiten gepflegt. Sie ist der klarste `SHARED_OWNED`-Fall
  und braucht einen Konfliktvertrag, keinen Pauschalentscheid.

## 7. Die 170 abweichenden Blobs

### 7.1 Übersicht

| Klasse | Anzahl | Quelle neuer (Spiegel veraltet) | Umbrella neuer (Umbrella-Aenderung) |
|---|---|---|---|
| `CODE` | 62 | 58 | 4 |
| `REGISTER_OR_DOC` | 25 | 24 | 0 |
| `DOC` | 9 | 9 | 0 |
| `LOCKFILE` | 5 | 5 | 0 |
| `PACKAGE_JSON` | 3 | 3 | 0 |
| `WORKFLOW` | 11 | 3 | 8 |
| `GITHUB_CONFIG` | 2 | 1 | 1 |
| `ATC_METADATA` | 1 | 1 | 0 |
| `UMBRELLA_BUILD_PIN` | 52 | 0 | 0 |

Richtungsbestimmung: "Quelle neuer" heißt, der letzte Commit, der den Pfad berührt, ist auf
der Quellseite jünger. "Umbrella neuer" heißt, die letzte Änderung liegt im Umbrella.

### 7.2 Alle 13 Umbrella-Änderungen

Diese Dateien existieren in einer Fassung, die nur im Umbrella gepflegt wird. Ein Sync ohne
Ownership-Regel würde sie überschreiben.

| Spiegel | Pfad | Quelle-Commit | Spiegel-Commit | +/- |
|---|---|---|---|---|
| `a-townchain` | `.github/dependabot.yml` | 2026-09-07 | 2026-11-14 | +0/-5 |
| `a-townchain` | `Cargo.toml` | 2026-11-11 | 2026-11-14 | +3/-4 |
| `a-townchain` | `ecosystem/integration/Cargo.toml` | 2026-11-08 | 2026-11-14 | +5/-0 |
| `atc-standards` | `.github/workflows/allocation-gate.yml` | 2026-11-02 | 2026-11-09 | +1/-1 |
| `atc-standards` | `.github/workflows/code-quality-matrix-live.yml` | 2026-11-02 | 2026-11-09 | +1/-1 |
| `atc-standards` | `.github/workflows/code-quality.yml` | 2026-11-02 | 2026-11-09 | +2/-2 |
| `atc-standards` | `.github/workflows/dependency-review.yml` | 2026-11-02 | 2026-11-09 | +1/-1 |
| `atc-standards` | `.github/workflows/maintenance-conformance.yml` | 2026-11-02 | 2026-11-09 | +1/-1 |
| `atc-standards` | `.github/workflows/regenerate-views.yml` | 2026-11-02 | 2026-11-09 | +1/-1 |
| `atc-standards` | `.github/workflows/registry-consistency.yml` | 2026-11-02 | 2026-11-09 | +1/-1 |
| `atc-standards` | `.github/workflows/version-gate.yml` | 2026-11-02 | 2026-11-09 | +1/-1 |
| `atc-wallet` | `src/lib.rs` | 2026-09-18 | 2026-11-14 | +4/-2 |
| `atc-wallet` | `src/tx.rs` | 2026-09-18 | 2026-11-14 | +8/-1 |

### 7.3 Die 52 Build-Pins

`rust-version = "1.100"` ist ausschließlich im Umbrella gesetzt, verteilt über elf Spiegel:

| Spiegel | Verzeichnis | Dateien |
|---|---|---|
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-animation` | 1 (`Cargo.toml`) |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-assets` | 1 (`Cargo.toml`) |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-audio` | 1 (`Cargo.toml`) |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-ecs` | 1 (`Cargo.toml`) |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-physics` | 1 (`Cargo.toml`) |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-platform` | 1 (`Cargo.toml`) |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-renderer` | 1 (`Cargo.toml`) |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-ui` | 1 (`Cargo.toml`) |
| `a-townchain` | `apps/atc-marketplace/modules/atc-assets` | 1 (`Cargo.toml`) |
| `a-townchain` | `apps/atc-marketplace/modules/atc-marketplace` | 1 (`Cargo.toml`) |
| `a-townchain` | `components/zkp/crates/zkp-circuits` | 1 (`Cargo.toml`) |
| `a-townchain` | `components/zkp/crates/zkp-core` | 1 (`Cargo.toml`) |
| `a-townchain` | `components/zkp/crates/zkp-crypto` | 1 (`Cargo.toml`) |
| `a-townchain` | `components/zkp/crates/zkp-prover` | 1 (`Cargo.toml`) |
| `a-townchain` | `components/zkp/crates/zkp-sdk` | 1 (`Cargo.toml`) |
| `a-townchain` | `components/zkp/crates/zkp-verifier` | 1 (`Cargo.toml`) |
| `a-townchain` | `components/zkp/crates/zkp-vm` | 1 (`Cargo.toml`) |
| `a-townchain-os` | `kai-os/ai` | 1 (`Cargo.toml`) |
| `a-townchain-os` | `kai-os/cli` | 1 (`Cargo.toml`) |
| `a-townchain-os` | `kai-os/health` | 1 (`Cargo.toml`) |
| `a-townchain-os` | `kai-os/integration` | 1 (`Cargo.toml`) |
| `a-townchain-os` | `kai-os/keyring` | 1 (`Cargo.toml`) |
| `a-townchain-os` | `kai-os/network` | 1 (`Cargo.toml`) |
| `a-townchain-os` | `kai-os/node` | 1 (`Cargo.toml`) |
| `a-townchain-os` | `kai-os/pkg` | 1 (`Cargo.toml`) |
| `a-townchain-os` | `kai-os/runtime` | 1 (`Cargo.toml`) |
| `a-townchain-os` | `kai-os/state` | 1 (`Cargo.toml`) |
| `a-townchain-os` | `kai-os/syncd` | 1 (`Cargo.toml`) |
| `atc-algorithm` | `(Wurzel)` | 1 (`Cargo.toml`) |
| `atc-marketplace` | `modules/atc-assets` | 1 (`Cargo.toml`) |
| `atc-marketplace` | `modules/atc-marketplace` | 1 (`Cargo.toml`) |
| `atc-mining` | `(Wurzel)` | 1 (`Cargo.toml`) |
| `atc-node` | `(Wurzel)` | 1 (`Cargo.toml`) |
| `atc-sdk` | `modules/atc-cli` | 1 (`Cargo.toml`) |
| `atc-sdk` | `modules/atc-sdk/rust` | 1 (`Cargo.toml`) |
| `atc-vm` | `(Wurzel)` | 1 (`Cargo.toml`) |
| `atc-wallet` | `(Wurzel)` | 1 (`Cargo.toml`) |
| `atc-zkp` | `crates/zkp-circuits` | 1 (`Cargo.toml`) |
| `atc-zkp` | `crates/zkp-core` | 1 (`Cargo.toml`) |
| `atc-zkp` | `crates/zkp-crypto` | 1 (`Cargo.toml`) |
| `atc-zkp` | `crates/zkp-prover` | 1 (`Cargo.toml`) |
| `atc-zkp` | `crates/zkp-sdk` | 1 (`Cargo.toml`) |
| `atc-zkp` | `crates/zkp-verifier` | 1 (`Cargo.toml`) |
| `atc-zkp` | `crates/zkp-vm` | 1 (`Cargo.toml`) |
| `genesis-engine` | `modules/atc-genesis-animation` | 1 (`Cargo.toml`) |
| `genesis-engine` | `modules/atc-genesis-assets` | 1 (`Cargo.toml`) |
| `genesis-engine` | `modules/atc-genesis-audio` | 1 (`Cargo.toml`) |
| `genesis-engine` | `modules/atc-genesis-ecs` | 1 (`Cargo.toml`) |
| `genesis-engine` | `modules/atc-genesis-physics` | 1 (`Cargo.toml`) |
| `genesis-engine` | `modules/atc-genesis-platform` | 1 (`Cargo.toml`) |
| `genesis-engine` | `modules/atc-genesis-renderer` | 1 (`Cargo.toml`) |
| `genesis-engine` | `modules/atc-genesis-ui` | 1 (`Cargo.toml`) |

### 7.4 Ein belegter Fall von normativer Abweichung

Zehn Dateien tragen im Spiegel ein anderes Supply-Cap als die Quelle:

| Datei (Beispiel) | Quelle (kanonisch, neuer) | Spiegel (veraltet) |
|---|---|---|
| `atc-contracts/modules/atc-contracts/atc8300/atc8300.atc` | `360_000_000_000_000_000_000_000_000`, Kommentar "360M ATC; canonical L1 cap" | `21_000_000_000_000_000_000_000_000`, Kommentar "21 Mio ATC" |
| `atc-contracts/governance/governance_contract.atc` | `total_supply = 360...000` | `total_supply = 21...000` |
| `atc-contracts/exec_chain/tests/vectors/t03.json` | `minted_total: 360000000` | `minted_total: 21000000` |

Betroffen sind `atc-contracts` (4 Dateien) und zwei Dubletten innerhalb von `a-townchain`
(`apps/atc-contracts`, `components/contracts`, je 3 Dateien). Die Quelle ist in allen Fällen
jünger (20.11. beziehungsweise 17.11. gegen 18.09. beziehungsweise 09.10. und 10.10.).

Damit ist der Mechanismus belegt, den RC-14 beschreibt: ein Gate, das über den Spiegel läuft,
prüft einen anderen kanonischen Wert als den, der in der Quelle gilt. Das ist kein
Implementierungsfehler, sondern ein veralteter Spiegel. Ob der Wert 360M oder 21M gilt, ist
**nicht** Gegenstand dieses Dokuments und wird hier nicht entschieden.

## 8. Sonderfälle und BLOCKED

| Fall | Umfang | Status | Grund |
|---|---|---|---|
| `atc-explorer`, `atc-indexer`, `atc-interop`, `atc-mining`, `atc-oracle`, `atc-storage`, `atc-wallet` | 7 Spiegel | `BLOCKED` | Quelle archiviert. Nach D4 keine Freigabe ohne Owner-Entscheidung. `atc-wallet` enthält zusätzlich zwei Umbrella-Änderungen |
| `a-townchain` nur in der Quelle | 7345 Dateien | `UNMAPPED` | Ohne Zuordnungsvertrag ist nicht entscheidbar, was bewusste Teilspiegelung ist. Nicht als Drift geführt |
| `a-townchain-os-docs` nur in der Quelle | 1426 Dateien | `UNMAPPED` | gleiche Begründung |
| `atc-standards` `registry/` | 585 Dateien, 6 abweichend | `BLOCKED` | normative SSOT, teils generierte Views (`taxonomy.yaml`, `standard-implementation.yaml`, `registry.lock`, `standards.yaml`) |
| `a-townchain` Dubletten `apps/atc-contracts` und `components/contracts` | 8 abweichende Dateien | `BLOCKED` | dieselbe Datei dreifach im Monorepo. Vor jeder Zuordnung ist zu klären, welche Kopie gilt |

## 9. Vertragsvorlage für die 25 Spiegel

Die Felder aus D1, soweit sie aus dem Bestand belegbar sind. `repository_owner`,
`file_ownership` und `exclusions` bleiben leer beziehungsweise auf Vorlage, weil D2 und D3
offen sind.

| Spiegel | Quelle | Branch | Quell-HEAD | Zielpfad | Sync-Modell | Historie | Archiviert | Abweichend | Status |
|---|---|---|---|---|---|---|---|---|---|
| `a-townchain` | `a-townchain` | main | `43815cc87a` | `components/a-townchain` | SUBTREE_FULL_HISTORY | IMPORTED | nein | 69 | DRIFT |
| `a-townchain-os` | `a-townchain-os` | main | `8dbbb5ddfa` | `components/a-townchain-os` | LEGACY_COPY | NOT_PRESENT | nein | 11 | DRIFT |
| `a-townchain-os-docs` | `a-townchain-os-docs` | main | `a77d811d73` | `components/a-townchain-os-docs` | LEGACY_COPY | NOT_PRESENT | nein | 6 | DRIFT |
| `atc-algorithm` | `atc-algorithm` | main | `f25b433834` | `components/atc-algorithm` | LEGACY_COPY | NOT_PRESENT | nein | 1 | DRIFT |
| `atc-compute` | `atc-compute` | main | `89d833edf3` | `components/atc-compute` | LEGACY_COPY | NOT_PRESENT | nein | 0 | DRIFT |
| `atc-contracts` | `atc-contracts` | main | `72c4fa2742` | `components/atc-contracts` | LEGACY_COPY | NOT_PRESENT | nein | 5 | DRIFT |
| `atc-explorer` | `atc-explorer` | main | `c4da05304f` | `components/atc-explorer` | LEGACY_COPY | NOT_PRESENT | ja | 0 | BLOCKED |
| `atc-indexer` | `atc-indexer` | main | `7f3da49f30` | `components/atc-indexer` | LEGACY_COPY | NOT_PRESENT | ja | 0 | BLOCKED |
| `atc-interop` | `atc-interop` | main | `5905fca022` | `components/atc-interop` | LEGACY_COPY | NOT_PRESENT | ja | 0 | BLOCKED |
| `atc-launchpad` | `atc-launchpad` | main | `83067c0bd1` | `components/atc-launchpad` | LEGACY_COPY | NOT_PRESENT | nein | 1 | DRIFT |
| `atc-marketplace` | `atc-marketplace` | main | `3e5e945cd3` | `components/atc-marketplace` | LEGACY_COPY | NOT_PRESENT | nein | 4 | DRIFT |
| `atc-mining` | `atc-mining` | main | `227f2d7003` | `components/atc-mining` | LEGACY_COPY | NOT_PRESENT | ja | 1 | BLOCKED |
| `atc-node` | `atc-node` | main | `821d049efc` | `components/atc-node` | LEGACY_COPY | NOT_PRESENT | nein | 1 | DRIFT |
| `atc-oracle` | `atc-oracle` | main | `8087d34ddb` | `components/atc-oracle` | LEGACY_COPY | NOT_PRESENT | ja | 0 | BLOCKED |
| `atc-sdk` | `atc-sdk` | main | `d898d77caa` | `components/atc-sdk` | LEGACY_COPY | NOT_PRESENT | nein | 3 | DRIFT |
| `atc-shivacore` | `atc-shivacore` | main | `d817de2dec` | `components/atc-shivacore` | SUBTREE_FULL_HISTORY | IMPORTED | nein | 0 | IN_SYNC |
| `atc-standards` | `atc-standards` | main | `6b814d8415` | `components/atc-standards` | LEGACY_COPY | NOT_PRESENT | nein | 32 | DRIFT |
| `atc-storage` | `atc-storage` | main | `230746c1dc` | `components/atc-storage` | LEGACY_COPY | NOT_PRESENT | ja | 0 | BLOCKED |
| `atc-vm` | `atc-vm` | main | `21132a4935` | `components/atc-vm` | LEGACY_COPY | NOT_PRESENT | nein | 1 | DRIFT |
| `atc-wallet` | `atc-wallet` | main | `812a31d292` | `components/atc-wallet` | LEGACY_COPY | NOT_PRESENT | ja | 3 | BLOCKED |
| `atc-zkp` | `atc-zkp` | main | `40606f1ece` | `components/atc-zkp` | LEGACY_COPY | NOT_PRESENT | nein | 8 | DRIFT |
| `atclang` | `atclang` | main | `d27766782c` | `components/atclang` | SUBTREE_FULL_HISTORY | IMPORTED | nein | 12 | DRIFT |
| `aurora-ai` | `aurora-ai` | main | `e05b172b9f` | `components/aurora-ai` | SUBTREE_FULL_HISTORY | IMPORTED | nein | 3 | DRIFT |
| `genesis-chronicles` | `genesis-chronicles` | main | `361dbc0a9e` | `components/genesis-chronicles` | LEGACY_COPY | NOT_PRESENT | nein | 1 | DRIFT |
| `genesis-engine` | `genesis-engine` | main | `3c2be8c11c` | `components/genesis-engine` | SUBTREE_FULL_HISTORY | IMPORTED | nein | 8 | DRIFT |

Lesart: `SUBTREE_FULL_HISTORY` und `IMPORTED` bezeichnen die fünf Importe vom 17.09.2026 mit
Subtree-Metadaten und Manifest-Eintrag. `LEGACY_COPY` und `NOT_PRESENT` bezeichnen die 20
Kopien aus dem Einzelcommit `a59df9c5e0` vom 18.09.2026.

## 10. Phase-A-Abnahmekriterien

Für jeden Spiegel nachzuweisen, bevor Phase A als abgeschlossen gilt:

| Prüfkriterium | Erwartung | Stand heute |
|---|---|---|
| Source | eindeutiges kanonisches Repository | 25 von 25 über Namensgleichheit, nicht vertraglich |
| Branch | verifizierter Default-Branch | 25 von 25 `main`, per API geprüft |
| Source SHA | konkreter Commit | 25 von 25, Tabelle Abschnitt 9 |
| Zielpfad | eindeutiger Spiegelpfad | 25 von 25 |
| Allowlist | vollständig klassifizierte Pfade | 0 von 25, Vorlage in Abschnitt 5 |
| Exclusions | dokumentierte Ausschlüsse | 0 von 25, Kandidaten in Abschnitt 5 |
| Ownership | jede relevante Datei zugeordnet | 169 von 170 richtungsbestimmt, 1 offen (gleicher Tag) |
| Historie | Import oder Legacy-Copy nachgewiesen | 25 von 25 |
| Owner | verantwortliche Person oder Rolle | 0 von 25 |
| Status | `IN_SYNC`, `DRIFT`, `UNMAPPED`, `BLOCKED`, `EXCLUDED` | vorläufig gesetzt, 0 freigegeben |

Bestand und Freigabe sind getrennt zu lesen: 25 Verträge sind erforderlich, 5 historische
Importe sind zu prüfen, 20 Legacy-Kopien erhalten keine Sync-Freigabe, 7 archivierte Quellen
bleiben `BLOCKED`. Keine dieser Zahlen ist eine Freigabezahl.

## 11. Reihenfolge

1. D2 und D3 auf Basis dieses Dokuments entscheiden.
2. Die entschiedenen Regeln je Spiegel in die Vertragsvorlage eintragen.
3. Die 170 abweichenden Blobs den Ownership-Regeln zuordnen, Ergebnis je Datei.
4. Ungeklärte Fälle als `BLOCKED` dokumentieren, nicht auflösen.
5. Phase A erst nach vollständiger Evidenz abschließen.

Keine Änderung an Workflows, Manifesten oder Synchronisationsmechanismen. PR #286 und #287
bleiben unverändert.

## 12. Grenzen der Erhebung

- Die Richtungsbestimmung nutzt den letzten Commit je Pfad, nicht einen Inhaltsvergleich über
  die gesamte Historie. Sie ist damit eine belastbare, aber keine vollständige Herkunftsanalyse:
  ein Fall, in dem beide Seiten unabhängig dasselbe geändert haben, erscheint als ein
  Richtungsfall.
- Die 52 Build-Pins sind über den Inhalt erkannt (`rust-version`), nicht über einen
  Ownership-Eintrag. Es kann weitere Umbrella-Änderungen geben, die inhaltlich nicht auffallen.
- Nicht geprüft: Dateien, die in beiden Seiten identisch sind, aber in der Quelle nicht mehr
  existieren. Diese erscheinen als "nur im Spiegel" und sind mit 0 gemessen.
- Nicht geprüft: Branches außer `main`.
- Die Zuordnung Quelle zu Spiegel beruht auf Namensgleichheit. Sie ist Messgrundlage, kein
  Vertrag.

## 13. Anhang: vollständige Liste der 170 abweichenden Blobs

| Spiegel | Pfad | Klasse | Richtung | +/- |
|---|---|---|---|---|
| `a-townchain` | `.github/dependabot.yml` | GITHUB_CONFIG | UMBRELLA_NEWER | +0/-5 |
| `a-townchain` | `AGENT_MANIFEST.md` | REGISTER_OR_DOC | SOURCE_NEWER | +2/-2 |
| `a-townchain` | `CHANGELOG.md` | REGISTER_OR_DOC | SAME_DAY | +0/-45 |
| `a-townchain` | `Cargo.toml` | CODE | UMBRELLA_NEWER | +3/-4 |
| `a-townchain` | `FILE_REGISTER.md` | REGISTER_OR_DOC | SOURCE_NEWER | +16/-17 |
| `a-townchain` | `FILE_REGISTER_INDEX.md` | REGISTER_OR_DOC | SOURCE_NEWER | +25/-114 |
| `a-townchain` | `README.md` | REGISTER_OR_DOC | SOURCE_NEWER | +1/-1 |
| `a-townchain` | `STATUS.md` | REGISTER_OR_DOC | SOURCE_NEWER | +1/-20 |
| `a-townchain` | `ai/atclang/CHANGELOG.md` | REGISTER_OR_DOC | SOURCE_NEWER | +0/-18 |
| `a-townchain` | `ai/atclang/FILE_REGISTER.md` | REGISTER_OR_DOC | SOURCE_NEWER | +0/-2 |
| `a-townchain` | `ai/atclang/STATUS.md` | REGISTER_OR_DOC | SOURCE_NEWER | +0/-20 |
| `a-townchain` | `ai/atclang/crates/atc-core/src/lower.rs` | CODE | SOURCE_NEWER | +1/-133 |
| `a-townchain` | `ai/atclang/crates/atc-core/src/main.rs` | CODE | SOURCE_NEWER | +3/-20 |
| `a-townchain` | `ai/atclang/docs/ENGINEERING_AUDIT.md` | REGISTER_OR_DOC | SOURCE_NEWER | +0/-39 |
| `a-townchain` | `ai/genesis-chronicles/tests/test_contract_suite.py` | CODE | SOURCE_NEWER | +5/-3 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-animation/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-assets/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-audio/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-ecs/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-engine/engine/core/ecs.py` | CODE | SOURCE_NEWER | +7/-8 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-engine/engine/main.py` | CODE | SOURCE_NEWER | +1/-2 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-engine/engine/render/renderer2d.py` | CODE | SOURCE_NEWER | +1/-1 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-engine/engine/tests/test_ecs.py` | CODE | SOURCE_NEWER | +2/-4 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-engine/setup.py` | CODE | SOURCE_NEWER | +1/-1 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-physics/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-platform/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-renderer/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `ai/genesis-engine/modules/atc-genesis-ui/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `apps/atc-contracts/exec_chain/tests/t03_atcoin_supply_cap.atc` | CODE | SOURCE_NEWER | +2/-2 |
| `a-townchain` | `apps/atc-contracts/exec_chain/tests/t04_governance_quorum_threshold.atc` | CODE | SOURCE_NEWER | +0/-1 |
| `a-townchain` | `apps/atc-contracts/exec_chain/tests/vectors/t03.json` | CODE | SOURCE_NEWER | +1/-1 |
| `a-townchain` | `apps/atc-contracts/governance/governance_contract.atc` | CODE | SOURCE_NEWER | +1/-1 |
| `a-townchain` | `apps/atc-contracts/modules/atc-contracts/governance/governance_contract.atc` | CODE | SOURCE_NEWER | +1/-1 |
| `a-townchain` | `apps/atc-contracts/setup.py` | CODE | SOURCE_NEWER | +1/-1 |
| `a-townchain` | `apps/atc-explorer/modules/atc-explorer/package.json` | PACKAGE_JSON | SOURCE_NEWER | +5/-5 |
| `a-townchain` | `apps/atc-explorer/package-lock.json` | LOCKFILE | SOURCE_NEWER | +412/-12 |
| `a-townchain` | `apps/atc-explorer/package.json` | PACKAGE_JSON | SOURCE_NEWER | +5/-5 |
| `a-townchain` | `apps/atc-marketplace/modules/atc-assets/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `apps/atc-marketplace/modules/atc-marketplace/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `apps/atc-node/src/gossip.rs` | CODE | SOURCE_NEWER | +200/-16 |
| `a-townchain` | `apps/atc-node/tests/two_node_devnet.rs` | CODE | SOURCE_NEWER | +75/-16 |
| `a-townchain` | `apps/atc-sdk/modules/atc-cli/repl/repl.py` | CODE | SOURCE_NEWER | +3/-3 |
| `a-townchain` | `apps/atc-sdk/modules/atc-cli/setup.py` | CODE | SOURCE_NEWER | +1/-1 |
| `a-townchain` | `apps/atc-sdk/modules/atc-sdk/package-lock.json` | LOCKFILE | SOURCE_NEWER | +0/-25 |
| `a-townchain` | `apps/atc-sdk/package-lock.json` | LOCKFILE | SOURCE_NEWER | +0/-8 |
| `a-townchain` | `components/contracts/exec_chain/tests/t03_atcoin_supply_cap.atc` | CODE | SOURCE_NEWER | +2/-2 |
| `a-townchain` | `components/contracts/exec_chain/tests/t04_governance_quorum_threshold.atc` | CODE | SOURCE_NEWER | +0/-1 |
| `a-townchain` | `components/contracts/exec_chain/tests/vectors/t03.json` | CODE | SOURCE_NEWER | +1/-1 |
| `a-townchain` | `components/contracts/governance/governance_contract.atc` | CODE | SOURCE_NEWER | +1/-1 |
| `a-townchain` | `components/contracts/modules/atc-contracts/governance/governance_contract.atc` | CODE | SOURCE_NEWER | +1/-1 |
| `a-townchain` | `components/exec-admission/src/lib.rs` | CODE | SOURCE_NEWER | +6/-78 |
| `a-townchain` | `components/node/src/chain.rs` | CODE | SOURCE_NEWER | +11/-142 |
| `a-townchain` | `components/node/src/gossip.rs` | CODE | SOURCE_NEWER | +30/-136 |
| `a-townchain` | `components/node/src/lib.rs` | CODE | SOURCE_NEWER | +2/-3 |
| `a-townchain` | `components/node/src/main.rs` | CODE | SOURCE_NEWER | +2/-19 |
| `a-townchain` | `components/node/tests/two_node_devnet.rs` | CODE | SOURCE_NEWER | +1/-17 |
| `a-townchain` | `components/sdk/modules/atc-cli/src/rpc_client.rs` | CODE | SOURCE_NEWER | +0/-12 |
| `a-townchain` | `components/vm/src/artifact.rs` | CODE | SOURCE_NEWER | +102/-526 |
| `a-townchain` | `components/vm/src/lib.rs` | CODE | SOURCE_NEWER | +0/-1 |
| `a-townchain` | `components/vm/src/vm.rs` | CODE | SOURCE_NEWER | +3/-51 |
| `a-townchain` | `components/zkp/crates/zkp-circuits/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `components/zkp/crates/zkp-core/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `components/zkp/crates/zkp-crypto/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `components/zkp/crates/zkp-prover/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `components/zkp/crates/zkp-sdk/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `components/zkp/crates/zkp-verifier/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `components/zkp/crates/zkp-vm/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain` | `ecosystem/integration/Cargo.toml` | CODE | UMBRELLA_NEWER | +5/-0 |
| `a-townchain` | `tools/atc-sc-validator/tests/test_contract_registry_gate.py` | CODE | SOURCE_NEWER | +1/-0 |
| `a-townchain-os` | `kai-os/ai/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain-os` | `kai-os/cli/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain-os` | `kai-os/health/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain-os` | `kai-os/integration/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain-os` | `kai-os/keyring/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain-os` | `kai-os/network/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain-os` | `kai-os/node/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain-os` | `kai-os/pkg/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain-os` | `kai-os/runtime/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain-os` | `kai-os/state/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain-os` | `kai-os/syncd/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `a-townchain-os-docs` | `MILESTONES.md` | REGISTER_OR_DOC | SOURCE_NEWER | +0/-5 |
| `a-townchain-os-docs` | `REALITY_STATUS.md` | REGISTER_OR_DOC | SOURCE_NEWER | +0/-63 |
| `a-townchain-os-docs` | `aistudio/package-lock.json` | LOCKFILE | SOURCE_NEWER | +332/-1096 |
| `a-townchain-os-docs` | `aistudio/package.json` | PACKAGE_JSON | SOURCE_NEWER | +5/-5 |
| `a-townchain-os-docs` | `docs/DECISIONS_REGISTER.md` | REGISTER_OR_DOC | SOURCE_NEWER | +0/-99 |
| `a-townchain-os-docs` | `wiki/kai-os/code/backend/requirements.txt` | REGISTER_OR_DOC | SOURCE_NEWER | +1/-1 |
| `atc-algorithm` | `Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `atc-contracts` | `exec_chain/tests/t03_atcoin_supply_cap.atc` | CODE | SOURCE_NEWER | +2/-2 |
| `atc-contracts` | `exec_chain/tests/vectors/t03.json` | CODE | SOURCE_NEWER | +1/-1 |
| `atc-contracts` | `governance/governance_contract.atc` | CODE | SOURCE_NEWER | +1/-1 |
| `atc-contracts` | `modules/atc-contracts/atc8300/atc8300.atc` | CODE | SOURCE_NEWER | +1/-1 |
| `atc-contracts` | `modules/atc-contracts/governance/governance_contract.atc` | CODE | SOURCE_NEWER | +1/-1 |
| `atc-launchpad` | `README.md` | REGISTER_OR_DOC | SOURCE_NEWER | +2/-2 |
| `atc-marketplace` | `.github/workflows/test-suite.yml` | WORKFLOW | SOURCE_NEWER | +7/-10 |
| `atc-marketplace` | `modules/atc-assets/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `atc-marketplace` | `modules/atc-dex/package-lock.json` | LOCKFILE | SOURCE_NEWER | +3/-3 |
| `atc-marketplace` | `modules/atc-marketplace/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `atc-mining` | `Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +2/-1 |
| `atc-node` | `Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +2/-1 |
| `atc-sdk` | `modules/atc-cli/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `atc-sdk` | `modules/atc-cli/requirements.txt` | REGISTER_OR_DOC | SOURCE_NEWER | +2/-2 |
| `atc-sdk` | `modules/atc-sdk/rust/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `atc-standards` | `.github/ai/agent.yaml` | GITHUB_CONFIG | SOURCE_NEWER | +0/-1 |
| `atc-standards` | `.github/workflows/allocation-gate.yml` | WORKFLOW | UMBRELLA_NEWER | +1/-1 |
| `atc-standards` | `.github/workflows/code-quality-matrix-live.yml` | WORKFLOW | UMBRELLA_NEWER | +1/-1 |
| `atc-standards` | `.github/workflows/code-quality.yml` | WORKFLOW | UMBRELLA_NEWER | +2/-2 |
| `atc-standards` | `.github/workflows/dependency-review.yml` | WORKFLOW | UMBRELLA_NEWER | +1/-1 |
| `atc-standards` | `.github/workflows/maintenance-conformance.yml` | WORKFLOW | UMBRELLA_NEWER | +1/-1 |
| `atc-standards` | `.github/workflows/regenerate-views.yml` | WORKFLOW | UMBRELLA_NEWER | +1/-1 |
| `atc-standards` | `.github/workflows/registry-consistency.yml` | WORKFLOW | UMBRELLA_NEWER | +1/-1 |
| `atc-standards` | `.github/workflows/sdk.yml` | WORKFLOW | SOURCE_NEWER | +1/-1 |
| `atc-standards` | `.github/workflows/version-gate.yml` | WORKFLOW | UMBRELLA_NEWER | +1/-1 |
| `atc-standards` | `AGENT_MANIFEST.md` | REGISTER_OR_DOC | SOURCE_NEWER | +2/-2 |
| `atc-standards` | `FILE_REGISTER.md` | REGISTER_OR_DOC | SOURCE_NEWER | +10/-1352 |
| `atc-standards` | `INDEX.md` | DOC | SOURCE_NEWER | +14/-20 |
| `atc-standards` | `README.md` | REGISTER_OR_DOC | SOURCE_NEWER | +10/-10 |
| `atc-standards` | `STATUS.md` | REGISTER_OR_DOC | SOURCE_NEWER | +1/-1 |
| `atc-standards` | `docs/CODE-QUALITY-MATRIX.md` | DOC | SOURCE_NEWER | +30/-30 |
| `atc-standards` | `governance/ATC-STD-000.md` | DOC | SOURCE_NEWER | +3/-20 |
| `atc-standards` | `governance/ATC-STD-000.metadata.yaml` | CODE | SOURCE_NEWER | +3/-3 |
| `atc-standards` | `registry/GENERATED_STATE.md` | DOC | SOURCE_NEWER | +2/-2 |
| `atc-standards` | `registry/registry.lock` | CODE | SOURCE_NEWER | +5/-5 |
| `atc-standards` | `registry/standard-implementation.yaml` | CODE | SOURCE_NEWER | +7/-15 |
| `atc-standards` | `registry/standards.yaml` | CODE | SOURCE_NEWER | +1/-2 |
| `atc-standards` | `registry/standards/ATC-STD-000.yaml` | CODE | SOURCE_NEWER | +3/-3 |
| `atc-standards` | `registry/taxonomy.yaml` | CODE | SOURCE_NEWER | +2/-2 |
| `atc-standards` | `tools/atc-std-validator/tests/test_ci_dependency_governance.py` | CODE | SOURCE_NEWER | +83/-91 |
| `atc-standards` | `tools/code_quality_matrix.py` | CODE | SOURCE_NEWER | +9/-24 |
| `atc-standards` | `tools/consistency/version_gate.py` | CODE | SOURCE_NEWER | +4/-45 |
| `atc-standards` | `tools/dependency_guard.py` | CODE | SOURCE_NEWER | +23/-70 |
| `atc-standards` | `tools/gen_views/gen_implementation_matrix.py` | CODE | SOURCE_NEWER | +1/-16 |
| `atc-standards` | `tools/gen_views/generate_views.py` | CODE | SOURCE_NEWER | +29/-68 |
| `atc-standards` | `tools/index/gen_index.py` | CODE | SOURCE_NEWER | +2/-6 |
| `atc-standards` | `tools/tests/test_validator_suite.py` | CODE | SOURCE_NEWER | +4/-11 |
| `atc-vm` | `Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `atc-wallet` | `Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +2/-1 |
| `atc-wallet` | `src/lib.rs` | CODE | UMBRELLA_NEWER | +4/-2 |
| `atc-wallet` | `src/tx.rs` | CODE | UMBRELLA_NEWER | +8/-1 |
| `atc-zkp` | `Cargo.lock` | CODE | SOURCE_NEWER | +9/-64 |
| `atc-zkp` | `crates/zkp-circuits/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `atc-zkp` | `crates/zkp-core/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `atc-zkp` | `crates/zkp-crypto/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +2/-1 |
| `atc-zkp` | `crates/zkp-prover/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `atc-zkp` | `crates/zkp-sdk/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `atc-zkp` | `crates/zkp-verifier/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `atc-zkp` | `crates/zkp-vm/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `atclang` | `.atc/evidence/evidence.yaml` | ATC_METADATA | SOURCE_NEWER | +5/-5 |
| `atclang` | `.github/workflows/evidence-bind.yml` | WORKFLOW | SOURCE_NEWER | +12/-42 |
| `atclang` | `CHANGELOG.md` | REGISTER_OR_DOC | SOURCE_NEWER | +0/-11 |
| `atclang` | `FILE_REGISTER.md` | REGISTER_OR_DOC | SOURCE_NEWER | +0/-3 |
| `atclang` | `STATUS.md` | REGISTER_OR_DOC | SOURCE_NEWER | +10/-19 |
| `atclang` | `crates/atc-core/Cargo.lock` | CODE | SOURCE_NEWER | +2/-2 |
| `atclang` | `crates/atc-core/src/bytecode.rs` | CODE | SOURCE_NEWER | +93/-13 |
| `atclang` | `crates/atc-core/src/lower.rs` | CODE | SOURCE_NEWER | +6/-114 |
| `atclang` | `crates/atc-core/src/main.rs` | CODE | SOURCE_NEWER | +9/-28 |
| `atclang` | `docs/ATCLANG_1.0_CONFORMANCE.md` | DOC | SOURCE_NEWER | +0/-200 |
| `atclang` | `docs/ENGINEERING_AUDIT.md` | REGISTER_OR_DOC | SOURCE_NEWER | +0/-56 |
| `atclang` | `specs/bytecode/SPEC.md` | DOC | SOURCE_NEWER | +5/-9 |
| `aurora-ai` | `docs/AURORA_DECENTRALIZED_MEMORY_FUNCTION_CATALOG.md` | DOC | SOURCE_NEWER | +0/-1 |
| `aurora-ai` | `docs/DECENTRALIZED_MEMORY_ARCHITECTURE.md` | DOC | SOURCE_NEWER | +0/-6 |
| `aurora-ai` | `docs/specs/ATC-AI-LOC-001-LOCALIZATION.md` | DOC | SOURCE_NEWER | +0/-2 |
| `genesis-chronicles` | `README.md` | REGISTER_OR_DOC | SOURCE_NEWER | +1/-1 |
| `genesis-engine` | `modules/atc-genesis-animation/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `genesis-engine` | `modules/atc-genesis-assets/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `genesis-engine` | `modules/atc-genesis-audio/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `genesis-engine` | `modules/atc-genesis-ecs/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `genesis-engine` | `modules/atc-genesis-physics/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `genesis-engine` | `modules/atc-genesis-platform/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `genesis-engine` | `modules/atc-genesis-renderer/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
| `genesis-engine` | `modules/atc-genesis-ui/Cargo.toml` | UMBRELLA_BUILD_PIN | UNKNOWN | +1/-0 |
