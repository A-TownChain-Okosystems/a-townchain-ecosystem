# KAI-LIVE-AUDIT-2026-12-01

**Abgleich des tatsächlichen Funktionsbestands gegen `ATC-COMPONENT-FUNCTION-CATALOG-001`** · Fassung 2

- Erhoben: 01.12.2026, Live-Audit von 33 Organisations-Repositories
- Status: **Audit- und Abgleichsbericht**, kein Standard, kein neues Register
- Diese Fassung ergänzt vier belegte, aber fehlende Funktionen und entfernt sieben Doppelungen. Beides ist unten begründet und einzeln nachprüfbar.
- Der Name `KAI-SYSTEM-FUNCTION-MASTER-001` wird bewusst nicht getragen: der Master-Katalog existiert als `docs/architecture/ATC-COMPONENT-FUNCTION-CATALOG-001.json`. Ein zweiter wäre die konkurrierende Funktionsverwaltung, die der Auftrag ausschließt.

## 0. Änderungen in dieser Fassung

**Ergänzt (4).** Im Code vorhanden, im Katalog nicht geführt. Jede Ergänzung ist am HEAD verifiziert.

| ID | Funktion | Beleg | Befund |
|---|---|---|---|
| KAI-FN-OS-21 | **ATCFS-Treiber (Userspace)** | `modules/atc-globus-fs/src/atcfs_driver.atc`<br>`module atcfs_driver {` | 49 Zeilen Userspace-Treiber gegen 731 Zeilen Dateisystem im Kernel. Die Lage widerspricht der Regel, dass Dateisysteme in den Userspace gehören. |
| KAI-FN-OS-22 | **Keystore / Schlüsselverwaltung** | `system/identity/src/keystore.rs`<br>`pub struct ProtectedKey {` | Schlüssel verlassen die Keystore-Grenze nicht; `SignRequest` signiert ohne Schlüsselexport. |
| KAI-FN-OS-23 | **Identity-Transaktionsjournal** | `system/identity/src/transaction_journal.rs`<br>`pub trait JournalBackend {` | Journal mit eigenem Backend-Trait; Zustand je Transaktion explizit modelliert. |
| KAI-FN-OS-24 | **VFS-Journal (Crash-Konsistenz)** | `system/vfs/src/journal.rs`<br>`pub enum JournalOp {` | Operationen werden mit Checksumme protokolliert; Recovery liegt in `vfs/src/recovery.rs`. |

**Entfernt (7).** Kriterium: eine Fähigkeit, ein Eintrag. Entfernt wurde nur, wo ein zweiter Eintrag dieselbe Fähigkeit desselben Dienstes beschrieb. Der verbleibende Eintrag ist jeweils der mit der engeren Bindung.

| entfernt | Funktion | ersetzt durch | Grund |
|---|---|---|---|
| KAI-FN-AI-14 | Audit Logging | KAI-FN-PLT-09 | identische Datei `atc-aurora-core/src/audit.rs`; Audit ist Plattformfähigkeit, nicht Aurora-Fähigkeit |
| KAI-FN-PLT-03 | KAI Security | KAI-FN-OS-07 | gleicher Dienst `system/security`; OS-07 bindet die konkrete Capability-Registry, PLT-03 nur den Crate-Root |
| KAI-FN-PLT-04 | KAI IPC | KAI-FN-OS-11 | gleicher Dienst `system/ipc`; OS-11 bindet den Channel, PLT-04 nur den Crate-Root |
| KAI-FN-PLT-06 | KAI Networking | KAI-FN-OS-08 | gleicher Dienst `system/net`; OS-08 bindet den Socket, PLT-06 nur den Crate-Root |
| KAI-FN-PLT-11 | KAI Package Manager | KAI-FN-OS-13 | gleiche Fähigkeit Paketverwaltung, zwei Einträge; OS-13 bleibt als der Dienst |
| KAI-FN-PLT-12 | KAI Service Manager | KAI-FN-OS-12 | identische Datei `system/services/src/lib.rs` |
| KAI-FN-PLT-14 | KAI Monitoring | KAI-FN-OS-18 | identische Datei `system/diagnostics/src/lib.rs` |

**Nicht entfernt.** Die 15 Lücken bleiben stehen. Sie sind nicht sinnlos, sondern unbelegt; sie zu löschen würde den Bestand schönen. Ebenso bleiben Funktionen, die nur teilweise oder gar nicht im Build sind (`KRN-07`, `OS-17`), mit ausdrücklichem Vermerk.


### 0.1 Korrekturlauf – GlobusOS-HEAD, Layer und Status

Die 53 GlobusOS-Datensätze wurden auf den aktuellen `main`-HEAD `b4d506cbff0c0d370fe0ef5507114b66159f175f` revalidiert. Für alle **51 Datensätze mit Quellpfad** stimmt der zuvor gebundene Blob-SHA weiterhin exakt überein. Zwei Datensätze (`KAI-FN-KRN-12`, `KAI-FN-HW-03`) besitzen weiterhin keinen Quellpfad und bleiben ohne Beleg. Die `head`-Felder der 53 GlobusOS-Datensätze sind auf den geprüften HEAD aktualisiert; Blob-SHAs wurden nicht verändert.

**Layer-Korrektur:** `ARCHITECTURE.md` definiert L0–L7 als Verantwortungsdomänen, nicht als technische Laufzeitreihenfolge. L0 umfasst System/GlobusOS/Kernel/Netzwerk; L1 umfasst kanonische Persistenz und Storage; L7 umfasst Anwendungen und Benutzeroberflächen; X umfasst Identität, Capability, Autorisierung, Kryptografie, Audit und Observability. Daraus folgen die korrigierten Zuordnungen in den Datensätzen und Tabellen: Benutzer-/Login-/Rechteverwaltung und KAI Identity → X; Paketverwaltung/Update → L0; GUI/Shell/Desktop-Greeter → L7; Monitoring/Logging/Keystore → X; ATCFS/VFS-Journal und Identity-Transaktionsjournal → L1.

**Statuskorrekturen:**
- `KAI-FN-OS-17`: JSON-Status an den bereits im Bericht ausgewiesenen Befund angepasst: Legacy-Pfad `kernel-src-uncompiled`, daher nicht im aktiven Build.
- `KAI-FN-OS-21`: von `IMPLEMENTED` auf `SPLIT/OFFEN/NICHT IM BUILD/STUB` korrigiert. Der ATCLang-Treiber enthält TODOs und Default-Rückgaben.
- `KAI-FN-OS-23`: auf `ABSTRAKTION` herabgestuft. Codec/State-Machine/Backend-Trait existieren, aber kein produktiver dauerhafter Backend-Adapter und keine integrierte Replay-/Reconciliation-Freigabe.
- `KAI-FN-OS-24`: auf `SPLIT/OFFEN/NICHT IM BUILD/STUB` herabgestuft. Das Journal ist eine In-Memory-Vec ohne persistenten BlockDevice-/Flush-Pfad; Crash-Recovery über Neustarts ist nicht nachgewiesen.

Diese Korrekturen ändern nicht die Gesamtzahl 136/121/15. Sie ändern ausschließlich die Genauigkeit von HEAD-Bindung, Architekturdomäne und Implementierungsstatus. Der Quelltextbeleg bleibt von funktionaler Verifikation getrennt.

## 1. Befund

Der Katalog ist strukturell reif und inhaltlich dünn: 104 Funktionsverträge für 31 Komponenten, **keiner funktional verifiziert**, alle `RESIDUAL` oder `BLOCKED`. Gleichzeitig ist die Software vollständiger als der Katalog: ShivaCore 3 Verträge gegen 13 belegte Funktionen, GlobusOS 3 gegen 24, A-TownChain 3 gegen 18, Genesis Engine 2 gegen 14. Eine **Hardware-Komponente fehlt vollständig**, obwohl 8 von 18 Hardwarefunktionen unbelegt sind und drei davon den ersten echten Login blockieren.

## 2. Was bereits existiert (und deshalb nicht ersetzt wird)

| Bestand | Ort | Stand |
|---|---|---|
| Funktionskatalog, 31 Komponenten, 104 Verträge | `a-townchain-ecosystem/docs/architecture/ATC-COMPONENT-FUNCTION-CATALOG-001.json` | `BASELINE_RESIDUAL`, Release `BLOCKED`, 0 verifiziert |
| Datei- und Symbolinventar mit Schema | `a-townchain-ecosystem/catalog/` | `IN_PROGRESS`: 8 von 33 Repos erfasst |
| Architekturkonflikte | `docs/architecture/ARCHITECTURE_CONFLICTS.md` | gepflegt |
| Normative Anforderungen | `atc-standards` | von diesem Audit nicht berührt |

## 3. Methodik

1. Alle 33 Repositories am 01.12.2026 von `origin` geholt, HEAD je Repo gebunden (Annex).
2. Je Funktion: kanonischer Pfad, Datei auf exaktem HEAD gelesen, **Blob-SHA** gebunden, erwartetes Symbol im Quelltext nachgewiesen.
3. Kein Symbol gefunden bedeutet `KEIN BELEG`.
4. Testläufe nur, wo sie tatsächlich liefen (Abschnitt 5).
5. Doppelungen über SHA-256 aller `.rs`-Blobs gemessen (Abschnitt 6.5), zusätzlich über identische Pfade je Dienst.

