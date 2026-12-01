---
document_id: ATC-KAI-OS-ROADMAP-001
title: KAI Ecosystem Master Completion Roadmap
version: 1.1.0
status: PROPOSED
type: Architecture Control Document, NICHT normativ
normative_authority: atc-standards (ATC-STD-000, ATC-ARCH-001, ATC-ARCH-002)
owner: Michael Wroblewski
created: 2026-11-17
updated: 2026-12-01
references: [ATC-ARCH-001, ATC-ARCH-002, ATC-STD-000, AD-008, ATC-BLOCKER-REGISTER-001]
annexes: [REPOSITORY_OWNERSHIP_MATRIX, SYSTEM_DEPENDENCY_GRAPH, IMPLEMENTATION_MATRIX, MISSING_MODULES_REGISTER, ARCHITECTURE_CONFLICTS, SECURITY_REQUIREMENTS, INTEGRATION_ACCEPTANCE_CRITERIA, DEVELOPMENT_PHASES]
---

# KAI Ecosystem – Master Completion Roadmap

> **Zweck:** Steuerungs- und Ausführungsroadmap für die vollständige Fertigstellung
> und Verifikation der sieben KAI-Kernsysteme. Dieses Dokument ist nicht normativ
> und ersetzt keine Standards, SCRs, komponenteneigenen SSOTs oder Governance-Gates.
> Verbindliche technische Verträge verbleiben bei `atc-standards`; fachliche
> Implementierungen verbleiben in den jeweils kanonischen Quell-Repositories.

## 1. Ziel und Definition von „vollständig fertig“

Das Ziel ist ein natives, eigenständig funktionsfähiges und integriertes
Technologieökosystem aus sieben Kernsystemen:

1. **ShivaCore** – Microkernel und Trusted Computing Base.
2. **GlobusOS** – Betriebssystem und Systemumgebung auf ShivaCore.
3. **A-TownChain** – Layer-1-Blockchain, Konsens, Transaktionen und State.
4. **ATC-VM** – kanonische virtuelle Maschine und deterministische Ausführung.
5. **ATCLang** – Programmiersprache, Compiler und Entwickler-Toolchain.
6. **Genesis Engine** – Game-/Software-Engine, Runtime und Creation Tooling.
7. **Aurora-AI** – eigenständiges KI-System, Modell-/Inferenz-/Agenten-Runtime.

„Fertig“ ist ein System nur, wenn seine genehmigten Anforderungen implementiert,
getestet, sicherheitsgeprüft, integriert und mit Evidence auf exakten Quellständen
nachgewiesen sind. Dokumentierte Zielarchitektur, vorhandener Code, erfolgreiche
Einzeltests oder grüne CI allein begründen keinen VERIFIED-Status.

Gesamtabschluss setzt voraus:
- alle sieben Systeme erfüllen ihre genehmigten komponentenspezifischen
  Abnahmekriterien;
- verpflichtende P0-Blocker und normative Konflikte sind geschlossen oder
  explizit durch zuständige Governance als akzeptiertes Residual behandelt;
- kritische Schnittstellen sind versioniert, implementiert und konform getestet;
- die vereinbarten Ende-zu-Ende-Szenarien bestehen auf exakten SHAs;
- Security-, Recovery-, Reproducibility- und Release-Gates sind bestanden;
- Betriebs-, Entwickler- und Wiederherstellungsdokumentation ist vollständig.

## 2. Systemgrenzen und Source-of-Truth-Regeln

| System / Domäne | Kanonische Implementierungsquelle | Verantwortungsgrenze |
|---|---|---|
| ShivaCore | `globus-os/modules/atc-shivacore/kernel/` in `globus-os` | Kernel, TCB, Syscalls, IPC, Capabilities |
| GlobusOS | `globus-os` | Userspace, Systemdienste, Treiber, Storage, Netzwerk, Shell, Desktop |
| A-TownChain | `a-townchain` | L1-Node, Konsens, Ledger, Validatoren, RPC, Wallet-/SDK-Verträge |
| ATC-VM | `a-townchain/components/vm` | Bytecode, Interpreter/Runtime, deterministische Vertragsausführung |
| ATCLang | `atclang` | Sprachdefinition, Compiler, Standardbibliothek, Toolchain |
| Genesis Engine | `genesis-engine` | Engine-Core, ECS, Rendering, Assets, Editor, Build und Runtime |
| Aurora-AI | `aurora-ai` | Modelle, Training/Inferenz, Memory, Agenten und Tool-Runtime |

