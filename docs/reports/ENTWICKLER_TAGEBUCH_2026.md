---
document_id: ATC-REPORT-YEAR-2026-001
type: REPORT, nicht normativ
version: 1.0.0
status: draft
owner: A-TownChain-Okosystems
created: 2026-12-05
updated: 2026-12-05
standard: ATC-STD-MD-001
---

# Entwickler-Tagebuch 2026

Zeitraum: 13.05.2026 bis 05.12.2026. Grundlage sind die GitHub-API-Daten der Organisation [`A-TownChain-Okosystems`](https://github.com/A-TownChain-Okosystems), live abgefragt am 05.12.2026. Ein volles Kalenderjahr existiert nicht: das Konto `ShivaCoreDev` wurde am 13.05.2026 angelegt, das erste Repository am 17.05.2026. Dieses Dokument ist der Jahresrückblick auf den GitHub-Bestand und deckt rund sieben Monate ab.

Gegliedert in 30 Kalenderwochen (Wochenchronik) und acht Monatskapitel, die die Zusammenhänge erklären. Statusmarker: ✅ API-belegt, 📋 in Repos, Issues oder PRs dokumentiert, ⚠️ uneindeutig.
Verwandte Dokumente: [ATC-7 System Live Census 2026-10-26](../audits/ATC-7-SYSTEM-LIVE-CENSUS-2026-10-26.md), [ATC Catalog Completeness Audit 001](../audit/ATC-CATALOG-COMPLETENESS-AUDIT-001.md), [KECS-001 Secondary Repository Source Audit 2026-12-04](../audit/KECS-001-SECONDARY-REPOSITORY-SOURCE-AUDIT-2026-12-04.md), [Repository Standard](../REPOSITORY_STANDARD.md).
Externe Belege: [ADR-0002 zur VM-Kanonizität](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/pull/264), [Katalog-Audit](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/pull/262).

## Jahresbilanz ✅

| Kennzahl | Wert | Anmerkung |
|---|---|---|
| Repositories | 33 | 20 aktiv, 6 eingefroren, 7 archiviert am 02. bis 07.10.2026 |
| Commits | 28.337 | davon 11.468 aus der `chore(consolidation)`-Importwelle am 08.11.2026 |
| Pull Requests erstellt | 1.095 | 516 im September, 460 im Oktober |
| Pull Requests gemergt | 670 | davon 449 ohne Dependabot, 221 von Dependabot |
| Pull Requests offen | 267 | davon 238 ohne Dependabot |
| Issues erstellt | 288 | 165 davon noch offen |
| Standards in der Registry | 537 | 507 approved, 27 candidate, 45 Kategorien |
| Releases | 2 | `a-townchain-os` v1.0.0 (04.08.), `atc-standards` v1.1.0 (07.09.) |
| Autoren | 3 | ShivaCoreDev 23.721, Aurora 3.747, A-TownChain 460 Commits |
| Sprachen | Rust führend | globus-os 3,7 MB Rust, a-townchain 1,6 MB Rust plus 2,0 MB TypeScript |

Ein Draft-Release `a-townchain-os` v2.0.0 vom 19.05.2026 existiert, wurde aber nie veröffentlicht. Die Versionsreihenfolge ist dadurch im Nachhinein verdreht: v2.0.0 als Entwurf, v1.0.0 als erster echter Release.

## Monatsverlauf ✅

Commit-Zahlen aus der Commit-Suche, Monatsfenster können durch den Suchindex um etwa ein Prozent vom Jahrestotal abweichen.

| Monat | Commits | PRs erstellt | PRs gemergt | Issues neu | Issues geschlossen |
|---|---|---|---|---|---|
| Mai | 0 | 0 | 0 | 19 | 3 |
| Juni | 66 | 2 | 2 | 47 | 63 |
| Juli | 243 | 0 | 0 | 26 | 15 |
| August | 3.189 | 0 | 0 | 3 | 10 |
| September | 8.007 | 516 | 330 | 45 | 26 |
| Oktober | 2.337 | 460 | 265 | 129 | 8 |
| November | 14.721 | 139 | 73 | 16 | 0 |
| Dezember | 26 | 12 | 0 | 8 | 0 |

## Wochenchronik

Das feine Raster: 30 Kalenderwochen von der Kontoeröffnung bis heute, Commits und Issues über die Such-API pro Wochenfenster, gemergte Pull Requests über das Merge-Datum. Die Wochensummen ergeben exakt die 28.337 Commits und 670 Merges der Jahresbilanz.

Zwei Lesarten sind wichtig. Erstens sind die Nullen in KW 20 bis KW 26 kein Zeichen von Ruhe, sondern Folge der Neuinitialisierung vom 05.07., die Arbeit war da, nur nicht mehr als Commit. Zweitens sind die 12.564 Commits in KW 45 zu 91 Prozent die Importwelle vom 08.11.

| KW | Zeitraum | Commits | PRs gemergt | Issues neu | Was in dieser Woche passierte |
|---|---|---|---|---|---|
| KW 20 | 11.05.–17.05. | 0 | 0 | 0 | 17.05. Repository `a-townchain-os` angelegt. Erste Woche, noch kein Code. |
| KW 21 | 18.05.–24.05. | 0 | 0 | 19 | 19.05. Draft-Release „Genesis Release“ v2.0.0. 19 Issues auf einmal, das ist der Testnet-Fahrplan (#16 Initial Sync, #17 Longest-Chain-Rule, #18 Docker-5-Node-Netz, #19 Monitoring-Dashboard). |
| KW 22 | 25.05.–31.05. | 0 | 0 | 0 | Keine belegte Aktivität. |
| KW 23 | 01.06.–07.06. | 0 | 0 | 1 | Issue #20, API-Gateway-Tests für Port 4000. |
| KW 24 | 08.06.–14.06. | 66 | 2 | 45 | 09.06. `atclang` angelegt, 10.06. `a-townchain-os-docs`. PR #22 „KAI-OS v1.3.2-beta, Substrate-Integration + DevOps-Automatisierung“. 45 Issues als v3.2.1-Paket, darunter ATCFS- und AIKernel-Duplikate konsolidieren (#65, #66). |
| KW 25 | 15.06.–21.06. | 0 | 0 | 0 | Keine belegte Aktivität. Die Arbeit dieser Wochen ist mit der Neuinitialisierung vom 05.07. aus der History verschwunden. |
| KW 26 | 22.06.–28.06. | 0 | 0 | 0 | Wie KW 25. |
| KW 27 | 29.06.–05.07. | 6 | 0 | 25 | 05.07. Commit `95156de`: 127 `.atc`, 20.372 Zeilen, 93 Python-Dateien entfernt, 0 Stubs. Die Konsolidierungs-Issues K1 bis K8 (#85 bis #92) werden eröffnet, also das Ziel „24 Repos zu 1 Software“. |
| KW 28 | 06.07.–12.07. | 223 | 0 | 1 | Neuinitialisierung beider Hauptrepos am 05./06.07., ab hier ist die History lückenlos. 07.07. Commit `595d731`, f-Strings im Lexer. Issue #93 zu vier offenen Warnungen der Auto-Sync. |
| KW 29 | 13.07.–19.07. | 0 | 0 | 0 | Keine belegte Aktivität. |
| KW 30 | 20.07.–26.07. | 0 | 0 | 0 | Keine belegte Aktivität. |
| KW 31 | 27.07.–02.08. | 168 | 0 | 0 | Vorbereitung des ersten stabilen Releases, 168 Commits ohne PR. |
| KW 32 | 03.08.–09.08. | 2.751 | 0 | 3 | 04.08. Release `a-townchain-os` v1.0.0 mit der Konsolidierung K1 bis K8. 2.751 Commits in einer Woche, kein einziger Pull Request. Dazu die ersten Kernel-Issues in `atc-shivacore` (#1 Typ-Mismatch, #2 P2P-Gossip, #3 Security-Audit). |
| KW 33 | 10.08.–16.08. | 0 | 0 | 0 | Keine belegte Aktivität. |
| KW 34 | 17.08.–23.08. | 0 | 0 | 0 | Keine belegte Aktivität. |
| KW 35 | 24.08.–30.08. | 79 | 0 | 0 | Ruhige Woche vor dem Umbau. |
| KW 36 | 31.08.–06.09. | 322 | 0 | 0 | Am 06.09. entstehen die ersten Repositories des neuen Zuschnitts (`a-townchain`, `globus-os`, `aurora-ai`, `atc-sdk`, `atc-marketplace`, `genesis-engine` und weitere). |
| KW 37 | 07.09.–13.09. | 4.230 | 187 | 26 | Die dichteste Woche des Jahres. 07.09. ist der Split vollzogen (26 Repos, L0 bis L7), `atc-standards` v1.1.0 mit 105 APPROVED. 187 gemergte PRs, davon 65 ohne Dependabot: RustSec-Audit als CI-Gate wird in über 20 Repos gleichzeitig ausgerollt. 09.09. ATC-AI-GOV v1.0 eingefroren, 11.09. ATC-STD-ENG-001, 12.09. die EXEC-CHAIN läuft erstmals real durch (37/37 PASS, Parser-Bugfix `4a538a2`). |
| KW 38 | 14.09.–20.09. | 2.984 | 140 | 11 | 14.09. SCR-0123 APPROVED (`f2013d5`), Programm für 81 specification-only Standards. `atc-engineering` Phase 0 und 1 mit 39 Unit-Tests. 17.09. Hub-Repo `a-townchain-ecosystem` mit importierter History. 111 substanzielle Merges, darunter die L1-Runtime-Verkabelung im Hackathon-Modus (#42 bis #46). |
| KW 39 | 21.09.–27.09. | 379 | 3 | 4 | PR #56 legt die Evidence-First-Audit-Baseline G1 bis G9. SCR-0128 als ATCLang-Welle 3. Issue #50 (L1-TX-001 kanonischer Transaktionsvertrag) und CONSISTENCY-001 (Wallet-Signatur auf Ed25519 vereinheitlichen). |
| KW 40 | 28.09.–04.10. | 683 | 7 | 14 | CI-Reparaturwoche in `atc-standards`: dependency-review liest jetzt das OSV-Artefakt (#84, #88), Heredoc-Einrückung repariert (#87), pull-requests-Berechtigung für regenerate-views wiederhergestellt (#86). 04.10. natives ATC Smart Contract Format (PR #11). |
| KW 41 | 05.10.–11.10. | 972 | 151 | 21 | 07.10. SCR-0127 vollzogen, 7 Repos archiviert und 6 eingefroren (`232fa3f`). 08.10. die globus-os-P0-Kette an einem Tag: Build-Gate von 45 Fehlern auf 738 grüne Tests (`4167861`), Architecture Cleanup Stufe 1 und 2, VMM M1.2 mit Hardware-Mutationspfad und Rollback, M1.3 Frame-Lifetime, Security-Review mit zwei echten Findings (`5f342af`), erster grüner QEMU-Boot. 111 substanzielle Merges. |
| KW 42 | 12.10.–18.10. | 576 | 63 | 87 | Die Woche mit den meisten neuen Issues im ganzen Jahr: 87, überwiegend Aurora-Swarm, Compute-Attestierung und Sybil-Resistenz (#207 bis #210). Dazu `atclang#35`, native Contract-Deklarationen im Parser. |
| KW 43 | 19.10.–25.10. | 152 | 38 | 10 | Katalog- und Wettbewerbsanalyse, Registry v0.2.5, Aurora auf strikte Clippy-Konventionen gebracht. 25.10. die Katalog-Baseline mit `release_decision.status: BLOCKED`. |
| KW 44 | 26.10.–01.11. | 25 | 6 | 0 | Ruhigste Arbeitswoche seit September. SCR-0141 als Draft, atc-ide bekommt eine Interpreter-Akzeptanzsuite, der Seven-System-Review wird als Draft angelegt (#235). |
| KW 45 | 02.11.–08.11. | 12.564 | 29 | 4 | 08.11. die `chore(consolidation)`-Welle: 11.468 Import-Commits in `a-townchain`, ein Commit pro Datei. Dazu Markdown-Lint org-weit, das ATC Smart Contract Format in `atc-contracts` (PR #11) und sechs fehlende Wallet-Allowlist-Einträge für das Determinism-Gate (`a-townchain#67`). |
| KW 46 | 09.11.–15.11. | 1.979 | 0 | 0 | Kein einziger Merge und kein neues Issue, obwohl 1.979 Commits laufen. Der CI-Incident vom 06.11. bis 16.11. liegt in dieser Woche: `push`, `workflow_dispatch` und `schedule` starten 0 Jobs mit `startup_failure`. 12.11. `atclang` mit 105 lokalen Rust-Tests und Owner-Audit F1 bis F5. |
| KW 47 | 16.11.–22.11. | 140 | 38 | 1 | 16.11. Blocker-Register `ATC-BLOCKER-REGISTER-001` und 44 Markdown-Verstöße beseitigt (PR #247). 17.11. ATC-ARCH-002 Desktop-Schicht, SCR-0142 ACCEPTED. 19.11. der Owner verzichtet bewusst auf CI-Verifikation. 20.11. die letzten substanziellen Merges in `a-townchain` (fail-closed VM, CLI, Node). Dazu NVMe- und MMIO-Arbeit in `globus-os` (#121 bis #124). |
| KW 48 | 23.11.–29.11. | 12 | 6 | 8 | `globus-os` bekommt CPU-Profile und einen SMP-Fix, der unverifizierte CPUs am Online-Gehen hindert (#137, #138), dazu BIOS-Akzeptanz-Gates (#131). Interface- und Lifecycle-Audit für GlobusOS (#253, #254). Sechs neue KAI-OS-Issues zu den drei Produktvarianten und sechs Build-Zielen. |
| KW 49 | 30.11.–05.12. | 26 | 0 | 8 | Audit-Woche. 01.12. sieben System-Akzeptanzkriterien (`26d99e3`). 04.12. ADR-0002 zur VM-Kanonizität (PR #264) und Katalog-Reconciliation Loop 1. 05.12. KECS-001 Org-Audit (#265), E2C-Generation-Boundary (#132, #133), ATCB Generation 2 (#131). Dazu P0 #142 zur ShivaCore-Ownership und RUSTSEC-2026-0620 (#147). Kein Merge, kein Issue geschlossen. |

Sechs Wochen tragen zusammen 90 Prozent aller Commits (KW 32, 37, 38, 41, 45, 46). Sieben Wochen haben null Commits, null Merges und null Issues (KW 22, 25, 26, 29, 30, 33, 34), davon drei im Datenverlust-Fenster. In zwei Wochen wurde nichts gemergt, obwohl Hunderte Commits liefen (KW 46 mit 1.979, KW 49 mit 26). Die folgenden Monatskapitel erklären die Zusammenhänge hinter diesen Wochen, mit den Belegen in Commit-SHAs und Issues.

## Mai 2026: Gründung

- 13.05. Konto `ShivaCoreDev` angelegt, 17.05. das erste Repository `a-townchain-os`. ✅
- 19.05. Draft-Release „Genesis Release“ v2.0.0 mit ShivaOS v2.0, eigenem Konsens und NFT-Standards. Nie veröffentlicht, bleibt als Entwurf im Repo stehen. ✅
- 19 Issues im Mai eröffnet, 3 geschlossen. Die ersten Issues sind der Fahrplan, nicht Fehlerberichte. ✅
- Kein Commit vor dem 01.07.2026 ist in `a-townchain-os` oder `a-townchain-os-docs` erreichbar. Beide Repos wurden am 05.07.2026 neu initialisiert. ✅ Die Mai- und Juni-Arbeit ist dort nicht mehr als Commit nachweisbar, sie überlebt nur in `atclang` (ab 09.06.) und in der importierten History des Hub-Repos `a-townchain-ecosystem` (ab 09.06.).

## Juni 2026: Sprache, Wiki, Regelwerk

- 09.06. `atclang` (Compiler und Sprache), 10.06. `a-townchain-os-docs` (Wiki als Single Source of Truth). ✅
- 47 Issues eröffnet, 63 geschlossen. Das ist der einzige Monat, in dem mehr geschlossen als eröffnet wurde. ✅
- Nur 2 Pull Requests im ganzen Monat, beide gemergt. Gearbeitet wurde direkt auf `main`. ✅
- 📋 Inhaltlich entstanden: ATCLang als verbindliche Sprache, das Wiki als Dokumentations-SSOT, das 14-Regel-Agenten-Regelwerk und der Knowledge Graph in den Base44-Entities.

## Juli 2026: ATCLang-Migration abgeschlossen

- 05.07.2026 ist der älteste erreichbare Commit in `a-townchain-os`. Ab hier ist der Verlauf lückenlos. ✅
- 05.07. Commit [`95156de`](https://github.com/A-TownChain-Okosystems/a-townchain-os/commit/95156de): „AI Routes + complete Python stub removal“. 127 `.atc`-Dateien mit 20.372 Zeilen, 93 Python-Dateien entfernt, 0 Python-Stubs im Produktivcode, 126 von 127 Dateien parsen, 60 Tests grün. ✅ Damit war die in Regel 0 geforderte Ablösung von Python im Code-Repo formal vollzogen.
- 05.07. Commit [`3367d5c`](https://github.com/A-TownChain-Okosystems/a-townchain-os/commit/3367d5c): STATUS.md und ROADMAP.md auf echte Sprint-Werte gezogen. ✅
- 07.07. Commit [`595d731`](https://github.com/A-TownChain-Okosystems/a-townchain-os/commit/595d731): f-Strings im Lexer nachgerüstet, per Desugaring statt Parser-Umbau. 5 neue Testfälle plus 51 bestehende grün. ✅
- 243 Commits, 0 Pull Requests, 26 Issues neu, 15 geschlossen. ✅
- ⚠️ AD-004 Chain-ID wurde am 06.07. vom Owner wieder geöffnet. Der Wert 9000 war im EVM-Registry bereits belegt, gelöst wurde das später mit 658467.

## August 2026: Bauphase ohne Prozess

- 04.08. `a-townchain-os` v1.0.0, „First Stable Release“, die erste baubare und installierbare Version. Enthält die Konsolidierung K1 bis K8: Monorepo-Struktur, Python-Backend, Module-Migration, TypeScript-Frontend. ✅
- 3.189 Commits, 0 Pull Requests, 3 neue Issues, 10 geschlossen. ✅ Das ist der Monat mit der höchsten Commit-Dichte ohne jeden Review-Prozess.

## September 2026: Der Schnitt von 127 auf 26 Repositories

- 06. und 07.09. Aufteilung des Monorepos in 26 Repositories entlang der Layer L0 bis L7. ✅
- 07.09. `atc-standards` v1.1.0. Die Registry steht zu diesem Zeitpunkt bei 105 Standards, alle APPROVED. 📋
- 516 Pull Requests eröffnet, 330 gemergt, davon 179 ohne Dependabot. Der Split hat Dependabot in über 20 Repos gleichzeitig aktiviert. ✅
- 09.09. ATC-AI-GOV v1.0 als Produktionsarchitektur eingefroren (SCR-0062), elf Standards in der Familie, vier Kontrollprinzipien: Fail Closed, Evidence First, Persistent Findings, No Self-Certification. 📋
- 11.09. ATC-STD-ENG-001 per §9-Freigabe APPROVED (SCR-0092), 12 normative Anforderungen, Determinismus als First-Class-Regel, Code-Quality-Matrix über 26 Repos mit Baseline 12 von 26 PASS. 📋
- 12.09. Die Kette ATCLang-Contract, Assembler, `.ops`, ATVM wird erstmals real durchlaufen (Vektor a=7, b=3, expected=20, Exit 0). ✅ Commit [`62fad38`](https://github.com/A-TownChain-Okosystems/atc-contracts/commit/62fad38) portiert `assemble.py` nach ATCLang (451 Zeilen), `atc-contracts` steht danach bei 37 von 37 `.atc`-Dateien PASS gegen `atc check --profile consensus`. 📋
- 12.09. Commit [`4a538a2`](https://github.com/A-TownChain-Okosystems/atclang/commit/4a538a2) behebt einen stillen Parser-Bug: Namespace-Calls mit Keyword-Member (`ATCoin::transfer`) zerfielen in zwei Statements, also semantisch falscher Code ohne Fehlermeldung. Vier Regressionstests, Suite 150/150. ✅
- 14.09. `atc-engineering` Phase 0 und 1, dazu SCR-0123 als Implementierungsprogramm für 81 specification-only MANDATORY-Standards, Owner-Freigabe im Commit [`f2013d5`](https://github.com/A-TownChain-Okosystems/atc-standards/commit/f2013d5). 📋
- 17.09. `a-townchain-ecosystem` als Hub, mit importierter History ab 09.06.2026. ✅
- 45 Issues neu, 26 geschlossen. ✅

## Oktober 2026: Stilllegung und Kernel-P0

- 02.10. Markdown-Lint org-weit aktiviert, in mehreren Repos gleichzeitig. ✅
- 04.10. Natives ATC Smart Contract Format in `atc-contracts` definiert (PR #11). ✅
- 07.10. SCR-0127 vollzogen: 7 Repositories archiviert, 6 eingefroren, 12 offene PRs als superseded geschlossen. Nachweis in `a-townchain` Commit [`232fa3f`](https://github.com/A-TownChain-Okosystems/a-townchain/commit/232fa3f). ✅
- 08.10. `globus-os` P0 Issue #45, die dichteste Arbeitskette des Jahres, alles an einem Tag:
  - [`4167861`](https://github.com/A-TownChain-Okosystems/globus-os/commit/4167861) repariert das Build- und Test-Gate. Baseline kompilierte mit 45 Fehlern, das Test-Gate lief nie. Danach 738/738 ShivaCore und 285/285 Service Space grün, clippy 0 Fehler. ✅
  - [`e545495`](https://github.com/A-TownChain-Okosystems/globus-os/commit/e545495) und `ae00d3f` schließen das Architecture Delta: 10 Nicht-TCB-Module (ai, mempool, contract, vm, net, tcpip, p2p, sockets und weitere) verlassen den Kernel in den Service Space, `kernel_init` wird TCB-only. ✅
  - [`d1ab397`](https://github.com/A-TownChain-Okosystems/globus-os/commit/d1ab397) implementiert den echten PML4-Walk mit transaktionalem Rollback (VMM M1.2), `c84fd6e` die Lifetime-Integration mit Frame-Refcounting (M1.3). ✅
  - [`5f342af`](https://github.com/A-TownChain-Okosystems/globus-os/commit/5f342af) Security-Review mit 14 geprüften Invarianten und zwei echten Findings: Frame-Confusion über Huge-Page-Entries beim Unmap, fehlende Alignment-Prüfung. Beide behoben, 546/546 Kernel-Tests. ✅
  - Erster grüner QEMU-Kernel-Boot. 📋
- 25.10. Katalog-Baseline mit `catalog_date: 2026-10-25` und `release_decision.status: BLOCKED`. 📋
- 460 Pull Requests eröffnet, 265 gemergt, davon 220 ohne Dependabot. Der prozessual sauberste Monat. ✅
- 129 Issues neu, nur 8 geschlossen. Hier beginnt der Rückstau. ✅

## November 2026: Konsolidierung und CI-Ausfall

- 08.11. Die `chore(consolidation)`-Welle: 11.468 Import-Commits in `a-townchain`, ein Commit pro Datei. 40 Prozent aller Jahres-Commits stammen aus diesem einen Tag. ✅
- 06. bis 16.11. Platform-Incident: `push`, `workflow_dispatch` und `schedule` starteten 0 Jobs mit `startup_failure`, während `pull_request` und CodeQL im selben Zeitraum unauffällig blieben. Erholung ohne jede Änderung in der Organisation. 📋 Phase 0 RCA in PR #247, Signatur-Hypothese widerlegt.
- 12.11. `atclang`: 105 Rust-Tests lokal grün (`cargo test --locked`), Owner-Audit mit Findings F1 bis F5, CI-Runtime-Evidenz für den Audit-HEAD steht noch aus. 📋
- 16.11. Org-weites Blocker-Register `ATC-BLOCKER-REGISTER-001` (PR #247) und Policy-Markdown lint-konform mit 44 beseitigten Verstößen. ✅
- 17.11. ATC-ARCH-002 Desktop-Schicht als Profil von GlobusOS, DEC-1 bis DEC-4 entschieden, SCR-0142 ACCEPTED. 📋
- 19.11. Owner-Entscheidung: CI-Verifikation wird zurückgestellt, kein Status `CI_VERIFIED` oder `E2E_VERIFIED` wird vergeben. 📋
- 20.11. Letzte substanzielle Merges in `a-townchain`: fail-closed Korrekturen an VM, CLI und Node. Danach nur noch Audit-Arbeit. ✅
- 73 Pull Requests gemergt, 139 eröffnet, 16 Issues neu, 0 geschlossen. ✅

## Dezember 2026: Audit statt Bau

- 01.12. Live-Audit deckt zwei SSOT-Divergenzen auf: die ATC-VM existiert doppelt (410 gegen 642 Zeilen `vm.rs`), ATCLang in drei Kopien. 📋 Commit [`26d99e3`](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/commit/26d99e3) legt sieben System-Akzeptanzkriterien fest. ✅
- 04.12. ADR-0002 zur VM-Kanonizität als PR #264, Katalog-Reconciliation Loop 1 mit Ergebnis RESIDUAL. Siehe [ADR-0002](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/pull/264) und [PR #262](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/pull/262). ✅
- 05.12. KECS-001 WP-01 Org-Audit (PR #265), E2C-Generation-Boundary (PR #133), Versiegelung der VM-Deployments als ATCB Generation 2 (PR #131). ✅
- 26 Commits, 12 Pull Requests eröffnet, 0 gemergt, 8 Issues neu, 0 geschlossen. ✅

## Repo-Landkarte am Jahresende ✅

Layer, Domain, Tier und Status stammen aus dem Repository-Registry `atc-standards/registry/repositories.yaml`, Commit-Zahlen und Push-Daten aus der API.

| Layer | Repository | Domain | Tier | Commits | Letzter Push | Status |
|---|---|---|---|---|---|---|
| L0 | `atclang` | language | T1 | 407 | 2026-12-05 |  |
| L1 | `atc-shivacore` | kernel | T1 | 370 | 2026-11-14 |  |
| L2 | `aurora-ai` | ai_platform | T3 | 569 | 2026-11-30 |  |
| L3 | `a-townchain` | blockchain | T1 | 13.911 | 2026-12-05 |  |
| L3 | `atc-node` | node_runtime | T1 | 121 | 2026-11-16 | eingefroren |
| L3 | `atc-zkp` | zkp | T1 | 114 | 2026-11-14 | eingefroren |
| L3 | `atc-algorithm` | consensus | T1 | 90 | 2026-11-14 | eingefroren |
| L3 | `atc-mining` | mining | T2 | 78 | 2026-10-07 | archiviert |
| L3 | `atc-oracle` | oracle | T1 | 69 | 2026-10-07 | archiviert |
| L3 | `atc-interop` | interoperability | T1 | 58 | 2026-10-02 | archiviert |
| L4 | `globus-os` | operating_system | T1 | 1.966 | 2026-12-02 |  |
| L5 | `atc-contracts` | contracts | T1 | 139 | 2026-11-20 | eingefroren |
| L5 | `atc-sdk` | sdk | T3 | 100 | 2026-11-30 | eingefroren |
| L5 | `atc-vm` | runtime | T1 | 99 | 2026-11-14 | eingefroren |
| L5 | `atc-wallet` | wallet | T1 | 81 | 2026-10-03 | archiviert |
| L5 | `atc-compute` | compute | T2 | 81 | 2026-11-14 |  |
| L5 | `atc-explorer` | explorer | T3 | 71 | 2026-10-07 | archiviert |
| L5 | `atc-storage` | storage | T2 | 67 | 2026-10-07 | archiviert |
| L5 | `atc-indexer` | indexing | T2 | 61 | 2026-10-07 | archiviert |
| L6 | `genesis-engine` | game_engine | T3 | 367 | 2026-11-14 |  |
| L6 | `genesis-chronicles` | game | T3 | 80 | 2026-11-17 |  |
| L6 | `atc-marketplace` | marketplace | T3 | 77 | 2026-11-30 |  |
| L6 | `atc-launchpad` | launchpad | T3 | 75 | 2026-11-17 |  |
| L6 | `atc-ide` | developer_tools | T3 | 21 | 2026-11-14 |  |
| L6 | `atc-toolchain` | developer_tools | T3 | 21 | 2026-11-17 |  |
| L6 | `genesis-franchise-factory` | franchise_factory | T3 | 15 | 2026-11-14 |  |
| L7 | `a-townchain-ecosystem` | ecosystem | T3 | 4.443 | 2026-12-05 |  |
| L7 | `a-townchain-os-docs` | architecture_docs | T2 | 1.899 | 2026-11-18 |  |
| L7 | `a-townchain-os` | integration | T2 | 1.576 | 2026-11-14 |  |
| L7 | `atc-standards` | governance | T0 | 744 | 2026-12-04 |  |
| L7 | `atc-engineering` | engineering_governance | T0 | 421 | 2026-11-14 |  |
| L7 | `.github` | governance_hub | T0 | 121 | 2026-11-17 |  |
| L7 | `demo-repository` | demo | T3 | 25 | 2026-11-14 |  |

## Was konkret gebaut wurde

**ATCLang (L0).** Eigene Sprache mit Compiler in Rust. Am 05.07. war die Python-Ablösung im Code-Repo abgeschlossen (127 Dateien, 20.372 Zeilen, 0 Stubs), danach folgten Lexer-Lücken (f-Strings, 07.07.), ein stiller Parser-Bug bei Namespace-Calls (12.09.) und im November 105 lokale Rust-Tests. Stand heute: funktional weit, aber ohne aktuelle CI-Evidenz. ✅📋

**ATC-VM und Execution Chain.** Deterministische VM mit eigenem Bytecode. Im September kam der Runner für `.ops`-Dateien, die ISA wuchs um Load, Store, Caller und JumpIfZero, die EXEC-CHAIN-Suite lief bei 17 von 17 Fällen inklusive acht Negativfällen mit Storage-Evidenz. 37 von 37 Vertragsdateien bestehen das Consensus-Profil. Offen bleibt die Kanonizität: drei VM-Artefakte, zwei Registry-Rollen, SCR-0131 seit 11.10. PROPOSED. ✅📋

**ShivaCore und GlobusOS (L1 und L4).** Der Kernel wurde am 08.10. in einem Tag von einem nicht kompilierenden Baseline-Stand zu 738 grünen Tests geführt, dann strukturell getrennt (Nicht-TCB-Module raus), dann mit Hardware-Page-Table-Mutation, transaktionalem Rollback und Frame-Lifetime versehen, inklusive Security-Review mit zwei echten Korrekturen. Erster QEMU-Boot grün. Die Hardware-Kette (UEFI, ACPI, SMP, PCIe, IOMMU) ist nicht abgeschlossen. ✅📋

**A-TownChain (L3).** Blockchain-Kern mit Konsens, Node, Contracts und ZKP. Die 13 Komponenten-Repos wurden im Oktober ins Monorepo migriert, vorher 7 Repos stillgelegt. Konsens- und VM-Arithmetik wurde im November fail-closed gehärtet (Overflow, poisoned Lock, Quorum-Power). Vollständige Launch-Suite bleibt unverifiziert. ✅📋

**Standards und Governance (L7).** Das ist der zahlenmäßig größte Bauplatz des Jahres: von 105 APPROVED-Standards im September auf 537 registrierte Einträge in 45 Kategorien, davon 507 approved und 27 candidate. Dazu ein Repository-Registry über alle 33 Repos, ein Blocker-Register, ein Change-Request-Verfahren (SCR-0008 bis SCR-0145), ein Engineering-Control-Plane mit eigener Spec v1.0.0 und 39 grünen Unit-Tests in Phase 1. 📋

**Hub und Audit (L7).** `a-townchain-ecosystem` wurde im September zum Import-Hub (4.443 Commits, Historie ab 09.06.) und ab Dezember zum Audit-Ort: Live-Abgleich des Funktionsbestands, sieben System-Akzeptanzkriterien, Katalog-Reconciliation, ADR-0002. ✅

## Belegt und nicht belegt

Die Trennung ist Teil des Regelwerks, deshalb hier explizit. Alles in dieser Tabelle ist aus den STATUS-Dateien der Repos gelesen. 📋

| Repository | Behauptung | Tatsächlicher Status |
|---|---|---|
| `a-townchain-os` | 106/106 GATE-KAI-001 | historisch, Evidence-Registry `bound_commit: pending`, `tests: not_run`, Repo bleibt `development` / `NOT_READY` |
| `atclang` | 105 Rust-Tests grün | lokal am 12.11., CI-Runtime-Evidenz für den Audit-HEAD offen |
| `a-townchain` | einzelne Gates grün | komplette Launch-Suite nicht verifiziert |
| `globus-os` | Kernel-Boot, VMM-Software-Block | STATUS-Datei zuletzt 15.09. gepflegt, Aussagen von Oktober liegen dahinter |
| Gesamtorg | Release-fähig | `release_decision.status: BLOCKED`, 0 Funktionen auf verifiziertem Status |

## Was das Jahr gezeigt hat

1. **Prozessdichte und Fortschritt laufen auseinander.** August brachte 3.189 Commits ohne einen einzigen Pull Request, Oktober 220 substanzielle Merges. Beides war Arbeit, aber nur einer der beiden Monate ist nachprüfbar.
2. **Der Split war richtig und teuer.** 26 Repos entlang der Layer haben die Zuständigkeiten geklärt, aber über 20 Dependabot-Instanzen gleichzeitig aktiviert: 151 Bot-Merges allein im September, 29 Bot-PRs stehen heute noch offen.
3. **Ab Oktober kippt die Bilanz.** 129 neue Issues gegen 8 geschlossene im Oktober, im November und Dezember jeweils 0 geschlossene. Der Bestand wächst schneller als die Abarbeitung.
4. **Neuinitialisierungen kosten Nachweisfähigkeit.** Die Mai- und Juni-Arbeit ist in den beiden Hauptrepos nicht mehr als Commit belegbar, nur noch in `atclang` und der Hub-Historie. Das widerspricht dem eigenen Grundsatz, dass jede Behauptung eine API-Bestätigung braucht.
5. **Bulk-Importe verzerren jede Metrik.** 11.468 Commits an einem Tag sehen nach Produktivität aus und sind eine Datei-Kopie.
6. **Der größte Output des Jahres ist Papier, nicht Code.** 537 Standards gegen 0 verifizierte Funktionen. Das Regelwerk ist dem Produkt vorausgelaufen.
7. **CI-Ausfall plus Verzichtsentscheidung macht „grün“ zu einer lokalen Behauptung.** Seit 19.11. gibt es bewusst keinen verifizierten Status, was ehrlich ist, aber den Abstand zwischen `IMPLEMENTED` und `VERIFIED` offen hält.

## Offene Baustellen zum Jahresende ✅

- 238 offene Pull Requests ohne Dependabot, davon die gewichtigsten: [#264](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/pull/264) ADR-0002 VM-Kanonizität, [#265](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/pull/265) KECS-001 Org-Audit, [#262](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/pull/262) Katalog-Audit, [#133](https://github.com/A-TownChain-Okosystems/a-townchain/pull/133) und [#131](https://github.com/A-TownChain-Okosystems/a-townchain/pull/131) Generation-Boundary, [#149](https://github.com/A-TownChain-Okosystems/globus-os/pull/149) geschichteter Kernel.
- 165 offene Issues, darunter P0: [#132](https://github.com/A-TownChain-Okosystems/a-townchain/issues/132) fail-closed Opcode-Decoding, [#142](https://github.com/A-TownChain-Okosystems/atc-standards/issues/142) ShivaCore-Kernel-Ownership, [#145](https://github.com/A-TownChain-Okosystems/globus-os/issues/145) VFS-Migration, [#147](https://github.com/A-TownChain-Okosystems/globus-os/issues/147) RUSTSEC-2026-0620.
- SCR-0131 zur VM-Stilllegung ist seit 11.10.2026 PROPOSED und wartet auf eine Owner-Entscheidung. 📋
- 29 offene Dependabot-PRs, die niemand mehr einsammelt. ✅

## Belege und Reproduktion

Alle Kennzahlen lassen sich mit der öffentlichen GitHub-API gegen die Organisation `A-TownChain-Okosystems` nachrechnen. Die verwendeten Abfragen:

```text
GET /repos/{owner}/{repo}/commits?since=2025-12-05T00:00:00Z&per_page=1   -> Link-Header, letzte Seite = Commit-Anzahl
GET /search/commits?q=org:A-TownChain-Okosystems+committer-date:2026-11-01..2026-12-01
GET /search/issues?q=org:A-TownChain-Okosystems+type:pr+is:merged+merged:2026-10-01..2026-11-01
GET /search/issues?q=org:A-TownChain-Okosystems+type:issue+is:open
GET /repos/{owner}/{repo}/releases
GET /repos/A-TownChain-Okosystems/atc-standards/contents/registry/standards.yaml
GET /repos/A-TownChain-Okosystems/atc-standards/contents/registry/repositories.yaml
```

Kontrollsummen, die aufgehen müssen: die 30 Wochenwerte der Wochenchronik ergeben 28.337 Commits, 670 gemergte Pull Requests und 288 neue Issues, also exakt die Jahressummen. Die Commit-Zahlen pro Repository in der Repo-Landkarte summieren sich ebenfalls auf 28.337.

Zitierte Commit-Kurz-SHAs wurden einzeln über `GET /repos/{owner}/{repo}/commits/{sha}` aufgelöst und existieren zum Stand 05.12.2026.

## Methodik

Alle Zahlen stammen aus der GitHub REST- und Search-API für die Organisation `A-TownChain-Okosystems`, abgefragt am 05.12.2026. Commit-Zahlen pro Repo über den `Link`-Header des Commits-Endpunkts auf dem Default-Branch, Monatswerte über die Commit-Suche. Pull-Request- und Issue-Zahlen über die Search-API, getrennt nach `app/dependabot` als Autor. Der Jahresschnitt ist der 05.12.2025, faktisch also der gesamte Bestand. Release-Daten aus dem Releases-Endpunkt, Archiv-Status aus dem `archived`-Feld, Layer und Tier aus `atc-standards/registry/repositories.yaml`, Standard-Zahlen aus `standards.yaml` (537 Einträge, Stand main). Zitierte Commit-SHAs wurden einzeln gegen die API aufgelöst. Die Wochenwerte stammen aus 30 Suchfenstern für Commits (Montag bis Sonntag, ISO-KW), gemergte Pull Requests aus dem `closed_at` der gemergten PRs, Issues aus `created_at`. Die Wochensummen ergeben 28.337 Commits und 670 Merges und stimmen damit exakt mit der Jahresbilanz überein.