### Sechs Pflichtfragen, je Funktion beantwortet

Jede Zeile in Abschnitt 4 beantwortet: **Funktion** (Name), **Warum** (Zweck), **Komponente** (Owner), **Verbindungen** (braucht, genutzt von), **Architekturposition** (L0 bis L7, X), **Technologien und Schnittstellen**.

### Statusleiter

| Status | Bedeutung |
|---|---|
| ✅ IMPLEMENTED | Quelltext auf dem HEAD vorhanden, Symbol verifiziert, Blob-SHA gebunden. Verdrahtung nicht je Funktion geprüft. |
| 🔲 ABSTRAKTION | Typ oder Trait vorhanden, produktive Implementierung fehlt. |
| ⚠️ SPLIT / OFFEN / NICHT IM BUILD / STUB | existiert, aber ohne eindeutige Autorität, außerhalb des Builds oder als Hülle. |
| ❌ KEIN BELEG | Kein Quelltextnachweis im gesamten Bestand. |

`CI_VERIFIED`, `E2E_VERIFIED` und `VERIFIED` werden **nirgends** vergeben.

## 4. Funktionskatalog (136 Einträge, sechs Pflichtfragen je Zeile)

Stand nach dieser Fassung: **136 Funktionen**, davon **121 mit Quelltextbeleg** (88 %), **15 ohne Beleg**.

| Gruppe | Funktionen | mit Beleg | ohne Beleg | Katalogverträge | Deckung |
|---|---|---|---|---|---|
| ShivaCore | 14 | 13 | 1 | COMP-SHIVA | 3 Verträge, 10 Funktionen ohne Vertrag |
| GlobusOS | 24 | 24 | 0 | COMP-GLOBUS | 3 Verträge, 21 Funktionen ohne Vertrag |
| A-TownChain | 19 | 18 | 1 | COMP-CHAIN | 3 Verträge, 15 Funktionen ohne Vertrag |
| ATC-VM | 11 | 11 | 0 | COMP-VM | 29 Verträge, feiner als dieses Audit |
| ATCLang | 13 | 10 | 3 | COMP-LANG | 10 Verträge, deckungsgleich |
| Aurora-AI | 14 | 13 | 1 | COMP-AURORA | 4 Verträge, 9 Funktionen ohne Vertrag |
| Genesis Engine | 15 | 14 | 1 | COMP-GENESIS | 2 Verträge, 12 Funktionen ohne Vertrag |
| KAI Services | 8 | 8 | 0 | verteilt | — |
| Hardware | 18 | 10 | 8 | keine Komponente | keine Komponente im Katalog |

### 4.1 ShivaCore

| ID | Funktion | Warum | Komponente | Verbindungen | Position | Technologien / Schnittstellen | Status |
|---|---|---|---|---|---|---|---|
| KAI-FN-KRN-01 | **Boot-Initialisierung** | Hardware und Kernel initialisieren, dann in die Service-Schicht übergeben | globus-os<br>`modules/atc-shivacore/kernel/src/kernel_init.rs` | braucht: nichts | genutzt von: KAI-FN-KRN-02, KAI-FN-KRN-03, KAI-FN-KRN-14, KAI-FN-HW-02, KAI-FN-HW-04, KAI-FN-HW-11 | L0 | UEFI-Bootloader, ELF, eigenes Boot-Protokoll | ✅ IMPLEMENTED |
| KAI-FN-KRN-02 | **CPU-Erkennung** | CPU-Fähigkeiten erkennen, optionale Instruktionssätze absichern | globus-os<br>`modules/atc-shivacore/kernel/src/hal/cpu.rs` | braucht: KAI-FN-KRN-01 | genutzt von: KAI-FN-KRN-05, KAI-FN-HW-15 | L0 | CPUID, MSR, XCR0 | ✅ IMPLEMENTED |
| KAI-FN-KRN-03 | **Speicherverwaltung (physisch)** | RAM verwalten, Frames vergeben und zurücknehmen | globus-os<br>`modules/atc-shivacore/kernel/src/memory_manager.rs` | braucht: KAI-FN-KRN-01 | genutzt von: KAI-FN-KRN-04 | L0 | Memory Map aus Boot-Info, Bitmap-Allokator | ✅ IMPLEMENTED |
| KAI-FN-KRN-04 | **Virtuelle Speicherverwaltung** | Prozesse isolieren, Mapping und Unmapping mit Frame-Ownership | globus-os<br>`modules/atc-shivacore/kernel/src/vmm.rs` | braucht: KAI-FN-KRN-03 | genutzt von: KAI-FN-KRN-06 | L0 | MMU, 4-Level-Paging, PML4 | ✅ IMPLEMENTED |
| KAI-FN-KRN-05 | **Interrupt-Verarbeitung** | Hardwareereignisse kontrolliert behandeln | globus-os<br>`modules/atc-shivacore/kernel/src/interrupts.rs` | braucht: KAI-FN-KRN-02 | genutzt von: KAI-FN-KRN-08, KAI-FN-KRN-11, KAI-FN-KRN-13, KAI-FN-HW-17 | L0 | IDT, Local APIC, IOAPIC, MSI | ✅ IMPLEMENTED |
| KAI-FN-KRN-06 | **Prozessverwaltung** | Programme als isolierte Adressräume ausführen | globus-os<br>`modules/atc-shivacore/kernel/src/process.rs` | braucht: KAI-FN-KRN-04 | genutzt von: KAI-FN-KRN-07, KAI-FN-OS-03 | L0 | Scheduler, Adressraum, ELF-Loader | ✅ IMPLEMENTED |
| KAI-FN-KRN-07 | **Threadverwaltung** | Parallele Ausführung innerhalb eines Prozesses | globus-os<br>`modules/atc-shivacore/legacy/kernel-src-uncompiled/threads.rs` | braucht: KAI-FN-KRN-06 | L0 | Scheduler-Kontext, Stack | ⚠️ NICHT IM BUILD |
| KAI-FN-KRN-08 | **System Calls** | Kontrollierter Übergang Userspace zu Kernel | globus-os<br>`modules/atc-shivacore/kernel/src/syscall.rs` | braucht: KAI-FN-KRN-05 | genutzt von: KAI-FN-KRN-09, KAI-FN-OS-01 | L0 | SYSCALL/SYSRET, stabile Kernel-ABI | ✅ IMPLEMENTED |
| KAI-FN-KRN-09 | **IPC** | Prozesse und Dienste kommunizieren lassen | globus-os<br>`modules/atc-shivacore/kernel/src/ipc.rs` | braucht: KAI-FN-KRN-08 | genutzt von: KAI-FN-KRN-10, KAI-FN-OS-11 | L0 | Kernel-IPC, Channels, Rechte | ✅ IMPLEMENTED |
| KAI-FN-KRN-10 | **Capability Security** | Zugriffsrechte begrenzen, fail-closed | globus-os<br>`modules/atc-shivacore/kernel/src/capability.rs` | braucht: KAI-FN-KRN-09 | genutzt von: KAI-FN-OS-07 | L0 | Capability-Tabelle, Cap-Authority | ✅ IMPLEMENTED |
| KAI-FN-KRN-11 | **Timer** | Zeitbasis für Scheduling und Timeouts | globus-os<br>`modules/atc-shivacore/kernel/src/timer.rs` | braucht: KAI-FN-KRN-05 | genutzt von: KAI-FN-KRN-12, KAI-FN-HW-12 | L0 | HPET, TSC, APIC-Timer | ✅ IMPLEMENTED |
| KAI-FN-KRN-12 | **SMP** | Mehrere CPU-Kerne nutzen | globus-os<br>`-` | braucht: KAI-FN-KRN-11 | L0 | APIC, AP-Trampolin, Per-CPU-State | ❌ KEIN BELEG |
| KAI-FN-KRN-13 | **Fehlerbehandlung** | Exceptions und Faults kontrolliert behandeln | globus-os<br>`modules/atc-shivacore/kernel/src/fault.rs` | braucht: KAI-FN-KRN-05 | L0 | IDT, Page-Fault-Handler, Panic | ✅ IMPLEMENTED |
| KAI-FN-KRN-14 | **Kernel Logging** | Fehler nachvollziehbar machen | globus-os<br>`modules/atc-shivacore/kernel/src/serial.rs` | braucht: KAI-FN-KRN-01 | genutzt von: KAI-FN-PLT-08 | L0 | Serielle Konsole, Ringpuffer | ✅ IMPLEMENTED |

- **KAI-FN-KRN-07**: Quelltext liegt in `legacy/kernel-src-uncompiled/threads.rs`; nicht im aktiven Build.
- **KAI-FN-KRN-12**: Kein Quelltextbeleg für SMP im geprüften Repository-Stand.

### 4.2 GlobusOS