Steuerung:
- `atc-standards` ist die normative SSOT.
- `a-townchain-ecosystem` ist Integrations-, Compliance- und Evidence-Control-Plane,
  keine zweite Implementierungsautorität.
- Importierte Subtrees/Snapshots sind keine eigenständigen SSOTs und beweisen
  weder Aktualität noch End-to-End-Funktion.
- Keine zweite Kernel-, VM-, Konsens-, Wallet- oder Tool-Runtime-Implementierung
  aufbauen, wenn bereits eine kanonische Implementierung existiert.
- Änderungen an normativen Verträgen erfolgen ausschließlich über den
  vorgesehenen Standard-/SCR-Prozess.

Die Ownership-Tabelle ist vor jeder komponentenübergreifenden Änderung gegen
die aktuelle Repository-Registry und die jeweiligen Default-Branch-HEADs zu
prüfen. Die hier genannten Pfade beschreiben die bekannte Ownership-Baseline,
nicht den Nachweis eines aktuellen Implementierungsstands.

## 3. Architektur- und Integrationsprinzipien

- **Standalone First · Native Implementation · Ecosystem Second.**
- **Single Source of Truth:** genau eine normative und eine fachliche
  Implementierungsautorität je Verantwortungsbereich.
- **Catalog First, Implementation Second:** vorhandene Module, Standards,
  Schnittstellen und Registries zuerst inventarisieren.
- **CI-First Engineering Gate:** Änderungen erhalten passende Tests und
  automatisierte Gates vor Merge.
- **Security by Construction:** Least Privilege, Capability Enforcement,
  deterministische Verträge, sichere Defaults und nachvollziehbare Aktionen.
- **Evidence before status:** keine Reifegradbehauptung ohne exakte Evidence.
- **Parallel development, controlled integration:** unabhängige Domänen dürfen
  parallel arbeiten; gemeinsame Schnittstellen müssen vorher geklärt sein.

## 4. Entwicklungs- und Fertigstellungsphasen

| Phase | Schwerpunkt | Hauptresultat | Exit-Gate |
|---|---|---|---|
| 0 | Live-Audit, Architektur, Ownership, Standards und Blocker | verifizierte Ausgangsbasis, Soll-Ist-Matrix, Abhängigkeits- und Vertragsregister | G0 |
| 1 | Kryptografie, Identität, Serialisierung und gemeinsame Testvektoren | widerspruchsfreie, genehmigte Verträge | G1 |
| 2 | ShivaCore | getesteter Kernel, Boot, Memory, Scheduler, IPC, Capabilities, SMP und Security | G2 |
| 3 | GlobusOS | bootfähiges, benutzbares OS mit Diensten, Treibern, Storage, Netzwerk, Shell und Login | G3 |
| 4 | ATC-VM | deterministische, isolierte Runtime mit State-, Gas- und Fehlersemantik | G4 |
| 5 | ATCLang | vollständiger Compilerpfad bis validiertem VM-Bytecode | G5 |
| 6 | A-TownChain | vollständige Transaktions-, Konsens-, State-, Finality- und Recovery-Kette | G6 |
| 7 | Aurora-AI | reproduzierbare Modell-/Inferenz-Runtime und autorisierte Agenten-/Tool-Ausführung | G7 |
| 8 | Genesis Engine | benutzbare Engine-Runtime, Editor-/Asset-/Build-Pipeline und Beispielprojekt | G8 |
| 9 | Systemintegration, Security, E2E und Release | alle vereinbarten E2E-Szenarien und Release-Nachweise | G9 |

