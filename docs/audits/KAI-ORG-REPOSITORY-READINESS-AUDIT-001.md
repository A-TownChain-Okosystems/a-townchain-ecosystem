# KAI-ORG-REPOSITORY-READINESS-AUDIT-001

**Status:** MEASURED (read-only) · **Messzeitpunkt:** 01.12.2026, ~13:15 UTC (14:15 Ortszeit Berlin) · **Scope:** 33 Repositories der Organisation `A-TownChain-Okosystems`
**Methodik:** ausschließlich Live-Abfragen der GitHub-API in diesem Lauf. Kein Statuswert aus früheren Berichten übernommen. Jede Zeile trägt den HEAD-SHA des Default-Branches, gegen den sie gemessen wurde.

## 0. Was dieses Audit nicht behauptet

Es ist kein Implementierungs-, Reife- oder Freigabenachweis. Es misst Repository-Zustand, CI-Startfähigkeit und PR-Lage. Ein grüner Check auf einem PR-HEAD sagt nichts über `main`. Ein fehlender Release sagt nichts über ein fehlendes Backup, und ein vorhandener Release ist noch kein Restore-Nachweis.

## 1. Verbindliche Statusleiter

| Status | Bedeutung | Erreichbar durch |
|---|---|---|
| `BRANCH_CI_VERIFIED` | Exakter PR-HEAD hat erfolgreiche CI | grüne Check-Runs auf dem PR-HEAD-SHA |
| `MAIN_CI_VERIFIED` | Aktueller `main`-HEAD hat erfolgreiche CI | grüne Läufe auf dem Default-Branch |
| `MERGED` | Änderung ist integriert | `merged_at` gesetzt |
| `E2E_VERIFIED` | Definierte End-to-End-Prüfung erfolgreich | Boot-/Szenariolauf mit Artefakt |
| `VERIFIED` | Vollständige geforderte Verifikation | alle Stufen plus unabhängige Review |

Regel: `CI_VERIFIED` ist keine Produkteigenschaft. Ein PR-HEAD ist kein Main-Stand, und ein Main-Stand ist keine Freigabe.

## 2. CI_RECOVERY_OBSERVED

| Zeitraum | Verhalten |
|---|---|
| bis 16.11.2026 | `startup_failure`, null Jobs, keine Logs |
| ab 23.11.2026 | echte Jobs (1 bis 3), Endzustand `success` oder `failure` |

Belegt: die jeweils jüngsten Läufe von `a-townchain-os` (30.11., 1 Job, success), `atc-ide` (30.11., 1 Job, success), `genesis-franchise-factory` (30.11., 1 Job, success) und `globus-os` (30.11., push und pull_request, 1 bis 3 Jobs, success/failure). In keinem Repository tritt nach dem 16.11. noch `startup_failure` auf.

**Grenzen, die bestehen bleiben:** die Ursache ist nicht geklärt, weil das API-Konto weiterhin `email: null` liefert. `git push` wurde nicht erneut geprüft. `demo-repository` hat seit 06.11. keinen Lauf mehr und dort endete der letzte mit null Jobs; für dieses Repository ist die Lage unbelegt, nicht behoben.

Legende der Spalte CI: die drei jüngsten Workflow-Läufe, je `ok`, `fail` oder `startup`; Jobs = Jobzahl des jüngsten Laufs (0 heißt: Lauf gestartet, kein Job erzeugt).

## 3. Gesamtbild