| ID | Funktion | Warum | Komponente | Verbindungen | Position | Technologien / Schnittstellen | Status |
|---|---|---|---|---|---|---|---|
| KAI-FN-OS-01 | **Hardware-Abstraktion (HAL)** | Einheitlicher Gerätezugriff für Systemdienste | globus-os<br>`system/devices/src/lib.rs` | braucht: KAI-FN-KRN-08 | genutzt von: KAI-FN-OS-02, KAI-FN-OS-15, KAI-FN-OS-17, KAI-FN-GEN-07, KAI-FN-HW-01 | L0 | Trait-basierte Geräteabstraktion | ✅ IMPLEMENTED |
| KAI-FN-OS-02 | **Treibermanagement** | Treiber registrieren, binden, Lebenszyklus verwalten | globus-os<br>`system/devices/src/driver_lifecycle.rs` | braucht: KAI-FN-OS-01 | genutzt von: KAI-FN-OS-04, KAI-FN-OS-08 | L0 | Driver-Framework, Registry | ✅ IMPLEMENTED |
| KAI-FN-OS-03 | **Prozessdienste** | Anwendungen über Systemdienste verwalten | globus-os<br>`system/process/src/scheduler.rs` | braucht: KAI-FN-KRN-06 | genutzt von: KAI-FN-AI-15 | L0 | Kernel-Scheduler-API | ✅ IMPLEMENTED |
| KAI-FN-OS-04 | **Dateisystem (VFS)** | Daten persistent speichern, Pfade und Inodes | globus-os<br>`system/vfs/src/lib.rs` | braucht: KAI-FN-OS-02 | genutzt von: KAI-FN-OS-05, KAI-FN-OS-13, KAI-FN-OS-19, KAI-FN-CHN-13, KAI-FN-PLT-05, KAI-FN-OS-21, KAI-FN-OS-24 | L1 | VFS, Journal, GPT, Extents | ✅ IMPLEMENTED |
| KAI-FN-OS-05 | **Benutzerverwaltung** | Benutzerkonten und Kontolebenszyklus | globus-os<br>`system/identity/src/account_registry.rs` | braucht: KAI-FN-OS-04 | genutzt von: KAI-FN-OS-06, KAI-FN-OS-23 | X | Account-Registry, Persistenz | ✅ IMPLEMENTED |
| KAI-FN-OS-06 | **Anmeldung (Login)** | Sicherer Systemzugang mit Sperr- und Logout-Pfad | globus-os<br>`system/identity/src/service.rs` | braucht: KAI-FN-OS-05 | genutzt von: KAI-FN-OS-20 | X | Login-Service, Lockout, Session | ✅ IMPLEMENTED |
| KAI-FN-OS-07 | **Rechteverwaltung** | Benutzer und Prozesse begrenzen | globus-os<br>`system/security/src/capability_registry.rs` | braucht: KAI-FN-KRN-10 | X | Capability-Registry, Policy | ✅ IMPLEMENTED |
| KAI-FN-OS-08 | **Netzwerkstack (Sockets)** | Kommunikation über Socket-API | globus-os<br>`system/net/src/socket.rs` | braucht: KAI-FN-OS-02 | genutzt von: KAI-FN-OS-09 | L0 | Socket-API, Adressen | ✅ IMPLEMENTED |
| KAI-FN-OS-09 | **TCP/IP-Stack** | Transport und Vermittlung für Blockchain und Dienste | globus-os<br>`modules/atc-shivacore/service_space/src/tcpip.rs` | braucht: KAI-FN-OS-08 | genutzt von: KAI-FN-OS-10, KAI-FN-CHN-02, KAI-FN-GEN-12 | L0 | IPv4/IPv6, TCP, UDP | ✅ IMPLEMENTED |
| KAI-FN-OS-10 | **DNS-Auflösung** | Namensauflösung für Dienste und Peers | globus-os<br>`system/net/src/address.rs` | braucht: KAI-FN-OS-09 | L0 | Resolver | ✅ IMPLEMENTED |
| KAI-FN-OS-11 | **IPC-Dienste** | Systemdienste verbinden | globus-os<br>`system/ipc/src/channel.rs` | braucht: KAI-FN-KRN-09 | genutzt von: KAI-FN-OS-12 | L0 | Channel, Identity-Login-Nachricht | ✅ IMPLEMENTED |
| KAI-FN-OS-12 | **Service Manager / Init** | Systemdienste in definierter Reihenfolge starten | globus-os<br>`system/services/src/lib.rs` | braucht: KAI-FN-OS-11 | genutzt von: KAI-FN-OS-16, KAI-FN-OS-18, KAI-FN-CHN-01 | L0 | ServiceSpec, Boot-Order | ✅ IMPLEMENTED |
| KAI-FN-OS-13 | **Paketverwaltung** | Software und Abhängigkeiten installieren | globus-os<br>`system/package/src/dependency.rs` | braucht: KAI-FN-OS-04 | genutzt von: KAI-FN-OS-14, KAI-FN-LANG-10 | L0 | Manifest, Abhängigkeitsauflösung | ✅ IMPLEMENTED |
| KAI-FN-OS-14 | **Update-System** | Signierte Updates mit Rollback | globus-os<br>`system/update/src/boot_state.rs` | braucht: KAI-FN-OS-13 | L0 | A/B-Boot-State, Health-Check, Transition | ✅ IMPLEMENTED |
| KAI-FN-OS-15 | **GUI / Display** | Grafische Bedienung, Fenster, Compositing | globus-os<br>`system/graphics/src/compositor.rs` | braucht: KAI-FN-OS-01 | genutzt von: KAI-FN-GEN-06, KAI-FN-GEN-13 | L7 | Framebuffer, Compositor, Window-Manager | ✅ IMPLEMENTED |
| KAI-FN-OS-16 | **Shell** | Systemsteuerung über Kommandozeile | globus-os<br>`modules/atc-globus-shell/src/shell.rs` | braucht: KAI-FN-OS-12 | L7 | Shell-Runtime, Pipes, History | ✅ IMPLEMENTED |
| KAI-FN-OS-17 | **Energieverwaltung** | Stromverbrauch und Schlafzustände steuern | globus-os<br>`modules/atc-shivacore/legacy/kernel-src-uncompiled/power.rs` | braucht: KAI-FN-OS-01 | L0 | ACPI | ⚠️ NICHT IM BUILD |
| KAI-FN-OS-18 | **Systemmonitoring** | Ressourcen und Fehler überwachen | globus-os<br>`system/diagnostics/src/lib.rs` | braucht: KAI-FN-OS-12 | genutzt von: KAI-FN-HW-13 | X | Diagnostics, Error-Reporting | ✅ IMPLEMENTED |
| KAI-FN-OS-19 | **Wiederherstellung (Recovery)** | Fehlerhafte Starts reparieren | globus-os<br>`system/vfs/src/recovery.rs` | braucht: KAI-FN-OS-04 | L1 | Journal-Replay, Recovery-Pfad | ✅ IMPLEMENTED |
| KAI-FN-OS-20 | **Desktop / Login-Greeter (Ring 3)** | Anmeldung und Desktop als Userspace-Programm | globus-os<br>`modules/atc-shivacore/greeter/src/main.rs` | braucht: KAI-FN-OS-06 | L7 | Ring-3-Binary, Console, Login-Service | ✅ IMPLEMENTED |
| KAI-FN-OS-21 | **ATCFS-Treiber (Userspace)** | Das proprietäre Dateisystem ATCFS aus dem Userspace bedienen | globus-os<br>`modules/atc-globus-fs/src/atcfs_driver.atc` | braucht: KAI-FN-OS-04 | L1 | ATCLang, ATCFS-Format | ⚠️ STUB |
| KAI-FN-OS-22 | **Keystore / Schlüsselverwaltung** | Schlüssel erzeugen, schützen und zum Signieren bereitstellen, ohne sie herauszugeben | globus-os<br>`system/identity/src/keystore.rs` | braucht: KAI-FN-PLT-02 | X | KeyId, ProtectedKey, SignRequest | ✅ IMPLEMENTED |
| KAI-FN-OS-23 | **Identity-Transaktionsjournal** | Identitätsänderungen crash-sicher und nachvollziehbar machen | globus-os<br>`system/identity/src/transaction_journal.rs` | braucht: KAI-FN-OS-05 | L1 | TransactionState, JournalRecord, JournalBackend | 🔲 ABSTRAKTION |
| KAI-FN-OS-24 | **VFS-Journal (Crash-Konsistenz)** | Dateisystemoperationen nach Absturz konsistent wiederherstellen | globus-os<br>`system/vfs/src/journal.rs` | braucht: KAI-FN-OS-04 | L1 | JournalOp, JournalRecord, Checksumme | ⚠️ SPLIT / OFFEN |

- **KAI-FN-OS-17**: Quelltext liegt in `legacy/kernel-src-uncompiled/power.rs`; nicht im aktiven Build. Der Symbolfund ist kein Implementierungsnachweis.
- **KAI-FN-OS-21**: ATCLang-Datei ist ein Stub; `mount`, `read` und `write` enthalten TODOs und Default-Rückgaben. Modulstatus: GEPLANT, Parse 0 %, Tests 0.

### 4.3 A-TownChain

