---
document_id: ATC-KAI-OS-DEPGRAPH-001
title: System Dependency Graph
version: 0.2.0
status: DRAFT
type: Anlage zu ATC-KAI-OS-ROADMAP-001
updated: 2026-12-01
---

# System Dependency Graph

Die Kanten beschreiben technische Integrationsabhängigkeiten, keine
ausschließlichen Entwicklungsblockaden. Jede Domäne kann isoliert entwickelt
und getestet werden, solange ihre veröffentlichten Verträge eingehalten werden.

## Systemkanten

- ShivaCore liefert Kernel-, Syscall-, IPC- und Capability-Dienste an GlobusOS.
- GlobusOS nutzt ShivaCore und stellt Userspace-, Treiber-, Storage-,
  Netzwerk- und Systemdienste bereit.
- Aurora-AI läuft als eigenständige Anwendung/Systemdienst in einer
  autorisierten GlobusOS-Umgebung; Ressourcenrechte werden durch die
  zuständigen OS-/Kernel-Capabilities begrenzt.
- ATCLang erzeugt Bytecode gemäß dem normativen Vertrag der kanonischen ATC-VM.
- ATC-VM validiert und führt Bytecode deterministisch aus.
- A-TownChain integriert die kanonische ATC-VM für Vertragsausführung;
  Chain-Netzwerk und nicht-contractbezogene Transaktionspfade dürfen nicht
  unnötig an die VM gekoppelt werden.
- Wallet/SDK sprechen mit A-TownChain über versionierte Transaktions- und
  RPC-Verträge.
- Genesis Engine stellt eigene Projekt-, Asset-, Scene-, Editor-, Build- und
  Runtime-Funktionen bereit.
- ATCLang kann über dokumentierte Sprach-/Runtime-Schnittstellen für
  Genesis-Projektlogik verwendet werden, sofern dies durch den zuständigen
  Vertrag festgelegt ist.
- Aurora-AI kann Genesis über autorisierte Tools unterstützen; Änderungen
  müssen nachvollziehbar, validierbar und rücksetzbar sein.
- A-TownChain kann über dokumentierte APIs Asset-/Transaktionsfunktionen für
  Genesis bereitstellen; dies ist eine optionale Produktintegration, keine
  Voraussetzung für die eigenständige Engine.
- atc-standards liefert normative Verträge an alle Systeme.
- a-townchain-ecosystem aggregiert Cross-Repo-Integration und Evidence, ist
  aber keine Implementierungs-SSOT.

## Kritischer Integrationspfad

Für Smart-Contract-E2E:
genehmigter Transaktions-/Kryptografievertrag → ATC-VM-Bytecode-Vertrag →
ATCLang-Backend → Wallet/SDK → Chain-Node → VM-Ausführung → State Commit →
Finalität → persistente Speicherung und Neustart-Recovery.

Für OS-/AI-E2E:
Boot-Firmware → ShivaCore → GlobusOS-Services → Capability-gesteuerter
Aurora-AI-Dienst → autorisierte Tool-Ausführung und Audit Evidence.

Für Genesis-E2E:
Genesis-Projekt → Asset-/Scene-/ECS-Pipeline → optionale ATCLang-Logik →
Aurora-unterstützte, überprüfte Änderung → reproduzierbarer Build → Runtime.

Diese Pfade sind Abnahmeziele, keine Behauptung, dass die Verbindungen bereits
implementiert oder verifiziert sind.