Phasen beschreiben Gate-Abhängigkeiten, nicht die Pflicht zu rein sequenzieller
Entwicklung. ShivaCore/GlobusOS, Blockchain, VM/ATCLang, Aurora-AI und Genesis
Engine können in getrennten Arbeitssträngen parallel entwickelt werden, sofern
ihre Verträge und Voraussetzungen stabil sind. Die VM-/ATCLang-/Chain-Integration
wird inkrementell getestet.

## 5. Systembezogene Fertigstellungsziele

### 5.1 ShivaCore – Microkernel

Arbeitspakete: reproduzierbarer Boot; CPU-/Exception-/Interrupt-Behandlung;
virtueller Speicher und Schutzdomänen; Scheduler und SMP/AP-Initialisierung;
IPC; versionierte Syscall-ABI; Capability Enforcement und Ressourcenfreigabe;
ELF-Ladevertrag; Treibergrenzen; Fehlerbehandlung und Recovery.

Abnahme: QEMU- und definierte Intel-/AMD-Referenzmatrix; Boot- und
Mehrkernnachweis; User-/Kernel-Mode-Trennung; Syscall-/IPC-/Capability-Tests;
ELF-Vertrags- und Speicherisolationstests; reproduzierbare Kernel-Artefakte.
Hardware-Unterstützung wird nur für tatsächlich geprüfte HCL-Konfigurationen
behauptet.

### 5.2 GlobusOS – Betriebssystem

Arbeitspakete: Boot-/Init-Kette; Prozess- und Dienstverwaltung; Userspace;
Dateisystem und persistenter Storage; Device-/Driver-Framework; NVMe/SATA/USB;
Ethernet und TCP/IP; Benutzer-/Rechteverwaltung; Paket- und Update-System;
Recovery; native Shell/Automatisierung; GUI/Window Manager/Desktop.

Abnahme: Boot bis Login auf unterstützter Hardware; Benutzerverwaltung;
persistente Speicherung; geprüfte Geräte- und Netzwerkpfade; Installation und
Update einer Anwendung; Recovery-Test; dokumentierte Desktop-/Shell-Funktionen.

### 5.3 A-TownChain – Layer 1

Arbeitspakete: Genesis State; Transaktionsannahme, Signatur- und Replay-Prüfung;
Mempool; Konten und Salden; Blockproduktion und -validierung; Konsens und
Validator-Lifecycle; kryptografisch prüfbare Stimmen/Quorum Certificates;
gewichtete Finalität; persistenter State und State Root; Rewards; P2P;
RPC; Wallet/SDK; Multi-Node-Betrieb und Restart Recovery.

Bekannte Prüfprioritäten aus vorangegangenen Audits sind erneut am aktuellen
HEAD zu verifizieren: tatsächlicher Transaktionspfad statt leerer
Konsenssimulation; Einbindung der kanonischen VM in den Node; Commit-Reihenfolge;
State-Root im aktiven Blockmodell; persistente Finalitätsnachweise;
Validator-/Stake-Konsistenz; Integer-basierte Quorum-Arithmetik und signierte
Votes. Diese Punkte sind Prüfaufträge, keine ungeprüfte Behauptung über den
heutigen HEAD.

Konsens-/Kryptografie- und Serialisierungsentscheidungen bleiben gesperrt,
bis die normativen Konflikte in `atc-standards` entschieden und durch
Golden Vectors, Roundtrip- und Multi-Node-Tests belegt sind. Insbesondere
Signaturverfahren und Amount-Feldbreite dürfen nicht durch Dokumentations-
oder Implementierungsänderungen stillschweigend festgelegt werden.

Abnahme: signierte Transaktionen zwischen Konten; mehrere unabhängige Nodes;
deterministische Block-/State-Validierung; nachgewiesene Finalität;
persistente Speicherung und Neustart-Recovery; Wallet/RPC-Roundtrip;
Langzeit-, Last- und Sicherheitsprüfungen. Mainnet bleibt bis zur gesonderten
Freigabe aller Mainnet-Gates gesperrt.