| ID | Funktion | Warum | Komponente | Verbindungen | Position | Technologien / Schnittstellen | Status |
|---|---|---|---|---|---|---|---|
| KAI-FN-CHN-01 | **Node Runtime** | Blockchain-Prozess betreiben | a-townchain<br>`components/node/src/lib.rs` | braucht: KAI-FN-OS-12 | genutzt von: KAI-FN-CHN-15 | L2 | Rust, Tokio, RPC, Storage | ✅ IMPLEMENTED |
| KAI-FN-CHN-02 | **Peer-to-Peer-Netzwerk** | Nodes verbinden | a-townchain<br>`components/node/src/peers.rs` | braucht: KAI-FN-OS-09 | genutzt von: KAI-FN-CHN-03 | L2 | TCP/IP, Handshake, PeerId | ✅ IMPLEMENTED |
| KAI-FN-CHN-03 | **Peer Discovery** | Andere Nodes finden | a-townchain<br>`components/node/src/discovery.rs` | braucht: KAI-FN-CHN-02 | L2 | Bootstrap-Seeds, Discovery-Protokoll | ✅ IMPLEMENTED |
| KAI-FN-CHN-04 | **Transaktionsverarbeitung** | Transaktionen prüfen und annehmen | a-townchain<br>`components/node/src/import.rs` | braucht: KAI-FN-CHN-06 | genutzt von: KAI-FN-CHN-05 | L2 | Signatur, Nonce, Admission | ✅ IMPLEMENTED |
| KAI-FN-CHN-05 | **Mempool** | Unbestätigte Transaktionen verwalten | a-townchain<br>`components/node/src/mempool.rs` | braucht: KAI-FN-CHN-04 | genutzt von: KAI-FN-CHN-07 | L2 | Priorisierung, Limits | ✅ IMPLEMENTED |
| KAI-FN-CHN-06 | **Signaturprüfung** | Absender authentifizieren | a-townchain<br>`components/wallet/src/keys.rs` | braucht: KAI-FN-PLT-02 | genutzt von: KAI-FN-CHN-04, KAI-FN-CHN-16 | L2 | secp256k1/ed25519 (Standardbindung offen) | ⚠️ OFFEN |
| KAI-FN-CHN-07 | **Konsens** | Blockgültigkeit und Kettenwahl bestimmen | a-townchain<br>`components/node/src/consensus.rs` | braucht: KAI-FN-CHN-05 | genutzt von: KAI-FN-CHN-08, KAI-FN-CHN-09, KAI-FN-CHN-14 | L2 | PoH/PoW/PoS-Hybrid, LMD-GHOST | ✅ IMPLEMENTED |
| KAI-FN-CHN-08 | **Validator Registry** | Validatoren und Set-Änderungen verwalten | a-townchain<br>`components/node/src/validator.rs` | braucht: KAI-FN-CHN-07 | genutzt von: KAI-FN-CHN-17 | L2 | Registry, Stake-Bindung | ✅ IMPLEMENTED |
| KAI-FN-CHN-09 | **Blockproduktion** | Blöcke erzeugen und siegeln | a-townchain<br>`components/system/src/seal.rs` | braucht: KAI-FN-CHN-07 | genutzt von: KAI-FN-CHN-10 | L2 | Seal, Block-Payload | ✅ IMPLEMENTED |
| KAI-FN-CHN-10 | **Blockverifikation** | Blöcke prüfen | a-townchain<br>`components/node/src/chain.rs` | braucht: KAI-FN-CHN-09 | genutzt von: KAI-FN-CHN-11, KAI-FN-CHN-19 | L2 | Header, State-Root, Signaturen | ✅ IMPLEMENTED |
| KAI-FN-CHN-11 | **State Transition** | Blockchain-Zustand verändern | a-townchain<br>`components/system/src/state.rs` | braucht: KAI-FN-CHN-10 | genutzt von: KAI-FN-CHN-12, KAI-FN-VM-06 | L1 | State-DB, deterministische Ausführung | ✅ IMPLEMENTED |
| KAI-FN-CHN-12 | **State Root** | Zustandsintegrität absichern | a-townchain<br>`components/system/src/block_payload.rs` | braucht: KAI-FN-CHN-11 | L1 | Merkle-Root, deterministische Serialisierung | ✅ IMPLEMENTED |
| KAI-FN-CHN-13 | **Ledger / Persistenz** | Historie dauerhaft speichern | a-townchain<br>`components/storage/src/store.rs` | braucht: KAI-FN-OS-04 | L1 | Persistenter Store, CAS, Chunking | ✅ IMPLEMENTED |
| KAI-FN-CHN-14 | **Finalität** | Endgültigkeit nachweisen | a-townchain<br>`components/node/src/consensus.rs` | braucht: KAI-FN-CHN-07 | L2 | Quorum, Finality-Regel | ✅ IMPLEMENTED |
| KAI-FN-CHN-15 | **RPC** | Anwendungen und SDK anbinden | a-townchain<br>`components/node/src/rpc.rs` | braucht: KAI-FN-CHN-01 | genutzt von: KAI-FN-PLT-13 | L2 | JSON-RPC | ✅ IMPLEMENTED |
| KAI-FN-CHN-16 | **Wallet** | Transaktionen signieren und Kontostände führen | a-townchain<br>`components/wallet/src/tx.rs` | braucht: KAI-FN-CHN-06 | L2 | Schlüssel, Tx-Bau, Balance | ✅ IMPLEMENTED |
| KAI-FN-CHN-17 | **Staking** | ATC zur Konsenssicherung einsetzen | a-townchain<br>`-` | braucht: KAI-FN-CHN-08 | genutzt von: KAI-FN-CHN-18 | L2 | Stake-Registry | ❌ KEIN BELEG |
| KAI-FN-CHN-18 | **Rewards** | Belohnungen berechnen und verteilen | a-townchain<br>`components/mining/src/reward.rs` | braucht: KAI-FN-CHN-17 | L2 | Reward-Ledger | ✅ IMPLEMENTED |
| KAI-FN-CHN-19 | **Synchronisation** | Nodes auf denselben Zustand bringen | a-townchain<br>`components/node/src/bootstrap.rs` | braucht: KAI-FN-CHN-10 | L2 | Batch-Import, Snapshots | ✅ IMPLEMENTED |

- **KAI-FN-CHN-06** (S): i

### 4.4 ATC-VM

| ID | Funktion | Warum | Komponente | Verbindungen | Position | Technologien / Schnittstellen | Status |
|---|---|---|---|---|---|---|---|
| KAI-FN-VM-01 | **Bytecode Decoder** | Bytecode interpretieren | atc-vm<br>`src/vm.rs` | braucht: KAI-FN-LANG-08 | genutzt von: KAI-FN-VM-02 | L3 | ATCB-Bytecode | ✅ IMPLEMENTED |
| KAI-FN-VM-02 | **Instruction Engine** | Befehle ausführen | atc-vm<br>`src/vm.rs` | braucht: KAI-FN-VM-01 | genutzt von: KAI-FN-VM-03, KAI-FN-VM-04, KAI-FN-VM-05, KAI-FN-VM-07, KAI-FN-VM-08, KAI-FN-LANG-12 | L3 | Interpreter, deterministisch | ✅ IMPLEMENTED |
| KAI-FN-VM-03 | **Stack Management** | Operanden verwalten | atc-vm<br>`src/vm.rs` | braucht: KAI-FN-VM-02 | L3 | Stack, Fehlercodes | ✅ IMPLEMENTED |
| KAI-FN-VM-04 | **Memory / Slots** | Laufzeitspeicher und persistente Slots | atc-vm<br>`src/vm.rs` | braucht: KAI-FN-VM-02 | genutzt von: KAI-FN-VM-09 | L3 | Slots, Caller-Kontext | ✅ IMPLEMENTED (teilweise) |
| KAI-FN-VM-05 | **Gas Metering** | Rechenaufwand begrenzen | atc-vm<br>`src/vm.rs` | braucht: KAI-FN-VM-02 | genutzt von: KAI-FN-VM-10 | L3 | Gas-Tabelle | ✅ IMPLEMENTED |
| KAI-FN-VM-06 | **Storage Interface** | Vertragsdaten lesen und schreiben | atc-vm<br>`src/vm.rs` | braucht: KAI-FN-CHN-11 | genutzt von: KAI-FN-VM-11 | L3 | Host-Storage | ✅ IMPLEMENTED |
| KAI-FN-VM-07 | **Deterministic Execution** | Gleiche Ergebnisse auf allen Nodes | atc-vm<br>`tests/exec_chain_e2e.rs` | braucht: KAI-FN-VM-02 | L3 | E2E-Fixtures, Exec-Receipt | ✅ IMPLEMENTED |
| KAI-FN-VM-08 | **Error Handling** | Fehler kontrolliert behandeln, fail-closed | atc-vm<br>`src/vm.rs` | braucht: KAI-FN-VM-02 | L3 | VmError, BadSlot, BadTarget | ✅ IMPLEMENTED |
| KAI-FN-VM-09 | **Host Functions** | Kontrollierter Zugriff auf Host-Kontext | atc-vm<br>`src/context.rs` | braucht: KAI-FN-VM-04 | L3 | Caller-Identität | ✅ IMPLEMENTED |
| KAI-FN-VM-10 | **Resource Limits** | Ressourcenmissbrauch verhindern | atc-vm<br>`src/vm.rs` | braucht: KAI-FN-VM-05 | L3 | Gas, Stack-Limit | ✅ IMPLEMENTED |
| KAI-FN-VM-11 | **State Transition** | Vertragszustände verändern | atc-vm<br>`src/vm.rs` | braucht: KAI-FN-VM-06 | L3 | State-Übergang, Receipt | ✅ IMPLEMENTED |