| Kennzahl | Wert |
|---|---|
| Repositories | 33 (7 archiviert, 26 aktiv) |
| Offene Pull Requests | 208 |
| Diese Woche gemergt (seit 24.11.) | 4, alle in `globus-os` (#131, #136, #137, #138) |
| Commits auf Default-Branch diese Woche | 4, alle in `globus-os` |
| Repositories mit Branch-Protection | 27 von 33 |
| Repositories mit Releases | 2 (`a-townchain-os`: 2, `atc-standards`: 1) |
| Repositories mit gestartetem jüngstem Lauf | 32 |

Der Rückstau liegt bei den Pull Requests, nicht bei den Commits: 208 offene PRs gegen 4 Merges in sieben Tagen. Fünf Repositories tragen zusammen 131 davon.

## 4. Repository-Matrix

| Repository | Zustand | HEAD | Commits 7T | offene PRs | gemergt 7T | CI letzte 3 | Jobs | Releases | Protection | letzte Änderung | Befund |
|---|---|---|---|---|---|---|---|---|---|---|---|

| `.github` | aktiv | `7f76c5092cee` | 0 | 3 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-17 | – |
| `a-townchain` | aktiv | `bd79758a6045` | 0 | 26 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-30 | PR-Rückstau 26 |
| `a-townchain-ecosystem` | aktiv | `efafee46e03a` | 0 | 30 | 0 | ok ok fail | 1 | 0 | ja | 2026-11-30 | PR-Rückstau 30 |
| `a-townchain-os` | aktiv | `8dbbb5ddfad1` | 0 | 2 | 0 | ok ok ok | 1 | 2 | ja | 2026-11-14 | keine Änderung seit 2026-11-14 |
| `a-townchain-os-docs` | aktiv | `35aa1492f947` | 0 | 9 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-18 | – |
| `atc-algorithm` | aktiv | `f25b43383433` | 0 | 2 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-14 | keine Änderung seit 2026-11-14 |
| `atc-compute` | aktiv | `89d833edf338` | 0 | 1 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-14 | keine Änderung seit 2026-11-14 |
| `atc-contracts` | aktiv | `72c4fa27427b` | 0 | 3 | 0 | ok ok ok | 2 | 0 | ja | 2026-11-20 | – |
| `atc-engineering` | aktiv | `0f94b4f7cc7f` | 0 | 9 | 0 | ok ok ok | 2 | 0 | ja | 2026-11-14 | keine Änderung seit 2026-11-14 |
| `atc-explorer` | archiviert | `c4da05304f21` | 0 | 0 | 0 | ok fail ok | 2 | 0 | nein | 2026-10-07 | archiviert, read-only |
| `atc-ide` | aktiv | `84a233b4fbe5` | 0 | 1 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-14 | keine Änderung seit 2026-11-14 |
| `atc-indexer` | archiviert | `7f3da49f3046` | 0 | 0 | 0 | ok fail ok | 2 | 0 | nein | 2026-10-07 | archiviert, read-only |
| `atc-interop` | archiviert | `5905fca02274` | 0 | 0 | 0 | ok ok ok | 2 | 0 | ja | 2026-10-02 | archiviert, read-only |
| `atc-launchpad` | aktiv | `83067c0bd13e` | 0 | 1 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-17 | – |
| `atc-marketplace` | aktiv | `2e2bc090c982` | 0 | 2 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-30 | – |
| `atc-mining` | archiviert | `227f2d700307` | 0 | 0 | 0 | ok fail fail | 2 | 0 | nein | 2026-10-07 | archiviert, read-only |
| `atc-node` | aktiv | `821d049efc5b` | 0 | 4 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-16 | keine Änderung seit 2026-11-16 |
| `atc-oracle` | archiviert | `8087d34ddb8c` | 0 | 0 | 0 | fail ok ok | 1 | 0 | ja | 2026-10-07 | archiviert, read-only |
| `atc-sdk` | aktiv | `11e18587a4c2` | 0 | 4 | 0 | ok ok ok | 3 | 0 | ja | 2026-11-30 | – |
| `atc-shivacore` | aktiv | `d817de2deccb` | 0 | 0 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-14 | keine Änderung seit 2026-11-14 |
| `atc-standards` | aktiv | `5ef28537b8d0` | 0 | 29 | 0 | ok ok ok | 1 | 1 | ja | 2026-11-30 | PR-Rückstau 29 |
| `atc-storage` | archiviert | `230746c1dc5e` | 0 | 0 | 0 | ok fail ok | 2 | 0 | nein | 2026-10-07 | archiviert, read-only |
| `atc-toolchain` | aktiv | `e42aed3ece0e` | 0 | 0 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-17 | – |
| `atc-vm` | aktiv | `21132a49355e` | 0 | 5 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-14 | keine Änderung seit 2026-11-14 |
| `atc-wallet` | archiviert | `812a31d29236` | 0 | 0 | 0 | ok ok ok | 1 | 0 | nein | 2026-10-03 | archiviert, read-only |
| `atc-zkp` | aktiv | `a284eeab3dfe` | 0 | 3 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-14 | keine Änderung seit 2026-11-14 |
| `atclang` | aktiv | `516482abbfa9` | 0 | 8 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-14 | keine Änderung seit 2026-11-14 |
| `aurora-ai` | aktiv | `e05b172b9fe6` | 0 | 15 | 0 | ok fail fail | 2 | 0 | ja | 2026-11-30 | – |
| `demo-repository` | aktiv | `58c6bf577cee` | 0 | 1 | 0 | ⛔ ⛔ ⛔ | 0 | 0 | nein | 2026-11-14 | jüngster Lauf ohne Jobs |
| `genesis-chronicles` | aktiv | `361dbc0a9e43` | 0 | 3 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-17 | – |
| `genesis-engine` | aktiv | `3c2be8c11c00` | 0 | 16 | 0 | ok ok ok | 1 | 0 | ja | 2026-11-14 | keine Änderung seit 2026-11-14 |
| `genesis-franchise-factory` | aktiv | `673fa560322b` | 0 | 1 | 0 | ok ok ⛔ | 1 | 0 | ja | 2026-11-14 | keine Änderung seit 2026-11-14 |
| `globus-os` | aktiv | `9ef59263216d` | 4 | 30 | 4 | fail ok ok | 1 | 0 | ja | 2026-11-30 | PR-Rückstau 30 |

Legende CI: ok success · fail failure · ⛔ startup_failure · ⏸ sonstiges

## 5. Blocker nach Priorität

**P0**
- `a-townchain` PR #124 (Konsens-Overflow): 8 fehlgeschlagene Checks, 2 übersprungen, darunter Determinismus und Tests. Keine Freigabe, solange nicht alle Gates auf demselben HEAD grün sind.
- `globus-os` PR #140 (Exception-Trampoline): 23 grüne Checks auf `5da57753`, aber Draft und Review durch dasselbe Konto. Selbstfreigabe ist keine unabhängige Kontrolle.
- PR-Rückstau: 208 offene PRs, davon 30 in `a-townchain-ecosystem`, 29 in `atc-standards`, 26 in `a-townchain`.

**P1**
- `globus-os` PR #141 (PCI-BAR): 14 grün, 3 rot.
- Issue #255 (Backup aller 33 Repositories): offen, kein Release-Artefakt im Ecosystem-Repo.
- Draft-PRs mit Architekturwirkung: `a-townchain-ecosystem` #259, #260, #261 und `atc-standards` #140.

**P2**
- Vollständige Soll-Ist- und Abhängigkeitsmatrix über alle 33 Repositories.
- `demo-repository`: keine Aktivität seit 06.11., letzter Lauf ohne Jobs.

## 6. Backup und Restore

Kein Repository der Organisation führt ein Backup-Artefakt als Release. `a-townchain-os` (2) und `atc-standards` (1) haben Releases, deren Inhalt nicht geprüft wurde und die kein Repository-Backup darstellen. Issue #255 bleibt **NOT VERIFIED**. Ein Restore-Nachweis existiert für kein Repository.

## 7. Evidenz

- Messquelle: GitHub REST API, `GET /orgs/A-TownChain-Okosystems/repos`, `GET /repos/{repo}/commits`, `/pulls`, `/actions/runs`, `/actions/runs/{id}/jobs`, `/releases`, `/branches/{branch}/protection`.
- Maschinenlesbare Fassung: `kai-org-readiness-audit-001.json` (alle Felder je Repository, inklusive Run-IDs, Job-IDs und HEAD-SHAs).
- Referenzläufe aus diesem Audit: `globus-os` Run 46346382362 (a-townchain-os, 30.11.), Run 46449385512 (atc-ide, 30.11.), Run 46462368554 (genesis-franchise-factory, 30.11.).
- PR-spezifische Check-Zahlen (aus separater Messung, gleicher Lauf): `globus-os` #131 22/22, #138 23/23, #140 23/23, #141 14 grün / 3 rot, `a-townchain` #124 8 rot / 2 übersprungen.

## 8. Offene Owner-Entscheidungen

1. Wer reviewt sicherheitskritische Änderungen (Kernel, Konsens, Krypto, Governance) unabhängig, solange nur ein Konto schreibt?
2. Sollen die 208 offenen PRs in einer Schließungswelle bewertet werden, bevor neue Arbeit beginnt?
3. Welche Form soll der Backup-Nachweis haben, wenn Releases dafür nicht in Frage kommen?
4. Wird `demo-repository` archiviert oder wiederbelebt?