### 5.4 ATC-VM – virtuelle Maschine

Arbeitspakete: normatives Bytecode-Format und Decoder; Opcode-Abdeckung;
Interpreter; Stack-/Memory-Grenzen; Storage; deterministische Ressourcen-
/Gas-Messung; Fehler- und Rollback-Semantik; State-Transition; Sandboxing;
Golden Vectors und unabhängige Conformance Tests.

Die bekannte ATCB-/ATCE-Formatbaseline ist gegen den aktuellen normativen
Standard und die kanonische Implementierung zu prüfen. Dokumentierte
Grenzwerte sind erst nach dieser Prüfung als freigegebene Vertragswerte zu
behandeln.

Abnahme: identische Ausführungsergebnisse auf konformen Nodes; definierte
Grenz- und Fehlerfälle; deterministische Gas-/Ressourcenmessung; persistente
State-Übergänge; Fuzzing und Conformance-Suite.

### 5.5 ATCLang – Programmiersprache

Arbeitspakete: Sprachspezifikation; Lexer/Parser/AST; Typsystem und
semantische Analyse; Compiler-IR; Bytecode-Backend; Standardbibliothek;
Diagnostik; Paketverwaltung; Formatter/Linter/Debugger; IDE-/LSP-Integration;
Dokumentation und Conformance-Suite.

Abnahme: Quellprogramm kompilieren; reproduzierbaren Bytecode erzeugen;
Bytecode unabhängig validieren; in der kanonischen ATC-VM ausführen;
Contract deployen und über die Chain aufrufen. Compiler und VM müssen dieselbe
versionierte Bytecode-Spezifikation erfüllen.

### 5.6 Aurora-AI

Arbeitspakete: bestehende native Modellarchitektur; Tokenizer und Datenpipeline;
reproduzierbares Training/Fine-Tuning; Inferenz-Runtime; Modellversionierung
und Signaturprüfung; Memory/Context; Knowledge/Provenance; Agentenplanung;
Tool-Runtime; ModelHub; Evaluation, Deployment und Observability.

P0-Prüfbereiche: Memory Ownership, Provenance, Retention und Löschbarkeit;
Side-Effect-Autorisierung; eindeutige Runtime-/Tool-Execution-SSOT;
ModelHub-Adapter und Modellfreigaben. Python bleibt außerhalb des
System-/Security-/Consensus-/Execution-TCB gemäß geltendem Standard.

Abnahme: reproduzierbare Modellartefakte; funktionsfähige Inferenz;
Tokenizer-Kompatibilität; nachvollziehbare Datenherkunft; Capability-/Policy-
kontrollierte Tool-Aufrufe; Regression, Benchmark und Safety Evaluation;
Wiederherstellbarkeit und dokumentierte Deployment-Schnittstelle.

### 5.7 Genesis Engine

Arbeitspakete: Engine-Core und Projektformat; Scene-System und ECS;
Rendering; Physik; Animation; Audio; Asset-Import/-Pipeline; Scripting und
Erweiterungsschnittstellen; Editor/Creation Studio; Build-System; Runtime;
Test-/Debug-Werkzeuge; Deployment.

Aurora-Integration erfolgt ausschließlich über versionierte und autorisierte
Tool-/Service-Schnittstellen. KI-generierte Änderungen benötigen nachvollziehbare
Diffs, Validierung und Rollback-Möglichkeit. Genesis bleibt eine eigenständige
Engine und wird nicht auf eine Aurora-Oberfläche reduziert.

Abnahme: Projekt anlegen; Assets importieren; Szene erstellen; Logik
implementieren; Projekt in der Runtime ausführen; automatisierte Tests starten;
reproduzierbaren Build für eine unterstützte Zielplattform erzeugen.

## 6. Kritische Integrationsverträge