- **KAI-FN-VM-04** (P): e

### 4.5 ATCLang

| ID | Funktion | Warum | Komponente | Verbindungen | Position | Technologien / Schnittstellen | Status |
|---|---|---|---|---|---|---|---|
| KAI-FN-LANG-01 | **Lexer** | Quelltext zerlegen | atclang<br>`crates/atc-core/src/lexer.rs` | braucht: nichts | genutzt von: KAI-FN-LANG-02 | L3 | Token-Strom, f-String-Desugaring | ✅ IMPLEMENTED |
| KAI-FN-LANG-02 | **Parser** | Syntax erkennen | atclang<br>`crates/atc-core/src/parser.rs` | braucht: KAI-FN-LANG-01 | genutzt von: KAI-FN-LANG-03 | L3 | Recursive Descent, AST-Bau | ✅ IMPLEMENTED |
| KAI-FN-LANG-03 | **AST** | Programmstruktur darstellen | atclang<br>`crates/atc-core/src/ast.rs` | braucht: KAI-FN-LANG-02 | genutzt von: KAI-FN-LANG-04 | L3 | Expr/Stmt-Bäume | ✅ IMPLEMENTED |
| KAI-FN-LANG-04 | **Type Checker** | Typfehler verhindern | a-townchain<br>`ai/atclang/crates/atc-core/src/types.rs` | braucht: KAI-FN-LANG-03 | genutzt von: KAI-FN-LANG-05 | L3 | Typinferenz | ⚠️ NUR IN EINER KOPIE |
| KAI-FN-LANG-05 | **Semantic Analyzer** | Programmregeln prüfen | a-townchain<br>`ai/atclang/crates/atc-core/src/semantics.rs` | braucht: KAI-FN-LANG-04 | genutzt von: KAI-FN-LANG-06 | L3 | Namensauflösung, Contract-Regeln | ⚠️ NUR IN EINER KOPIE |
| KAI-FN-LANG-06 | **Intermediate Representation** | Zwischendarstellung für Lowering | atclang<br>`crates/atc-core/src/ir.rs` | braucht: KAI-FN-LANG-05 | genutzt von: KAI-FN-LANG-07, KAI-FN-LANG-08 | L3 | IR | ✅ IMPLEMENTED |
| KAI-FN-LANG-07 | **Optimizer** | Effizienteren Code erzeugen | -<br>`-` | braucht: KAI-FN-LANG-06 | L3 | - | ❌ KEIN BELEG |
| KAI-FN-LANG-08 | **Code Generator (Lowering)** | Bytecode erzeugen | atclang<br>`crates/atc-core/src/lower.rs` | braucht: KAI-FN-LANG-06 | genutzt von: KAI-FN-VM-01, KAI-FN-LANG-09, KAI-FN-LANG-11 | L3 | ATCB-Bytecode | ✅ IMPLEMENTED |
| KAI-FN-LANG-09 | **Standard Library** | Wiederverwendbare Funktionen | atclang<br>`specs/stdlib/STDLIB-CONTRACT.yaml` | braucht: KAI-FN-LANG-08 | genutzt von: KAI-FN-LANG-13 | L3 | Spec + Conformance-Test | ✅ IMPLEMENTED |
| KAI-FN-LANG-10 | **Package Manager** | Module und Abhängigkeiten verwalten | -<br>`-` | braucht: KAI-FN-OS-13 | L3 | - | ❌ KEIN BELEG |
| KAI-FN-LANG-11 | **CLI** | Entwicklerwerkzeuge | atclang<br>`crates/atc-core/src/main.rs` | braucht: KAI-FN-LANG-08 | genutzt von: KAI-FN-GEN-10, KAI-FN-GEN-14 | L3 | CLI-Subcommands | ✅ IMPLEMENTED |
| KAI-FN-LANG-12 | **Debugger** | Programme untersuchen | -<br>`-` | braucht: KAI-FN-VM-02 | L3 | - | ❌ KEIN BELEG |
| KAI-FN-LANG-13 | **Test Framework** | Automatisierte Prüfung von Programmen | atclang<br>`crates/atc-core/tests/stdlib_reference_conformance.rs` | braucht: KAI-FN-LANG-09 | L3 | Cargo-Test, Conformance | ✅ IMPLEMENTED |

- **KAI-FN-LANG-04** (`): t
- **KAI-FN-LANG-05** (`): s

### 4.6 Aurora-AI

| ID | Funktion | Warum | Komponente | Verbindungen | Position | Technologien / Schnittstellen | Status |
|---|---|---|---|---|---|---|---|
| KAI-FN-AI-01 | **Model Loader** | Modelle laden | aurora-ai<br>`modules/atc-aurora-model/src/artifact/read.rs` | braucht: KAI-FN-PLT-05 | genutzt von: KAI-FN-AI-02, KAI-FN-AI-03 | L6 | Signierte Modellpakete, Gewichte | ✅ IMPLEMENTED |
| KAI-FN-AI-02 | **Model Verification** | Modellintegrität prüfen | aurora-ai<br>`modules/atc-aurora-digest/src/lib.rs` | braucht: KAI-FN-AI-01 | genutzt von: KAI-FN-AI-13 | L6 | SHA-256, Digest-Vektoren | ✅ IMPLEMENTED |
| KAI-FN-AI-03 | **Tokenizer** | Texte in Tokens zerlegen | aurora-ai<br>`modules/atc-aurora-tokenizer/src/bpe.rs` | braucht: KAI-FN-AI-01 | L6 | BPE | ✅ IMPLEMENTED |
| KAI-FN-AI-04 | **Inference Engine** | Modellberechnungen ausführen | aurora-ai<br>`modules/atc-aurora-model/src/forward.rs` | braucht: KAI-FN-AI-05 | L6 | Forward-Pass, CPU | ✅ IMPLEMENTED |
| KAI-FN-AI-05 | **Tensor Engine** | Tensoroperationen | aurora-ai<br>`modules/atc-aurora-tensor/src/tensor.rs` | braucht: nichts | genutzt von: KAI-FN-AI-04, KAI-FN-AI-06 | L6 | Autograd, Layers, Loss | ✅ IMPLEMENTED |
| KAI-FN-AI-06 | **Memory Manager** | Speicher für Modelle und Kontext verwalten | aurora-ai<br>`modules/atc-aurora-tensor/src/budget.rs` | braucht: KAI-FN-AI-05 | genutzt von: KAI-FN-AI-07 | L6 | Budget, RAM/VRAM-Grenzen | ✅ IMPLEMENTED |
| KAI-FN-AI-07 | **Context Management** | Gesprächskontext verwalten | aurora-ai<br>`modules/atc-aurora-memory/src/context_window.rs` | braucht: KAI-FN-AI-06 | L6 | Context-Window | ✅ IMPLEMENTED |
| KAI-FN-AI-08 | **Tool Runtime** | Werkzeuge ausführen | -<br>`-` | braucht: KAI-FN-PLT-03 | L6 | - | ❌ KEIN BELEG |
| KAI-FN-AI-09 | **Authorization** | Aktionen absichern | aurora-ai<br>`modules/atc-aurora-core/src/capability_policy.rs` | braucht: KAI-FN-PLT-03 | genutzt von: KAI-FN-AI-12 | L6 | Capability-Policy, Approval | ✅ IMPLEMENTED |
| KAI-FN-AI-10 | **Knowledge System** | Wissen verwalten | aurora-ai<br>`modules/atc-aurora-memory/src/knowledge_base.rs` | braucht: KAI-FN-PLT-05 | genutzt von: KAI-FN-AI-11 | L6 | Knowledge-Base | ✅ IMPLEMENTED |
| KAI-FN-AI-11 | **Retrieval** | Relevante Informationen finden | aurora-ai<br>`modules/atc-aurora-memory/src/vector_store.rs` | braucht: KAI-FN-AI-10 | L6 | Vector-Store, Memory-Index | ✅ IMPLEMENTED |
| KAI-FN-AI-12 | **Agent Runtime** | Aufgaben koordinieren | aurora-ai<br>`modules/atc-aurora-agents/src/agent_pool.rs` | braucht: KAI-FN-AI-09 | genutzt von: KAI-FN-GEN-11 | L6 | Agent-Pool, Agent-Base | ✅ IMPLEMENTED |
| KAI-FN-AI-13 | **Model Registry** | Modellversionen verwalten | aurora-ai<br>`modules/atc-aurora-core/src/model_hub.rs` | braucht: KAI-FN-AI-02 | L6 | ModelHub, LLM-Router | ✅ IMPLEMENTED |
| KAI-FN-AI-15 | **Resource Scheduling** | KI-Ressourcen verteilen | aurora-ai<br>`modules/atc-aurora-core/src/task_scheduler.rs` | braucht: KAI-FN-OS-03 | L6 | Task-Scheduler | ✅ IMPLEMENTED |

### 4.7 Genesis Engine

