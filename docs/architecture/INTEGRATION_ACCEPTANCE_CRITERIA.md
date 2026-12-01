---
document_id: ATC-KAI-OS-INTEGRATION-001
title: Integration Acceptance Criteria
version: 0.2.0
status: DRAFT
type: Anlage zu ATC-KAI-OS-ROADMAP-001
updated: 2026-12-01
---

# Integration Acceptance Criteria

| Integration | Abnahmekriterium | Status |
|---|---|---|
| ShivaCore + GlobusOS | sicherer Boot, Syscall-/IPC-/Capability-Authority, Ressourcenfreigabe und Recovery | nicht erhoben; G0-Audit erforderlich |
| ShivaCore + Aurora-AI | Ressourcen nur über Capabilities; Isolation fail-closed; keine AI-Authority über Kernel-/Security-Entscheidungen | nicht erhoben; G0-Audit erforderlich |
| GlobusOS + Aurora-AI | lokale Inferenz als kontrollierter Systemdienst mit Authentisierung, Berechtigungen und Audit | nicht erhoben; G0-Audit erforderlich |
| ATCLang + ATC-VM | Programm kompiliert, Bytecode unabhängig validiert, ausgeführt; identischer Zustandsübergang bei Wiederholung | nicht erhoben; G0-Audit erforderlich |
| ATC-VM + A-TownChain | deterministische Contract-Ausführung, begrenzte Ressourcen, definierte Fehler-/Rollback-Semantik und persistenter State | nicht erhoben; G0-Audit erforderlich |
| Wallet/SDK + A-TownChain | signierte Transaktion, Replay-Schutz, RPC-Roundtrip und Self-Custody | nicht erhoben; G0-Audit erforderlich |
| ATCLang + Genesis Engine | definierte Sprach-/Runtime-Schnittstelle; reproduzierbare Ausführung in einem Genesis-Projekt | Vertrag und Status zu erheben |
| Aurora-AI + Genesis Engine | autorisierte Tool-Aktion, überprüfbarer Diff, Validierung, Audit Record und Rollback | Vertrag und Status zu erheben |
| A-TownChain + Genesis Engine | optionale Asset-/Transaktionsintegration über dokumentierte APIs; keine direkte SSOT-Vermischung | Vertrag und Status zu erheben |
| Alle sieben Systeme | zusammenhängende E2E-Demonstration mit einem Kernel, einer L1-SSOT und einer kanonischen VM; keine parallelen Autoritäten | nicht erhoben; G0-Audit erforderlich |

Ein Integrationstest gilt nur mit exakter Komponenten-HEAD-SHA, Run-ID, Job,
Step, vollständigem Log, Testdaten und archiviertem Artefakt samt SHA-256 als
bestanden. Ein grüner Einzeljob ist kein Integrationsnachweis.

„Nicht erhoben“ bedeutet, dass in dieser Anlage kein aktueller Nachweis
bewertet wurde. Es bedeutet weder, dass die Funktion fehlt, noch dass sie
bereits vorhanden ist.