| Verbindung | Abnahmekriterium |
|---|---|
| ShivaCore → GlobusOS | Boot, Syscalls, IPC, Capabilities und Ressourcenlebenszyklus |
| ShivaCore → Aurora-AI | KI-Ressourcen nur über autorisierte Capabilities; Isolation fail-closed |
| GlobusOS → Aurora-AI | lokale Inferenz als kontrollierter Systemdienst |
| ATCLang → ATC-VM | Compiler-Bytecode wird unabhängig validiert und deterministisch ausgeführt |
| ATC-VM → A-TownChain | Contract-Ausführung, Gas, State-Transition und Rollback im Node |
| Wallet/SDK → A-TownChain | signierte Transaktion, Replay-Schutz, RPC-Roundtrip und Self-Custody |
| ATCLang/SDK → Genesis | stabile Entwickler- und Scripting-Schnittstelle |
| Aurora-AI → Genesis | autorisierte Projekt-/Asset-/Szenenaktionen mit Diff und Review |
| A-TownChain → Genesis | optionale Asset-/Transaktionsintegration über dokumentierte APIs |
| Gesamtökosystem | zusammenhängende Demonstration ohne doppelte Kernel-/VM-/Ledger-Autorität |

Jeder Vertrag benötigt Owner, Version, Schema/ABI, Fehlersemantik,
Kompatibilitätsregeln, Security-Anforderungen, Conformance Tests und
Deprecation-Verfahren. Verbindliche Verträge werden in der zuständigen SSOT
normativ gepflegt.

## 7. Ende-zu-Ende-Abnahmeszenarien

- **E2E-OS:** UEFI/Bootloader → ShivaCore → GlobusOS-Services → Login →
  persistente Datei → Netzwerkzugriff → Recovery/Neustart.
- **E2E-Contract:** ATCLang-Quelltext → Compiler → Bytecode-Validierung →
  Wallet-Signatur → Mempool → Node → ATC-VM → State Commit → Finalität →
  RPC-Abfrage und Restart Recovery.
- **E2E-AI:** Aufgabe → Agentenplan → Policy-/Capability-Prüfung →
  Tool-Ausführung → Ergebnisvalidierung → Provenance/Audit Record.
- **E2E-Genesis:** Projekt → Asset-Import → Scene/ECS → Aurora-unterstützte,
  überprüfte Änderung → Build → Runtime-Ausführung.
- **E2E-System:** GlobusOS auf unterstützter Hardware → Aurora-Dienst →
  Genesis-Projekt → ATCLang-/VM-Ausführung → A-TownChain-Transaktion →
  verifizierbarer Zustand.

Jedes Szenario muss auf festgehaltenen Komponenten-SHAs wiederholbar sein.
Teilerfolge und nicht unterstützte Transfers sind getrennt auszuweisen.

## 8. Qualitätsleiter und Evidence-Vertrag

Zulässige Zustände:
- `IMPLEMENTED`: Implementierung am angegebenen Quellstand vorhanden.
- `TESTED`: relevante Tests bestanden und nachvollziehbar.
- `CI_VERIFIED`: relevante automatisierte Gates bestanden.
- `E2E_VERIFIED`: systemübergreifendes Szenario bestanden.
- `VERIFIED`: vollständige Anforderung, Security, Integration und Evidence
  gemäß zuständigem Abnahmekriterium erfüllt.
- `RESIDUAL`, `BLOCKED`, `EXCLUDED`: mit Begründung und Owner dokumentiert.

Pflichtfelder je Nachweis:
1. Repository, Default-Branch und vollständige HEAD-SHA.
2. Pfad, Symbol/Zeilenbereich und Blob-SHA.
3. Anforderungs-/Standard-/SCR-Referenz.
4. GitHub Actions Run-ID, Workflow, Job, Step und Logs.
5. Testresultat und relevante Testdaten.
6. Artefakt und SHA-256.
7. Security-/Review-Status.
8. offene Risiken, Blocker, Ausnahmen und Nachweisdatum.

CI grün ≠ VERIFIED. Ein Status darf nicht von einem älteren Commit auf einen
neueren HEAD übertragen werden.

## 9. GitHub-Ausführung und Governance