| ID | Funktion | Warum | Komponente | Verbindungen | Position | Technologien / Schnittstellen | Status |
|---|---|---|---|---|---|---|---|
| KAI-FN-GEN-01 | **Rendering Engine** | Grafische Darstellung | genesis-engine<br>`modules/atc-genesis-renderer/src/lib.rs` | braucht: KAI-FN-HW-04 | genutzt von: KAI-FN-GEN-02 | L7 | Render-Items, Batching | ✅ IMPLEMENTED |
| KAI-FN-GEN-02 | **Graphics API (Vulkan)** | Hardwarebeschleunigte Grafik | genesis-engine<br>`modules/atc-genesis-renderer/src/backend.rs` | braucht: KAI-FN-GEN-01 | L7 | Vulkan (nur Enum-Variante) | 🔲 ABSTRAKTION |
| KAI-FN-GEN-03 | **Scene Management** | Szenen und Welt verwalten | genesis-engine<br>`modules/atc-genesis-world/src/lib.rs` | braucht: KAI-FN-GEN-04 | L7 | World, Scene-Graph | ✅ IMPLEMENTED |
| KAI-FN-GEN-04 | **Entity Component System** | Spielobjekte organisieren | genesis-engine<br>`modules/atc-genesis-ecs/src/lib.rs` | braucht: KAI-FN-GEN-05 | genutzt von: KAI-FN-GEN-03, KAI-FN-GEN-05, KAI-FN-GEN-08 | L7 | ECS, Lifecycle | ✅ IMPLEMENTED |
| KAI-FN-GEN-05 | **Physics Engine** | Physik simulieren | genesis-engine<br>`modules/atc-genesis-physics/src/collision.rs` | braucht: KAI-FN-GEN-04 | genutzt von: KAI-FN-GEN-04 | L7 | Kollision, Integration | ✅ IMPLEMENTED |
| KAI-FN-GEN-06 | **Audio Engine** | Sound verarbeiten | genesis-engine<br>`modules/atc-genesis-audio/src/mixer.rs` | braucht: KAI-FN-OS-15 | L7 | Mixer | ✅ IMPLEMENTED |
| KAI-FN-GEN-07 | **Input System** | Tastatur, Maus, Controller | genesis-engine<br>`modules/atc-genesis-input/src/lib.rs` | braucht: KAI-FN-OS-01 | L7 | Input-Queue, Keymap | ✅ IMPLEMENTED |
| KAI-FN-GEN-08 | **Animation System** | Bewegungsabläufe | genesis-engine<br>`modules/atc-genesis-animation/src/lib.rs` | braucht: KAI-FN-GEN-04 | L7 | Animation, Timing | ✅ IMPLEMENTED |
| KAI-FN-GEN-09 | **Asset Manager** | Texturen, Modelle, Sounds laden | genesis-engine<br>`modules/atc-genesis-assets/src/registry.rs` | braucht: KAI-FN-PLT-05 | L7 | Asset-Registry, Import | ✅ IMPLEMENTED |
| KAI-FN-GEN-10 | **Scripting** | Spielverhalten programmieren | -<br>`-` | braucht: KAI-FN-LANG-11 | L7 | - | ❌ KEIN BELEG |
| KAI-FN-GEN-11 | **AI Integration** | KI-Funktionen nutzen | genesis-engine<br>`modules/atc-genesis-ai/src/lib.rs` | braucht: KAI-FN-AI-12 | L6 | Aurora-Anbindung | ✅ IMPLEMENTED |
| KAI-FN-GEN-12 | **Networking (Multiplayer)** | Multiplayer ermöglichen | genesis-engine<br>`modules/atc-genesis-network/src/lib.rs` | braucht: KAI-FN-OS-09 | L7 | Netzwerk-Session, Security | ✅ IMPLEMENTED |
| KAI-FN-GEN-13 | **Editor** | Spiele entwickeln | genesis-engine<br>`modules/atc-genesis-editor/src/lib.rs` | braucht: KAI-FN-OS-15 | L7 | Editor-Shell | ✅ IMPLEMENTED |
| KAI-FN-GEN-14 | **Build System** | Spiele erstellen | genesis-engine<br>`modules/atc-genesis-build/src/lib.rs` | braucht: KAI-FN-LANG-11 | genutzt von: KAI-FN-GEN-15 | L7 | Build-Pipeline, CLI | ✅ IMPLEMENTED |
| KAI-FN-GEN-15 | **Debugging** | Fehler analysieren | genesis-engine<br>`modules/atc-genesis-tools/src/lib.rs` | braucht: KAI-FN-GEN-14 | L7 | Developer-Tools | ✅ IMPLEMENTED |

- **KAI-FN-GEN-02** (`): G

### 4.8 KAI Services

| ID | Funktion | Warum | Komponente | Verbindungen | Position | Technologien / Schnittstellen | Status |
|---|---|---|---|---|---|---|---|
| KAI-FN-PLT-01 | **KAI Identity** | Identitäten und Schlüsselzuordnungen | globus-os<br>`system/identity-core/src/lib.rs` | braucht: KAI-FN-PLT-02 | X | Identity-Core, Issuance | ✅ IMPLEMENTED |
| KAI-FN-PLT-02 | **KAI Cryptography** | Hashing, Signaturen, Schlüssel | a-townchain<br>`components/algorithm/src/hash.rs` | braucht: nichts | genutzt von: KAI-FN-CHN-06, KAI-FN-PLT-01, KAI-FN-OS-22 | L2 | SHA-256, Keccak, Ed25519/Secp256k1 | ⚠️ SPLIT |
| KAI-FN-PLT-05 | **KAI Storage** | Einheitliche Speicherzugriffe | a-townchain<br>`components/storage/src/lib.rs` | braucht: KAI-FN-OS-04 | genutzt von: KAI-FN-AI-01, KAI-FN-AI-10, KAI-FN-GEN-09, KAI-FN-PLT-07 | L1 | Store, CAS, Chunking | ✅ IMPLEMENTED |
| KAI-FN-PLT-07 | **KAI Configuration** | Zentrale Systemkonfiguration | globus-os<br>`system/settings/src/lib.rs` | braucht: KAI-FN-PLT-05 | L0 | Settings-Store | ✅ IMPLEMENTED |
| KAI-FN-PLT-08 | **KAI Logging** | Einheitliche Protokollierung | globus-os<br>`system/runtime/src/error_reporting.rs` | braucht: KAI-FN-KRN-14 | X | Error-Reporting, Runtime-API | ⚠️ KEIN DIENST |
| KAI-FN-PLT-09 | **KAI Audit** | Nachvollziehbare Sicherheitsereignisse | aurora-ai<br>`modules/atc-aurora-core/src/audit.rs` | braucht: KAI-FN-PLT-03 | X | Audit-Records | ✅ IMPLEMENTED |
| KAI-FN-PLT-10 | **KAI Update** | Signierte System- und Softwareupdates | globus-os<br>`system/update/src/lib.rs` | braucht: KAI-FN-PLT-11 | L0 | A/B-Boot-State, Health, Transition | ✅ IMPLEMENTED |
| KAI-FN-PLT-13 | **KAI Developer SDK** | Einheitliche Entwickler-APIs | atc-sdk<br>`modules/atc-sdk/rust/src/lib.rs` | braucht: KAI-FN-CHN-15 | L7 | SDK-Crates, RPC-Client | ✅ IMPLEMENTED |

- **KAI-FN-PLT-02** (K): e
- **KAI-FN-PLT-08** (`): e

### 4.9 Hardware

