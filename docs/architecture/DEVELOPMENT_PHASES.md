---
document_id: ATC-KAI-OS-PHASES-001
title: Development Phases
version: 0.2.0
status: DRAFT
type: Anlage zu ATC-KAI-OS-ROADMAP-001
updated: 2026-12-01
---

# Development Phases

| Phase | Inhalt | Eigentümer / SSOT | Austrittskriterium |
|---|---|---|---|
| 0 | Live-Audit, Architektur, Ownership, Standards und Blocker | a-townchain-ecosystem / atc-standards | aktuelle HEADs und Verantwortlichkeiten belegt; Soll-Ist-Matrix und Konfliktregister vollständig |
| 1 | Kryptografie, Identität, Serialisierung und gemeinsame Testvektoren | atc-standards + betroffene Quell-Repos | genehmigte, widerspruchsfreie Verträge und Golden Vectors |
| 2 | ShivaCore Microkernel | globus-os/modules/atc-shivacore/kernel | Boot, Memory, Scheduler, SMP, IPC, Syscalls, Capabilities und Security nachgewiesen |
| 3 | GlobusOS Betriebssystem | globus-os | Boot bis Login; Dienste, Storage, Treiber, Netzwerk, Shell, Update und Recovery auf HCL-Hardware |
| 4 | ATC-VM | a-townchain/components/vm | kanonische VM deterministisch, isoliert und conformance-getestet |
| 5 | ATCLang | atclang | Quelltext bis validiertem Bytecode; Ausführung auf kanonischer VM |
| 6 | A-TownChain L1 | a-townchain | Transaktionspipeline, Multi-Node-Konsens, State, Finalität und Restart Recovery nachgewiesen |
| 7 | Aurora-AI | aurora-ai | reproduzierbare Inferenz; Memory/Provenance und autorisierte Tool-Ausführung |
| 8 | Genesis Engine | genesis-engine | Projekt-/Scene-/Asset-Pipeline, Runtime und reproduzierbarer Build eines Beispielprojekts |
| 9 | Gesamtintegration, Security, E2E und Release | alle Quell-Repos; Integration in a-townchain-ecosystem | vereinbarte E2E-Szenarien, Security-, Recovery- und Release-Evidence bestanden |

Die Phasen beschreiben Gate-Abhängigkeiten und keine starre serielle
Entwicklungsreihenfolge. Unabhängige Domänen dürfen parallel entwickelt werden,
sofern Ownership, Schnittstellen und normative Verträge geklärt sind.

Eine Phase ist nicht abgeschlossen, weil Module existieren, sondern wenn das
Austrittskriterium mit SHA-gebundener Evidence gemäß der Qualitätsleiter der
Master Roadmap erfüllt ist. G0 ist die Voraussetzung für die Freigabe
größerer Implementierungsarbeit. Normative Konflikte werden ausschließlich
über atc-standards und den genehmigten SCR-Prozess entschieden.

Diese Anlage beschreibt keine aktuellen Gate-Ergebnisse und keinen
Implementierungsstatus.