- Roadmap und Cross-Repo-Evidence werden im Ecosystem-Control-Plane-Repository
  verwaltet; technische Änderungen erfolgen in der jeweiligen kanonischen SSOT.
- Vor jedem Arbeitspaket: Live-HEAD, Branch, Ownership, Standards, Abhängigkeiten,
  offene PRs/Issues und bestehende Tests prüfen.
- Jedes Arbeitspaket erhält Issue/PR, Owner, Scope, Abhängigkeiten,
  Akzeptanzkriterien, Testplan, Rollback-Plan und Evidence-Pflicht.
- Normative Änderungen benötigen SCR und Freigabe im Standard-Repository.
- Keine direkten fachlichen Implementierungscommits im Umbrella-Repository.
- Keine großflächige Refaktorierung oder Architekturänderung, solange ein
  relevanter Boot-/Build-/Testlauf noch belastbare Ergebnisse liefert.
- Blocker werden im zuständigen Blocker-Register geführt; keine Duplikate
  außerhalb des bestehenden Registers anlegen.
- Release- und Mainnet-Entscheidungen bleiben separate, explizite Gates.

## 10. Ressourcen- und Terminplanung

Die Phasen sind eine Abhängigkeits- und Gate-Planung, keine Termin-Zusage.
Ein belastbarer Zeitplan entsteht erst nach G0 mit:
- bestätigtem Live-Inventar und aktuellen HEAD-SHAs;
- geschätztem Aufwand je Arbeitspaket;
- verfügbarem Entwickler-/Agenten-Durchsatz;
- Hardware-, Trainings- und CI-Kapazitäten;
- externen Abhängigkeiten und Governance-Durchlaufzeiten;
- kritischem Pfad und messbaren Exit-Kriterien.

Unabhängige Arbeitsstränge dürfen parallel laufen. Kritische Verträge,
Security-Grenzen und gemeinsame Integrationsumgebungen sind zentral zu steuern.
Keine Prozent-Fertigstellung ohne definierte, gewichtete Anforderungen und
Evidence.

## 11. Unmittelbare Startreihenfolge

1. **G0 Read-only Audit:** aktuelle Default-Branch-HEADs und vollständige
   Repository-/Ownership-Inventur erheben; keine Produktcodeänderungen.
2. **Soll-Ist-Traceability:** jede genehmigte Anforderung einem Modul,
   Repository, Test und Evidence-Status zuordnen.
3. **Konfliktauflösung:** bestehende offene Architektur-/Normkonflikte mit
   zuständigen SSOT-Ownern und SCRs bearbeiten.
4. **Arbeitspakete:** P0/P1/P2 aus Live-Befunden ableiten, Abhängigkeiten und
   Exit-Kriterien festlegen, bestehende Issues wiederverwenden.
5. **Gate-basierte Umsetzung:** erst nach G0-Freigabe Implementierung starten;
   PR-/CI-/Evidence-Disziplin für jeden Schritt anwenden.
6. **E2E und Release:** Integration, Security, Recovery und Reproducibility
   auf exakten SHAs nachweisen.

## 12. Änderungsverlauf

| Version | Datum | Änderung |
|---|---|---|
| 1.0.0 | 2026-11-17 | Erste Roadmap mit sechs Entwicklungsdomänen |
| 1.1.0 | 2026-12-01 | Konsolidierung auf sieben Kernsysteme; Genesis Engine ergänzt; Systemgrenzen, Abnahmekriterien, E2E, Evidence und gate-basierte Ausführung erweitert |

## 13. Dokumentgrenze

Dieses Dokument ist ein übergeordneter Ausführungsplan. Es behauptet keinen
aktuellen Fertigstellungsgrad und enthält keine neuen normativen technischen
Entscheidungen. Der Live-Status jeder Komponente ergibt sich ausschließlich
aus aktuellen Quell-Repositories, Standards, Blocker-Registern und
SHA-gebundener Evidence. Bei Abweichungen haben genehmigte Standards und
kanonische Quell-Repositories Vorrang.