| ID | Funktion | Warum | Komponente | Verbindungen | Position | Technologien / Schnittstellen | Status |
|---|---|---|---|---|---|---|---|
| KAI-FN-HW-01 | **PCIe-Enumeration** | Geräte erkennen und adressieren | globus-os<br>`system/devices/src/pci.rs` | braucht: KAI-FN-OS-01 | genutzt von: KAI-FN-HW-03, KAI-FN-HW-05, KAI-FN-HW-06, KAI-FN-HW-08, KAI-FN-HW-09, KAI-FN-HW-10, KAI-FN-HW-14 | L0 | ECAM, Config-Space | ✅ IMPLEMENTED |
| KAI-FN-HW-02 | **ACPI** | Hardware- und Energiebeschreibung | globus-os<br>`system/devices/src/acpi.rs` | braucht: KAI-FN-KRN-01 | genutzt von: KAI-FN-HW-16 | L0 | RSDT/XSDT, MADT | ✅ IMPLEMENTED |
| KAI-FN-HW-03 | **USB** | Eingabegeräte und externe Geräte | globus-os<br>`-` | braucht: KAI-FN-HW-01 | L0 | xHCI/HID | ❌ KEIN BELEG |
| KAI-FN-HW-04 | **Framebuffer** | Frühe grafische Ausgabe | globus-os<br>`modules/atc-shivacore/kernel/src/framebuffer.rs` | braucht: KAI-FN-KRN-01 | genutzt von: KAI-FN-GEN-01 | L0 | Linear-Framebuffer | ✅ IMPLEMENTED |
| KAI-FN-HW-05 | **NVMe** | Datenträger anbinden | globus-os<br>`system/devices/src/nvme.rs` | braucht: KAI-FN-HW-01 | genutzt von: KAI-FN-HW-07 | L0 | NVMe-Queue-Paare, MMIO, DMA | ✅ IMPLEMENTED |
| KAI-FN-HW-06 | **SATA/AHCI** | Alternativer Datenträgerpfad | -<br>`-` | braucht: KAI-FN-HW-01 | L0 | - | ❌ KEIN BELEG |
| KAI-FN-HW-07 | **Block Device Interface** | Einheitlicher Blockzugriff | globus-os<br>`system/devices/src/block.rs` | braucht: KAI-FN-HW-05 | L0 | Block-Trait, Cache, Manager | ✅ IMPLEMENTED |
| KAI-FN-HW-08 | **Ethernet-Treiber** | Netzwerkhardware anbinden | globus-os<br>`system/devices/src/ethernet.rs` | braucht: KAI-FN-HW-01 | L0 | PCIe-NIC, DMA-Ringe | ✅ IMPLEMENTED |
| KAI-FN-HW-09 | **TPM 2.0** | Hardwaregestützte Schlüssel und Vertrauen | -<br>`-` | braucht: KAI-FN-HW-01 | L0 | - | ❌ KEIN BELEG |
| KAI-FN-HW-10 | **IOMMU** | DMA-Isolation | globus-os<br>`system/devices/src/iommu.rs` | braucht: KAI-FN-HW-01 | genutzt von: KAI-FN-HW-18 | L0 | VT-d/AMD-Vi, DMAR | ✅ IMPLEMENTED |
| KAI-FN-HW-11 | **Secure Boot** | Vertrauenswürdige Bootkette | -<br>`-` | braucht: KAI-FN-KRN-01 | L0 | - | ❌ KEIN BELEG |
| KAI-FN-HW-12 | **RTC** | Echtzeituhr als Zeitquelle | -<br>`-` | braucht: KAI-FN-KRN-11 | L0 | - | ❌ KEIN BELEG |
| KAI-FN-HW-13 | **Watchdog** | Hängende Systeme erkennen | -<br>`-` | braucht: KAI-FN-OS-18 | L0 | - | ❌ KEIN BELEG |
| KAI-FN-HW-14 | **GPU** | Grafikbeschleunigung | globus-os<br>`system/graphics/src/gpu.rs` | braucht: KAI-FN-HW-01 | L0 | GPU-Abstraktion (kein Treiber) | ✅ IMPLEMENTED |
| KAI-FN-HW-15 | **AES-NI** | Kryptografische Beschleunigung | -<br>`-` | braucht: KAI-FN-KRN-02 | L0 | - | ❌ KEIN BELEG |
| KAI-FN-HW-16 | **SMBIOS** | Hardwareinformationen | -<br>`-` | braucht: KAI-FN-HW-02 | L0 | - | ❌ KEIN BELEG |
| KAI-FN-HW-17 | **APIC / IOAPIC** | Interruptverteilung | globus-os<br>`system/devices/src/apic.rs` | braucht: KAI-FN-KRN-05 | L0 | Local APIC, IOAPIC | ✅ IMPLEMENTED |
| KAI-FN-HW-18 | **DMA / MSI** | Direkter Speicherzugriff und Interrupts | globus-os<br>`system/devices/src/dma_alloc.rs` | braucht: KAI-FN-HW-10 | L0 | DMA-Allocator, MSI | ✅ IMPLEMENTED |

- **KAI-FN-HW-03** (I): m

## 5. Testevidenz (ausgeführt, nicht behauptet)

| Repository | HEAD | Suiten | Tests | rot | Aufruf |
|---|---|---|---|---|---|
| globus-os | `b4d506cbff0c0d370fe0ef5507114b66159f175f` | 34 | 1892 | 0 | `cargo test --workspace --all-targets`, rustc 1.100.0 |
| atc-vm | `21132a4` | 3 | 52 | 0 | `cargo test --workspace` |
| atclang | `516482a` | 5 | 34 | 0 | `cargo test` in `crates/atc-core` |
| a-townchain (`atc-node`) | `bd79758a6` | 5 | 31 | 0 | `cargo test -p atc-node` |
| aurora-ai (`atc-aurora-tensor`) | `e05b172` | 1 | 61 | 0 | `cargo test` im Modul |
| aurora-ai (`atc-aurora-core`) | `e05b172` | 1 | 47 | 0 | `cargo test` im Modul |
| genesis-engine | `3c2be8c` | 22 | **0** | 0 | `cargo test --workspace` |

**Genesis Engine hat null Tests** (22 Suiten, alle `0 passed`). Nicht ausgeführt: `aurora-ai` als Ganzes, `a-townchain` als Ganzes, 26 weitere Repositories.

## 6. Divergenzen, die Entscheidungen brauchen

### 6.1 Zwei ATC-VM-Implementierungen

| Datei | `atc-vm/src` | `a-townchain/components/vm/src` |
|---|---|---|
| `vm.rs` | 410 Zeilen | 642 Zeilen |
| `context.rs` | 82 Zeilen | 80 Zeilen |
| gemeinsame Dateinamen | 6 | 6 |
| **byteidentisch** | **0** | **0** |

Der Katalog erklärt `components/vm` zur kanonischen Implementierung und `atc-vm` zu *Specification Support*. `atc-vm` enthält aber eine vollständige, divergierte VM mit 52 grünen Tests. Das ist die zweite VM, die der Auftrag ausschließt.

### 6.2 ATCLang in drei Kopien, zwei Varianten

| Ort | Dateien in `crates/atc-core/src` | Besonderheit |
|---|---|---|
| `atclang` (kanonisch) | 12 | ohne `types.rs`, `semantics.rs`, `project.rs`, `storage.rs`, `abi.rs` |
| `a-townchain/ai/atclang` | 17 | mit diesen fünf |
| `a-townchain-ecosystem/components/atclang` | 12 | Kopie der kanonischen Variante |

Type Checker und Semantic Analyzer sind nur **außerhalb** des kanonischen Repos belegt. Die kanonische Quelle ist unvollständiger als eine Kopie.

### 6.3 Genesis Engine: Katalogrolle gegen Repo-Realität

`COMP-GENESIS` führt zwei Verträge (Konfigurationsprüfung, Bootstrap). Das Repo enthält 22 Module einer Spiele- und Softwareplattform und null Tests. Entweder beschreibt der Katalog die falsche Komponente, oder das Repo heißt falsch.

### 6.4 Kein gemeinsamer Krypto-SSOT

Hashing in `components/algorithm`, Keccak im Kernel, SHA-256 in `atc-aurora-digest` (dort korrekt als einzige Autorität, `atc-aurora-model` nur als Re-Export-Fassade nach `AD-FT1`), Signaturen in `components/wallet`. Das Re-Export-Muster fehlt für die übrigen Algorithmen.

### 6.5 Kopienmessung

| Vergleich | identische `.rs`-Blobs | Aussage |
|---|---|---|
| `a-townchain` gegen `a-townchain-ecosystem` | **412 von 483** | Ecosystem führt eine nahezu vollständige Kopie |
| `genesis-engine` gegen beide Monorepos | **34 von 34** | dreifach identisch |
| `aurora-ai` gegen `a-townchain-ecosystem` | **73 von 75** | zweifach |
| `atclang` gegen `a-townchain-ecosystem` | 14 von 17 | zweifach |
| `globus-os` gegen `a-townchain-ecosystem` | **0 von 261** | Kernel hat genau eine Heimat |

## 7. Die 15 Lücken, jetzt spezifiziert

Ergänzt wurde nicht die Implementierung, sondern die Spezifikation: Eingaben, Ausgaben, Akzeptanzkriterium, Schnittstelle. Damit ist jede Lücke ein umsetzbarer Auftrag statt eines Vermerks.

| ID | Funktion | Eingaben | Ausgaben | Akzeptanzkriterium | Schnittstelle |
|---|---|---|---|---|---|
| KAI-FN-KRN-12 | **SMP** | ACPI-MADT, Local-APIC-IDs, Trampoline-Code | gestartete APs, Per-CPU-Zustand, Scheduler-Anbindung | Zwei oder mehr Kerne führen Tasks aus; Parallelitätstest ohne Race; kein Task läuft doppelt | ACPI/MADT, Local APIC, IPI |
| KAI-FN-CHN-17 | **Staking** | Stake-Transaktion, Validator-ID, Epoche | Stake-Registry, Reward- und Slashing-Ergebnis | Stake bindet nachweislich an das ValidatorSet; Slashing ist deterministisch und über State-Root prüfbar | Transaktionstyp, State-Transition, ValidatorSet |
| KAI-FN-LANG-07 | **Optimizer** | IR aus dem Lowering | optimierte IR | Semantik unverändert (Property-Tests gegen unoptimierte Ausführung); Bytecode nicht größer | IR-Pass zwischen `ir.rs` und `lower.rs` |
| KAI-FN-LANG-10 | **Package Manager** | Manifest, Registry-Endpunkt | aufgelöster Abhängigkeitsgraph, Lockfile | Reproduzierbar: gleicher Lockfile ergibt gleiche Hashes; keine ungeprüfte Fremdquelle | atc-CLI, Registry-RPC, Hash-Prüfung |
| KAI-FN-LANG-12 | **Debugger** | Bytecode, Trace-Hook | Breakpoints, Stack- und Slot-Inspektion | Ausführung bleibt deterministisch; Debuggen verändert das Ergebnis nicht | Trace-Hook der ATC-VM, kein zweiter Interpreter |
| KAI-FN-AI-08 | **Tool Runtime** | Tool-Aufruf, Capability, Kontext | Ergebnis oder begründete Ablehnung | Jeder Aufruf läuft durch die Policy und erzeugt einen Audit-Eintrag; ohne Capability keine Ausführung | `capability_policy`, `audit`, Werkzeug-Registry |
| KAI-FN-GEN-10 | **Scripting** | ATCLang-Quelltext | Ausführung auf der ATC-VM | Keine eigene VM in der Engine; Ausführung ausschließlich über `components/vm` | ATCLang-Compiler, ATC-VM-API |
| KAI-FN-HW-03 | **USB** | PCIe-xHCI, MMIO-Ringe, HID-Deskriptoren | HID-Ereignisse in der Input-Queue | Tastatureingabe erreicht den Greeter auf physischer Hardware; kein Polling-Notbehelf | xHCI, HID, `input_queue.rs` |
| KAI-FN-HW-06 | **SATA/AHCI** | PCIe-AHCI, MMIO | Block-Device über das bestehende Block-Trait | Daten lesbar und schreibbar; Gerät erscheint im Block-Manager | `block.rs`, `block_manager.rs` |
| KAI-FN-HW-09 | **TPM 2.0** | TIS- oder CRB-Schnittstelle, PCR-Bank | versiegelte Schlüssel, Messwerte, Quote | Seal und Unseal funktionieren; Quote gegen PCR prüfbar | Keystore, Secure Boot, Attestierung |
| KAI-FN-HW-11 | **Secure Boot** | UEFI-Signaturdatenbank, Bootloader-Image | nur signierte Bootkette wird geladen | Unsigned Loader wird abgelehnt; Messwerte gehen an das TPM | UEFI, TPM 2.0, Bootloader |
| KAI-FN-HW-12 | **RTC** | CMOS oder HPET | Wanduhrzeit beim Boot und monotoner Fortschritt | Zeit stimmt nach Boot; keine Rücksprünge; Grundlage für Zertifikatsprüfung und Log-Korrelation | `timer.rs`, Zeitquelle für alle Dienste |
| KAI-FN-HW-13 | **Watchdog** | Watchdog-Register, Fütterintervall | Reset bei ausbleibendem Lebenszeichen | Watchdog wird planmäßig gefüttert; absichtlicher Hänger löst Reset aus | `timer.rs`, `services.rs` |
| KAI-FN-HW-15 | **AES-NI** | CPUID-Bit, AES-Schlüsselplan | beschleunigter AES-Pfad mit Fallback | Beschleunigung messbar; Fallback liefert identische Ergebnisse | `hal/cpu.rs`, Kryptomodul |
| KAI-FN-HW-16 | **SMBIOS** | SMBIOS-Tabellen über ACPI oder Speicherscan | Hardware-Inventar (Hersteller, Modell, Seriennummer) | Referenzhardware ist eindeutig identifizierbar; Grundlage für HBM-001-Kompatibilitätsaussagen | `acpi.rs`, Hardware-Baseline |

### Die drei Blocker für den ersten echten Login

1. **USB (`KAI-FN-HW-03`).** Ohne xHCI und HID gibt es keine Tastatur. Der Greeter existiert, die Eingabe fehlt.
2. **SMP (`KAI-FN-KRN-12`).** Ein Kern trägt Bring-up, nicht den Betrieb einer Node.
3. **RTC (`KAI-FN-HW-12`).** Ohne Wanduhrzeit sind Zertifikatsprüfung, Log-Korrelation und Update-Fenster nicht belastbar.

## 8. Hardware-Baseline

| Anforderung | Beleg |
|---|---|
| x86_64, Long Mode, Paging, NX | `hal/cpu.rs`, `vmm.rs` |
| APIC / IOAPIC | `apic.rs`, `ioapic.rs` |
| ACPI | `system/devices/src/acpi.rs` |
| PCIe-Enumeration | `pci.rs`, `pci_scan.rs` |
| NVMe | `nvme*.rs`, 34. Suite `nvme_dma_path.rs` |
| Framebuffer | `framebuffer.rs`, `screen.rs` |
| Ethernet | `system/devices/src/ethernet.rs` |
| IOMMU | `system/devices/src/iommu.rs` |
| USB, SATA, TPM, Secure Boot, RTC, Watchdog, AES-NI, SMBIOS | **nicht belegt** |

HBM-001 bleibt damit Validierungsbaseline, keine Kompatibilitätszusage.

## 9. Grenzen

- Kein Lauf auf physischer Hardware.
- Kein CI-Lauf je Komponente.
- Symbolnachweis ist Existenznachweis, kein Verhaltensnachweis.
- Testzahlen gelten für die genannten Commits.
- Die Lückenspezifikationen sind Vorschläge nach Architekturregeln, keine freigegebenen Anforderungen; normativ wird das erst über `atc-standards`.

## 10. Nächste Arbeitsaufträge

**P0:** USB-HID (`HW-03`), RTC (`HW-12`), SMP (`KRN-12`).

**P1:** SSOT-Entscheidung ATCLang (6.2), Genesis-Rolle klären (6.3), Genesis-Tests, Scripting über die bestehende VM (`GEN-10`), Tool Runtime (`AI-08`), Krypto-SSOT (6.4).

**P2:** TPM, Secure Boot, IOMMU-Verdrahtung als geschlossene Kette; Staking (`CHN-17`); SATA (`HW-06`).

## 11. Provenienz-Annex

Alle Repositories am 01.12.2026 von `origin` geholt. Aufgeführt sind 32 Repositories ohne das Organisations-Repo `.github` (33 insgesamt).

| Repository | HEAD | Branch | letzter Commit | Dateien |
|---|---|---|---|---|
| `a-townchain` | `bd79758a6045` | main | 2026-11-20 | 11444 |
| `a-townchain-ecosystem` | `d691e51d78fc` | feat/blocker-register-2026-11-16 | 2026-11-17 | 13736 |
| `a-townchain-os` | `8dbbb5ddfad1` | main | 2026-11-14 | 133 |
| `a-townchain-os-docs` | `35aa1492f947` | main | 2026-11-18 | 5246 |
| `atc-algorithm` | `f25b43383433` | main | 2026-10-14 | 56 |
| `atc-compute` | `89d833edf338` | main | 2026-10-12 | 46 |
| `atc-contracts` | `72c4fa27427b` | main | 2026-11-20 | 128 |
| `atc-engineering` | `0f94b4f7cc7f` | main | 2026-11-02 | 153 |
| `atc-explorer` | `c4da05304f21` | main | 2026-10-07 | 70 |
| `atc-ide` | `84a233b4fbe5` | main | 2026-11-05 | 86 |
| `atc-indexer` | `7f3da49f3046` | main | 2026-10-07 | 59 |
| `atc-interop` | `5905fca02274` | main | 2026-09-16 | 69 |
| `atc-launchpad` | `83067c0bd13e` | main | 2026-11-17 | 46 |
| `atc-marketplace` | `2e2bc090c982` | main | 2026-11-16 | 94 |
| `atc-mining` | `227f2d700307` | main | 2026-10-03 | 48 |
| `atc-node` | `821d049efc5b` | main | 2026-11-02 | 45 |
| `atc-oracle` | `8087d34ddb8c` | main | 2026-10-07 | 44 |
| `atc-sdk` | `11e18587a4c2` | main | 2026-10-24 | 111 |
| `atc-shivacore` | `d817de2deccb` | main | 2026-11-08 | 106 |
| `atc-standards` | `5ef28537b8d0` | main | 2026-11-17 | 2170 |
| `atc-storage` | `230746c1dc5e` | main | 2026-10-07 | 49 |
| `atc-toolchain` | `e42aed3ece0e` | main | 2026-11-17 | 11 |
| `atc-vm` | `21132a49355e` | main | 2026-09-25 | 49 |
| `atc-wallet` | `812a31d29236` | main | 2026-09-18 | 99 |
| `atc-zkp` | `a284eeab3dfe` | main | 2026-10-23 | 61 |
| `atclang` | `516482abbfa9` | main | 2026-11-13 | 141 |
| `aurora-ai` | `e05b172b9fe6` | main | 2026-11-23 | 556 |
| `demo-repository` | `58c6bf577cee` | main | 2026-11-06 | 22 |
| `genesis-chronicles` | `361dbc0a9e43` | main | 2026-11-17 | 92 |
| `genesis-engine` | `3c2be8c11c00` | main | 2026-10-23 | 210 |
| `genesis-franchise-factory` | `673fa560322b` | main | 2026-10-11 | 56 |
| `globus-os` | `200ac3186fd7` | fix/rustsec-2026-0620-curve25519-dalek | 2026-12-01 | 574 |

---

Maschinenlesbare Fassung: `KAI-LIVE-AUDIT-2026-12-01.catalog.json` (136 Datensätze mit Repo, Commit, Pfad, Blob-SHA, Symbol, Position, Verbindungen; 15 mit vollständiger Spezifikation; 7 Entfernungen dokumentiert).
