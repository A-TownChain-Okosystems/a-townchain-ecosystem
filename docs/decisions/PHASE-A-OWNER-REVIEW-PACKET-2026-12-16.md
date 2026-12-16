# Phase-A-Owner-Review-Paket – 25 Spiegelverträge

**Dokument-ID:** ATC-ECOSYSTEM-SUBTREE-OWNER-REVIEW-001  
**Stand:** 2026-12-16  
**Zielrepository:** `A-TownChain-Okosystems/a-townchain-ecosystem`  
**Zugehöriger PR:** [#288](https://github.com/A-TownChain-Okosystems/a-townchain-ecosystem/pull/288)  
**Mapping-Quelle:** `governance/subtree-mapping.json`  
**Zweck:** Einzelreview und dokumentierte Owner-Entscheidung für jeden der 25 Spiegelverträge.

## 1. Status und Verbindlichkeit

Dieses Dokument ist ein **Review-Arbeitsblatt**, keine Owner-Freigabe und keine Sync-Autorisierung.

Merge-Nachweis PR #288 (GitHub-Live-Prüfung, 2026-12-16):
- PR: `MERGED` am 2026-12-16 um 06:10:15 UTC; Squash-Merge-Commit: `52cbab0d4e693d334b0703ab86d04c7eec8809e3`.
- Eingereichte Reviews: 1 allgemeines `APPROVED`-Review von `ShivaCoreDev` am 06:08:52 UTC; Review-Body leer.
- Das allgemeine PR-Review enthält keine 25 separaten Vertragsentscheidungen.
- Daraus folgt weiterhin: **0/25 Owner-Einzelentscheidungen nachgewiesen**.

Die `CODEOWNERS`- und `.atc/ownership.yaml`-Blobs belegen deklarierte Zuständigkeit. Sie belegen keine Zustimmung zu diesem Mapping. Eine allgemeine PR-Review darf nicht automatisch als Annahme aller 25 Einzelverträge interpretiert werden.

**Sperren bleiben aktiv:** `sync_authorization=NONE_PHASE_C_NOT_AUTHORIZED` für alle 25 Verträge. Phase A bleibt `IN_PROGRESS`. Phase B ist nicht begonnen; Phase C ist `NOT AUTHORIZED`.


## 1a. Mainline-Revalidierung nach PR #288 und PR #291

- Aktueller Ziel-Branch: `main`.
- Mainline-HEAD vor dieser Konsolidierung: `b2454f8df4e1fc24bd41e50b2a946f5ab569b09f`.
- Mainline-Tree: `d644eb721cbd800181cab2758ec9a2278a531276`.
- PR #291 ist am 2026-12-16 um 06:22:17 UTC gemergt; sein Merge-Commit ist der aktuelle Mainline-HEAD.
- GitHub meldet die Signatur dieses Mainline-Commits als `verified=true`, Grund `valid`.
- Die drei Governance-Dateien aus PR #288/#290/#291 bleiben von den 25 referenzierten Contract-Mirror-Pfaden getrennt; die Konsolidierung ändert keine Mirror-Implementierungen.
- Zusätzliche Live-Nachprüfung während der PR-#290-Konsolidierung nach PR #291: alle 25 Source-Branches erneut direkt über GitHub abgefragt; 25/25 HEAD-SHAs und 25/25 Tree-SHAs stimmen mit den gebundenen Werten überein; 0 Drift, 0 Fehler.
- Source-Revalidierung aus dem dokumentierten Lauf 2026-12-16 06:11:00 UTC: 25/25 Source-HEAD-SHAs und 25/25 Source-Tree-SHAs stimmen mit den gebundenen Werten überein; 0 Drift, 0 Fehler.
- Die Target-Evidenz wurde auf den unmittelbar vor dieser Konsolidierung geprüften Mainline-HEAD und Tree-SHA aktualisiert.
- **Abgrenzung:** SHA-Identität und Mainline-Integrität ersetzen weder Owner-Einzelentscheidungen noch die Behandlung der 11 `BLOCKED_RESIDUAL`-Pfadinstanzen.

## Owner-Entscheidung – begründete Empfehlung (keine Owner-Freigabe)

Auf ausdrückliche Nutzeranweisung wurde für jeden Vertrag eine risikobasierte Empfehlung erstellt. Diese Empfehlung ist eine Entscheidungsvorlage und **keine vorgetäuschte Owner-Freigabe**. Die verbindlichen Felder `Owner-Entscheidung`, Reviewer, Zeitpunkt und Evidenz bleiben `PENDING`, bis der autorisierte Repository-Owner sie bestätigt.

| ID | Repository | Empfohlene Disposition | Begründung / Auflage |
|---|---|---|---|
| A-01 | `a-townchain` | `ACCEPT_AS_MAPPED` | D2/D3-Regeln sind nachvollziehbar; SHARED_OWNED-Dateien bleiben geteilt. CHANGELOG.md bleibt UNASSIGNED und darf nicht synchronisiert werden. |
| A-02 | `a-townchain-os` | `ACCEPT_AS_MAPPED` | Legacy-Copy-Vertrag mit enger D2-Allowlist. KAI-OS-/Installer-Rolle ist kein separater Kernel; keine Ausweitung auf nicht gelistete Pfade. |
| A-03 | `a-townchain-os-docs` | `ACCEPT_AS_MAPPED` | Dokumentationsspiegel mit expliziter Allowlist; neue Verzeichnisse und nicht gelistete Pfade bleiben gesperrt. |
| A-04 | `atc-algorithm` | `ACCEPT_AS_MAPPED` | Legacy-Copy mit begrenzter Allowlist; keine algorithmische Implementierung aus diesem Mapping heraus autorisieren. |
| A-05 | `atc-compute` | `ACCEPT_AS_MAPPED` | Begrenzte Allowlist und klare Source-Ownership; Änderungen bleiben auf gelistete Pfade beschränkt. |
| A-06 | `atc-contracts` | `BLOCK` | 11 physische Pfadinstanzen mit 21M/360M-Supply-Cap-Konflikt. Kein Mapping-Acceptance, bis normative SSOT-, Implementierungs- und Testauflösung nachgewiesen ist. |
| A-07 | `atc-explorer` | `CONFIRM_BLOCKED` | Archivierte historische Quelle; keine Sync- oder Reaktivierungsfreigabe. |
| A-08 | `atc-indexer` | `CONFIRM_BLOCKED` | Archivierte historische Quelle; keine Sync- oder Reaktivierungsfreigabe. |
| A-09 | `atc-interop` | `CONFIRM_BLOCKED` | Archivierte historische Quelle; keine Sync- oder Reaktivierungsfreigabe. |
| A-10 | `atc-launchpad` | `ACCEPT_AS_MAPPED` | Begrenzte D2-Allowlist und Source-Ownership; keine implizite Erweiterung auf neue Pfade. |
| A-11 | `atc-marketplace` | `ACCEPT_AS_MAPPED` | Explizite Source-/Shared-Ownership-Regeln; Shared-Dateien bleiben geteilt und müssen getrennt geprüft werden. |
| A-12 | `atc-mining` | `CONFIRM_BLOCKED` | Archivierte historische Quelle; keine Sync- oder Reaktivierungsfreigabe. |
| A-13 | `atc-node` | `ACCEPT_AS_MAPPED` | Begrenzte D2-Allowlist; Shared-Ownership bleibt erhalten. CI-Fehler sind separat und ändern nicht die Mapping-Autorität. |
| A-14 | `atc-oracle` | `CONFIRM_BLOCKED` | Archivierte historische Quelle; keine Sync- oder Reaktivierungsfreigabe. |
| A-15 | `atc-sdk` | `ACCEPT_AS_MAPPED` | Explizite Allowlist und Shared-Ownership; fehlendes Cargo-Manifest/CI-Matrix-Problem ist separat zu beheben, nicht durch Mapping-Ausweitung. |
| A-16 | `atc-shivacore` | `CONFIRM_BLOCKED` | Nicht-kanonischer/frozen Spiegel; kanonischer Kernel liegt unter globus-os/modules/atc-shivacore/kernel. Keine automatische Neubindung. |
| A-17 | `atc-standards` | `ACCEPT_AS_MAPPED` | Nur explizit erlaubte Nicht-Registry-Pfade. Normative registry/** und ausgeschlossene Workflows bleiben unangetastet; atc-standards bleibt normative SSOT. |
| A-18 | `atc-storage` | `CONFIRM_BLOCKED` | Archivierte historische Quelle; keine Sync- oder Reaktivierungsfreigabe. |
| A-19 | `atc-vm` | `CONFIRM_BLOCKED` | Nicht-kanonischer/frozen Spiegel; kanonischer VM-Pfad liegt in a-townchain/components/vm. Keine automatische Neubindung. |
| A-20 | `atc-wallet` | `CONFIRM_BLOCKED` | Archivierte historische Quelle; kanonischer Wallet-Pfad liegt in a-townchain/components/wallet. Keine automatische Neubindung. |
| A-21 | `atc-zkp` | `ACCEPT_AS_MAPPED` | Explizite crates/docs/tools-Allowlist und Shared-Ownership; neue Pfade bleiben Review-pflichtig. |
| A-22 | `atclang` | `ACCEPT_AS_MAPPED` | Full-history-Import mit expliziter D2-Allowlist; Source-Ownership für gelistete Pfade. |
| A-23 | `aurora-ai` | `ACCEPT_AS_MAPPED` | Full-history-Import mit enger Allowlist; Runtime-Ownership bleibt aurora-ai, normative Standards bleiben atc-standards. |
| A-24 | `genesis-chronicles` | `ACCEPT_AS_MAPPED` | Legacy-Copy mit begrenzter Allowlist; keine parallele Runtime-SSOT daraus ableiten. |
| A-25 | `genesis-engine` | `ACCEPT_AS_MAPPED` | Full-history-Import; Genesis Engine bleibt Runtime-SSOT. Eingebettete Franchise-Factory-Kopie bleibt nicht Production-SSOT. |

**Verteilung:** 15 `ACCEPT_AS_MAPPED`, 1 `BLOCK`, 9 `CONFIRM_BLOCKED`. Keine `REVISE_MAPPING`-Empfehlung. Bei den 15 Annahmen gilt ausschließlich die bestehende D2-Allowlist und D3-Zuordnung; alle Exclusions, UNMAPPED-/UNASSIGNED-Pfade und Shared-Ownership-Grenzen bleiben verbindlich. 

**Nicht freigegeben:** Sync, Workflow-Aktivierung, Änderung von Quell-Repositories oder automatische Kanonizitäts-Neubindung. Phase B bleibt bis zur formellen Phase-A-Freigabe geschlossen.


## 2. Zulässige Einzelentscheidungen

| Entscheidung | Bedeutung | Wirkung |
|---|---|---|
| `ACCEPT_AS_MAPPED` | Vertrag einschließlich Quelle, Ziel, D2/D3, Historie und Residuals akzeptiert | Nur Review-Evidenz; keine Sync-Freigabe |
| `REVISE_MAPPING` | Konkrete Feld-/Pfadkorrektur erforderlich | Mapping bleibt bis zur Korrektur offen |
| `BLOCK` | Quelle oder Mapping nicht ausreichend belastbar | Vertrag bleibt gesperrt |
| `CONFIRM_BLOCKED` | Bestehende D4-/Kanonizitäts-Sperre ausdrücklich bestätigt | `BLOCKED` bleibt bestehen |
| `REVISE_WITH_EXPLICIT_CANONICALITY_EVIDENCE` | Nur mit dokumentierter kanonischer Quelle, Owner-Entscheidung und vollständigen SHA-/Pfadnachweisen | Keine automatische Umleitung oder Entsperrung |

Für jede Entscheidung sind einzutragen: Reviewer-Identität, Zeitpunkt, Entscheidung, Begründung, betroffene Felder/Pfade und Evidenz-Commit oder Review-URL. Leere Felder gelten als **PENDING**, nicht als Zustimmung.

## 3. Gesamtmatrix – 25 Einzelverträge

Owner-Deklaration für alle Zeilen: `ShivaCoreDev`; zusätzliche Maintainer-Deklaration: `ShivaCoreDev`, `aurora-superagent`. Die jeweiligen CODEOWNERS- und Ownership-Blob-SHAs sind im Mapping je Vertrag hinterlegt.

| Nr. | Quelle | Source-HEAD | Source-Tree | Target | Historie / Modell | D2-Allowlist | Erforderliche Owner-Entscheidung | Nachfolger-Hinweis | Review |
|---:|---|---|---|---|---|---:|---|---|---|
| 1 | `a-townchain` | `43815cc87abe0d5d8b09cec7416d7041093ae991` | `f5ad6b0a12ff79898cd69979bc05c3442f4a52c8` | `components/a-townchain` | SUBTREE_FULL_HISTORY / IMPORTED | 11 prefixes / 12 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 2 | `a-townchain-os` | `8dbbb5ddfad1c170b30f3307fd9a646426d05b97` | `99fae8f2468c5654309119056c41e50f1a976016` | `components/a-townchain-os` | LEGACY_COPY / NOT_PRESENT | 4 prefixes / 8 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 3 | `a-townchain-os-docs` | `a77d811d733b54b81903d67486f1b9f1ec0609d8` | `acbff631ff778524dbb7089b541687cebbb9afb6` | `components/a-townchain-os-docs` | LEGACY_COPY / NOT_PRESENT | 19 prefixes / 24 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 4 | `atc-algorithm` | `f25b43383433766c43df6c5c494ecb70cdb4a4b7` | `bce31cbd81b9c4a9dfc65b0b77fcd29727ea4c13` | `components/atc-algorithm` | LEGACY_COPY / NOT_PRESENT | 6 prefixes / 9 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 5 | `atc-compute` | `89d833edf338085d6141b0c703ebf92a0db83a5e` | `e140d5a5bc884bd56d037296397c0de879adea94` | `components/atc-compute` | LEGACY_COPY / NOT_PRESENT | 3 prefixes / 8 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 6 | `atc-contracts` | `72c4fa27427b02d1c55e1802978c59b78dc2d266` | `df8357efe06d00e8dd741cf42cee001a7ef2fe30` | `components/atc-contracts` | LEGACY_COPY / NOT_PRESENT | 12 prefixes / 11 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 7 | `atc-explorer` | `c4da05304f214bb68bd942e7705c96c35d9a18ae` | `9aa7f3c6f2f90c33c0a92646a5ff5ce9964347ff` | `components/atc-explorer` | BLOCKED / NOT_PRESENT | 0 prefixes / 6 root files | BLOCKED – bestätigen oder begründet neu entscheiden | — | PENDING |
| 8 | `atc-indexer` | `7f3da49f30464471c8c1597ed59f6223050e79e4` | `382a3bb7e4d0ab12338344a01890fe5a38b1655d` | `components/atc-indexer` | BLOCKED / NOT_PRESENT | 0 prefixes / 6 root files | BLOCKED – bestätigen oder begründet neu entscheiden | — | PENDING |
| 9 | `atc-interop` | `5905fca02274704a00bdf708948180bc211a46d3` | `1d0dbc1c6ce05ad26b0808ba4e663758a9fa5b51` | `components/atc-interop` | BLOCKED / NOT_PRESENT | 0 prefixes / 6 root files | BLOCKED – bestätigen oder begründet neu entscheiden | — | PENDING |
| 10 | `atc-launchpad` | `83067c0bd13e8d2f0db81bbd2e203e3da9ae94d9` | `cd5df3ac7997edf9d5fa808c6c33cb09efd889a3` | `components/atc-launchpad` | LEGACY_COPY / NOT_PRESENT | 3 prefixes / 6 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 11 | `atc-marketplace` | `3e5e945cd342a18d7f4196714f3bfea491ed7711` | `4a65f54c66082bca4f1a7901e31b49f2c5acc470` | `components/atc-marketplace` | LEGACY_COPY / NOT_PRESENT | 3 prefixes / 7 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 12 | `atc-mining` | `227f2d700307191f59596c5a78ccfd3a4b657aa9` | `84535a74f93d5cd674b7d54195dacf741f1e9033` | `components/atc-mining` | BLOCKED / NOT_PRESENT | 0 prefixes / 7 root files | BLOCKED – bestätigen oder begründet neu entscheiden | — | PENDING |
| 13 | `atc-node` | `821d049efc5b592e4728b36b64038d4ce5e7d2c6` | `d100109595ef03d1c77682d4eed2e2cc354e11b7` | `components/atc-node` | LEGACY_COPY / NOT_PRESENT | 4 prefixes / 8 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 14 | `atc-oracle` | `8087d34ddb8c2d40a60178e8f3b4c52ea67d52a8` | `2fce137a779ca392551c1e9d2ee44027ea17ae8a` | `components/atc-oracle` | BLOCKED / NOT_PRESENT | 0 prefixes / 7 root files | BLOCKED – bestätigen oder begründet neu entscheiden | — | PENDING |
| 15 | `atc-sdk` | `d898d77caad857f632f13bd6a81ba9b22dc2d67f` | `474c1216fe9aa9b5af8470c10b12f1ba67319d65` | `components/atc-sdk` | LEGACY_COPY / NOT_PRESENT | 4 prefixes / 13 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 16 | `atc-shivacore` | `d817de2deccb348f7f3bc82eb13ec015992aa7b8` | `23798545d06b1b5e1ce1425c3ae47916e8ed4790` | `components/atc-shivacore` | BLOCKED / IMPORTED | 0 prefixes / 6 root files | BLOCKED – bestätigen oder begründet neu entscheiden | A-TownChain-Okosystems/globus-os:modules/atc-shivacore/kernel (REVIEW_REQUIRED_NOT_REBOUND) | PENDING |
| 17 | `atc-standards` | `6b814d8415d4a785016e100caa44a33b1c1509e3` | `1c61d1fe9465d83e28f1915522d0dc2896da2573` | `components/atc-standards` | LEGACY_COPY / NOT_PRESENT | 22 prefixes / 8 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 18 | `atc-storage` | `230746c1dc5e4c1355c2707368de50d6c1008660` | `307d3d2a179de1ed5d82618dfbe78f072ba6d4c0` | `components/atc-storage` | BLOCKED / NOT_PRESENT | 0 prefixes / 7 root files | BLOCKED – bestätigen oder begründet neu entscheiden | — | PENDING |
| 19 | `atc-vm` | `21132a49355eb5fd6ea4b8a7b4e4deb5d9be60f0` | `d60af19553baf4ff88a3098c81a683d77ba7096e` | `components/atc-vm` | BLOCKED / NOT_PRESENT | 0 prefixes / 8 root files | BLOCKED – bestätigen oder begründet neu entscheiden | A-TownChain-Okosystems/a-townchain:components/vm (REVIEW_REQUIRED_NOT_REBOUND) | PENDING |
| 20 | `atc-wallet` | `812a31d292364304c72cae8be6f448c130d7428e` | `2f624447b95a9ad723bf2e1369bf8e541bc427b5` | `components/atc-wallet` | BLOCKED / NOT_PRESENT | 0 prefixes / 8 root files | BLOCKED – bestätigen oder begründet neu entscheiden | A-TownChain-Okosystems/a-townchain:components/wallet (REVIEW_REQUIRED_NOT_REBOUND) | PENDING |
| 21 | `atc-zkp` | `40606f1eceb4bfe2b79e9e07601727b76f27f547` | `84c7a5fb88f1c14754d087e188f4903eb10621eb` | `components/atc-zkp` | LEGACY_COPY / NOT_PRESENT | 3 prefixes / 8 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 22 | `atclang` | `d27766782cf9bad6f34c900c86c5002eea9212f7` | `7a6b4708998089ca7188d5f58581dbf6dc193262` | `components/atclang` | SUBTREE_FULL_HISTORY / IMPORTED | 5 prefixes / 7 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 23 | `aurora-ai` | `e05b172b9fe65a5fd7b5e27f8c77558422e67cf6` | `4be0d7d56f4fd897aef57a59587ebbd53917c799` | `components/aurora-ai` | SUBTREE_FULL_HISTORY / IMPORTED | 6 prefixes / 7 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 24 | `genesis-chronicles` | `361dbc0a9e4340713c63894d5f4fb8e5bf031fb9` | `7d5bb27b6eb8a034b0dee0a45ecd71c3b891eebd` | `components/genesis-chronicles` | LEGACY_COPY / NOT_PRESENT | 6 prefixes / 13 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |
| 25 | `genesis-engine` | `3c2be8c11c00bf5b6a1a4de87760004e9c5d35ef` | `f0dda75a1594dff540f3146fcec1aa99ccd8dc19` | `components/genesis-engine` | SUBTREE_FULL_HISTORY / IMPORTED | 4 prefixes / 7 root files | Kanonizität und Mapping bestätigen oder korrigieren | — | PENDING |

## 4. Einzelreview-Blätter

Die folgenden 25 Abschnitte sind unabhängig auszufüllen. Ein Owner muss jeden Vertrag ausdrücklich annehmen, korrigieren oder sperren. Die Mapping-SHAs binden den geprüften Stand; vor Abschluss von Phase A sind sie erneut gegen die dann aktuellen Default-Branches zu validieren.

### A-01 – a-townchain

- Quellrepository: `A-TownChain-Okosystems/a-townchain`
- Source-HEAD / Tree-SHA: `43815cc87abe0d5d8b09cec7416d7041093ae991` / `f5ad6b0a12ff79898cd69979bc05c3442f4a52c8`
- Zielpfad: `components/a-townchain`
- Historie / Modell: `IMPORTED` / `SUBTREE_FULL_HISTORY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `25e4f40a809bb0b500e7122506b5e41a7d5ba75d`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `ai/**`, `apps/**`, `components/**`, `docs/**`, `ecosystem/**`, `kernel/**`, `modules/**`, `specs/**`, `standards/**`, `tooling/**`, `tools/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `CONSOLIDATION_PLAN.md`, `ECOSYSTEM_RUNBOOK.md`, `Cargo.toml`, `smart_contract_registry.atc`, `smart_contracts.atc`, `Cargo.toml`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 24; `SHARED_OWNED` 18; `UMBRELLA_OWNED` 2; `UNASSIGNED` 1; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-02 – a-townchain-os

- Quellrepository: `A-TownChain-Okosystems/a-townchain-os`
- Source-HEAD / Tree-SHA: `8dbbb5ddfad1c170b30f3307fd9a646426d05b97` / `99fae8f2468c5654309119056c41e50f1a976016`
- Zielpfad: `components/a-townchain-os`
- Historie / Modell: `NOT_PRESENT` / `LEGACY_COPY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `1dcd81fd82cfb1476999b3752312aae550cd4f7f`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `docs/**`, `kai-os/**`, `packaging/**`, `tests/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `GOVERNANCE.md`, `SPEC-DRAFT-AIP-001.md`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 13; `SHARED_OWNED` 11; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-03 – a-townchain-os-docs

- Quellrepository: `A-TownChain-Okosystems/a-townchain-os-docs`
- Source-HEAD / Tree-SHA: `a77d811d733b54b81903d67486f1b9f1ec0609d8` / `acbff631ff778524dbb7089b541687cebbb9afb6`
- Zielpfad: `components/a-townchain-os-docs`
- Historie / Modell: `NOT_PRESENT` / `LEGACY_COPY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `9e41a54ac2ee9243c64e2cf6c04c1a22bda158c4`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `aistudio/**`, `atclang/**`, `atcpkg/**`, `backend/**`, `blockchain/**`, `core/**`, `devnet/**`, `gateway/**`, `integrations/**`, `mobile/**`, `module-docs/**`, `modules/**`, `monitoring/**`, `reports/**`, `scripts/**`, `shivaos/**`, `tests/**`, `tools/**`, `wiki/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `AAA_ASSET_SYSTEM_v1.md`, `ATCLANG_FIRST.md`, `ATC_ARCHITECTURE_REFERENCE_MODEL.md`, `ATC_OS_ARCHITECTURE_REFERENCE_MODEL.md`, `ATC_VM_ARCHITECTURE_REFERENCE_MODEL.md`, `ECOSYSTEM.md`, `GENESIS_BUS_ARCHITECTURE.md`, `GENESIS_CIVILIZATION_PLATFORM_v4.md`, `GENESIS_COMMUNICATION_LAYER_v2.md`, `GENESIS_FRANCHISE_FACTORY_v1.md`, `GENESIS_FRANCHISE_FACTORY_v2.md`, `MASTER_OVERVIEW.md`, `NAMING_CONVENTIONS.md`, `SPRINT_ROADMAP.md`, `TODO.md`, `VERSION`, `MASTER_OVERVIEW-001.json`, `start.atc`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 44; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-04 – atc-algorithm

- Quellrepository: `A-TownChain-Okosystems/atc-algorithm`
- Source-HEAD / Tree-SHA: `f25b43383433766c43df6c5c494ecb70cdb4a4b7` / `bce31cbd81b9c4a9dfc65b0b77fcd29727ea4c13`
- Zielpfad: `components/atc-algorithm`
- Historie / Modell: `NOT_PRESENT` / `LEGACY_COPY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `4feadb7f0fe439b322d0d0f6329e8a7a7d9abebf`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `docs/**`, `schemas/**`, `specs/**`, `src/**`, `tests/**`, `tools/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `GOVERNANCE.md`, `Cargo.toml`, `Cargo.toml`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 16; `SHARED_OWNED` 1; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-05 – atc-compute

- Quellrepository: `A-TownChain-Okosystems/atc-compute`
- Source-HEAD / Tree-SHA: `89d833edf338085d6141b0c703ebf92a0db83a5e` / `e140d5a5bc884bd56d037296397c0de879adea94`
- Zielpfad: `components/atc-compute`
- Historie / Modell: `NOT_PRESENT` / `LEGACY_COPY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `48512f089d16a5a9d5c2382998cfba4426527c04`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `docs/**`, `src/**`, `tests/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `Cargo.toml`, `Cargo.toml`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 12; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-06 – atc-contracts

- Quellrepository: `A-TownChain-Okosystems/atc-contracts`
- Source-HEAD / Tree-SHA: `72c4fa27427b02d1c55e1802978c59b78dc2d266` / `df8357efe06d00e8dd741cf42cee001a7ef2fe30`
- Zielpfad: `components/atc-contracts`
- Historie / Modell: `NOT_PRESENT` / `LEGACY_COPY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `90bf186b93f6fa5e4836fdf73ed9d1679eaf06a3`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `atc8300/**`, `atcoin/**`, `base/**`, `bridge/**`, `contracts/**`, `docs/**`, `examples/**`, `exec_chain/**`, `governance/**`, `modules/**`, `standards/**`, `tests/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `COMPONENT_PLAN.md`, `DEPLOYMENT.md`, `TESTPLAN.md`, `smart_contract_registry.atc`, `smart_contracts.atc`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`, `**:BLOCKED`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 24; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-07 – atc-explorer

- Quellrepository: `A-TownChain-Okosystems/atc-explorer`
- Source-HEAD / Tree-SHA: `c4da05304f214bb68bd942e7705c96c35d9a18ae` / `9aa7f3c6f2f90c33c0a92646a5ff5ce9964347ff`
- Zielpfad: `components/atc-explorer`
- Historie / Modell: `NOT_PRESENT` / `BLOCKED`
- Kanonizitätsstatus: `ARCHIVED_HISTORICAL_SOURCE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `68341b520e173fd456be4bd053a6e35adeebd9f9`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: Keine (gesperrter Vertrag).
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`, `D4-ARCHIVED-SOURCE-BLOCK`, `G0-NONCANONICAL-SOURCE-BLOCK`, `**:BLOCKED`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): keine; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `CONFIRM_BLOCKED` oder `REVISE_WITH_EXPLICIT_CANONICALITY_EVIDENCE`.

### A-08 – atc-indexer

- Quellrepository: `A-TownChain-Okosystems/atc-indexer`
- Source-HEAD / Tree-SHA: `7f3da49f30464471c8c1597ed59f6223050e79e4` / `382a3bb7e4d0ab12338344a01890fe5a38b1655d`
- Zielpfad: `components/atc-indexer`
- Historie / Modell: `NOT_PRESENT` / `BLOCKED`
- Kanonizitätsstatus: `ARCHIVED_HISTORICAL_SOURCE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `c3901a13410360650c01760f8f15af72c2927d56`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: Keine (gesperrter Vertrag).
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`, `D4-ARCHIVED-SOURCE-BLOCK`, `G0-NONCANONICAL-SOURCE-BLOCK`, `**:BLOCKED`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): keine; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `CONFIRM_BLOCKED` oder `REVISE_WITH_EXPLICIT_CANONICALITY_EVIDENCE`.

### A-09 – atc-interop

- Quellrepository: `A-TownChain-Okosystems/atc-interop`
- Source-HEAD / Tree-SHA: `5905fca02274704a00bdf708948180bc211a46d3` / `1d0dbc1c6ce05ad26b0808ba4e663758a9fa5b51`
- Zielpfad: `components/atc-interop`
- Historie / Modell: `NOT_PRESENT` / `BLOCKED`
- Kanonizitätsstatus: `ARCHIVED_HISTORICAL_SOURCE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `af73af3c55aa986309ff0067670465d643bcf474`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: Keine (gesperrter Vertrag).
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`, `D4-ARCHIVED-SOURCE-BLOCK`, `G0-NONCANONICAL-SOURCE-BLOCK`, `**:BLOCKED`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): keine; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `CONFIRM_BLOCKED` oder `REVISE_WITH_EXPLICIT_CANONICALITY_EVIDENCE`.

### A-10 – atc-launchpad

- Quellrepository: `A-TownChain-Okosystems/atc-launchpad`
- Source-HEAD / Tree-SHA: `83067c0bd13e8d2f0db81bbd2e203e3da9ae94d9` / `cd5df3ac7997edf9d5fa808c6c33cb09efd889a3`
- Zielpfad: `components/atc-launchpad`
- Historie / Modell: `NOT_PRESENT` / `LEGACY_COPY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `4593916afdf6f0c02770c2196490dc44a359aab0`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `docs/**`, `src/**`, `tests/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 10; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-11 – atc-marketplace

- Quellrepository: `A-TownChain-Okosystems/atc-marketplace`
- Source-HEAD / Tree-SHA: `3e5e945cd342a18d7f4196714f3bfea491ed7711` / `4a65f54c66082bca4f1a7901e31b49f2c5acc470`
- Zielpfad: `components/atc-marketplace`
- Historie / Modell: `NOT_PRESENT` / `LEGACY_COPY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `45c514d5b29127deeaaaccaaf532921e01ca6023`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `docs/**`, `modules/**`, `tests/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `Cargo.toml`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 11; `SHARED_OWNED` 2; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-12 – atc-mining

- Quellrepository: `A-TownChain-Okosystems/atc-mining`
- Source-HEAD / Tree-SHA: `227f2d700307191f59596c5a78ccfd3a4b657aa9` / `84535a74f93d5cd674b7d54195dacf741f1e9033`
- Zielpfad: `components/atc-mining`
- Historie / Modell: `NOT_PRESENT` / `BLOCKED`
- Kanonizitätsstatus: `ARCHIVED_HISTORICAL_SOURCE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `44d9bc09881b65f73fe7ec47033219fbe44f25db`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: Keine (gesperrter Vertrag).
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `Cargo.toml`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`, `D4-ARCHIVED-SOURCE-BLOCK`, `G0-NONCANONICAL-SOURCE-BLOCK`, `**:BLOCKED`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SHARED_OWNED` 1; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `CONFIRM_BLOCKED` oder `REVISE_WITH_EXPLICIT_CANONICALITY_EVIDENCE`.

### A-13 – atc-node

- Quellrepository: `A-TownChain-Okosystems/atc-node`
- Source-HEAD / Tree-SHA: `821d049efc5b592e4728b36b64038d4ce5e7d2c6` / `d100109595ef03d1c77682d4eed2e2cc354e11b7`
- Zielpfad: `components/atc-node`
- Historie / Modell: `NOT_PRESENT` / `LEGACY_COPY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `0c610cb010287e75beda63dbc2d675c2f4185f44`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `docs/**`, `src/**`, `tests/**`, `tools/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `Cargo.toml`, `Cargo.toml`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 13; `SHARED_OWNED` 1; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-14 – atc-oracle

- Quellrepository: `A-TownChain-Okosystems/atc-oracle`
- Source-HEAD / Tree-SHA: `8087d34ddb8c2d40a60178e8f3b4c52ea67d52a8` / `2fce137a779ca392551c1e9d2ee44027ea17ae8a`
- Zielpfad: `components/atc-oracle`
- Historie / Modell: `NOT_PRESENT` / `BLOCKED`
- Kanonizitätsstatus: `ARCHIVED_HISTORICAL_SOURCE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `fd10c6aa6fbaa925231eff759c5377d4f49f5daf`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: Keine (gesperrter Vertrag).
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `Cargo.toml`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`, `D4-ARCHIVED-SOURCE-BLOCK`, `G0-NONCANONICAL-SOURCE-BLOCK`, `**:BLOCKED`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): keine; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `CONFIRM_BLOCKED` oder `REVISE_WITH_EXPLICIT_CANONICALITY_EVIDENCE`.

### A-15 – atc-sdk

- Quellrepository: `A-TownChain-Okosystems/atc-sdk`
- Source-HEAD / Tree-SHA: `d898d77caad857f632f13bd6a81ba9b22dc2d67f` / `474c1216fe9aa9b5af8470c10b12f1ba67319d65`
- Zielpfad: `components/atc-sdk`
- Historie / Modell: `NOT_PRESENT` / `LEGACY_COPY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `e86d59ee958f502fdac1e3afec35a3057a9405d4`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `docs/**`, `modules/**`, `tests/**`, `typescript/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `COMPONENT_PLAN.md`, `api_client.atc`, `client.atc`, `contract_bindings.atc`, `event_subscriber.atc`, `types.atc`, `utils.atc`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 18; `SHARED_OWNED` 2; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-16 – atc-shivacore

- Quellrepository: `A-TownChain-Okosystems/atc-shivacore`
- Source-HEAD / Tree-SHA: `d817de2deccb348f7f3bc82eb13ec015992aa7b8` / `23798545d06b1b5e1ce1425c3ae47916e8ed4790`
- Zielpfad: `components/atc-shivacore`
- Historie / Modell: `IMPORTED` / `BLOCKED`
- Kanonizitätsstatus: `NON_CANONICAL_OR_FROZEN_SOURCE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `71aa50ad708cb04ec733cb13b89e712ef422111c`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: Keine (gesperrter Vertrag).
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`, `D4-ARCHIVED-SOURCE-BLOCK`, `G0-NONCANONICAL-SOURCE-BLOCK`, `**:BLOCKED`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): keine; Default `UNASSIGNED`
- Kanonischer Nachfolger: `A-TownChain-Okosystems/globus-os:modules/atc-shivacore/kernel` – REVIEW_REQUIRED_NOT_REBOUND
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `CONFIRM_BLOCKED` oder `REVISE_WITH_EXPLICIT_CANONICALITY_EVIDENCE`.

### A-17 – atc-standards

- Quellrepository: `A-TownChain-Okosystems/atc-standards`
- Source-HEAD / Tree-SHA: `6b814d8415d4a785016e100caa44a33b1c1509e3` / `1c61d1fe9465d83e28f1915522d0dc2896da2573`
- Zielpfad: `components/atc-standards`
- Historie / Modell: `NOT_PRESENT` / `LEGACY_COPY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `57283bcb3f8a4571b50a94b091724bd77ffd1a1f`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `934fa9c88f4a39125f4632f43594993fbe2d050f`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `approval/**`, `atc/**`, `ats/**`, `audits/**`, `change-requests/**`, `contracts/**`, `docs/**`, `evidence/**`, `governance/**`, `legal/**`, `licenses/**`, `licensing/**`, `profiles/**`, `protocols/**`, `references/**`, `schemas/**`, `sdk/**`, `security/**`, `standards/**`, `templates/**`, `tests/**`, `tools/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `GOVERNANCE.md`, `INDEX.md`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 31; `UMBRELLA_OWNED` 8; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-18 – atc-storage

- Quellrepository: `A-TownChain-Okosystems/atc-storage`
- Source-HEAD / Tree-SHA: `230746c1dc5e4c1355c2707368de50d6c1008660` / `307d3d2a179de1ed5d82618dfbe78f072ba6d4c0`
- Zielpfad: `components/atc-storage`
- Historie / Modell: `NOT_PRESENT` / `BLOCKED`
- Kanonizitätsstatus: `ARCHIVED_HISTORICAL_SOURCE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `1842c535c5fe0896a3d0e83b825a5cc46e5accfb`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: Keine (gesperrter Vertrag).
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `Cargo.toml`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`, `D4-ARCHIVED-SOURCE-BLOCK`, `G0-NONCANONICAL-SOURCE-BLOCK`, `**:BLOCKED`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): keine; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `CONFIRM_BLOCKED` oder `REVISE_WITH_EXPLICIT_CANONICALITY_EVIDENCE`.

### A-19 – atc-vm

- Quellrepository: `A-TownChain-Okosystems/atc-vm`
- Source-HEAD / Tree-SHA: `21132a49355eb5fd6ea4b8a7b4e4deb5d9be60f0` / `d60af19553baf4ff88a3098c81a683d77ba7096e`
- Zielpfad: `components/atc-vm`
- Historie / Modell: `NOT_PRESENT` / `BLOCKED`
- Kanonizitätsstatus: `NON_CANONICAL_OR_FROZEN_SOURCE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `8b516775a4e31086a215b1dec6e863f0f60dae83`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: Keine (gesperrter Vertrag).
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `Cargo.toml`, `Cargo.toml`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`, `D4-ARCHIVED-SOURCE-BLOCK`, `G0-NONCANONICAL-SOURCE-BLOCK`, `**:BLOCKED`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SHARED_OWNED` 1; Default `UNASSIGNED`
- Kanonischer Nachfolger: `A-TownChain-Okosystems/a-townchain:components/vm` – REVIEW_REQUIRED_NOT_REBOUND
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `CONFIRM_BLOCKED` oder `REVISE_WITH_EXPLICIT_CANONICALITY_EVIDENCE`.

### A-20 – atc-wallet

- Quellrepository: `A-TownChain-Okosystems/atc-wallet`
- Source-HEAD / Tree-SHA: `812a31d292364304c72cae8be6f448c130d7428e` / `2f624447b95a9ad723bf2e1369bf8e541bc427b5`
- Zielpfad: `components/atc-wallet`
- Historie / Modell: `NOT_PRESENT` / `BLOCKED`
- Kanonizitätsstatus: `ARCHIVED_HISTORICAL_SOURCE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `b060dd1f60b9661896f2c88409eb62573400fbbb`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: Keine (gesperrter Vertrag).
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `Cargo.toml`, `Cargo.toml`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`, `D4-ARCHIVED-SOURCE-BLOCK`, `G0-NONCANONICAL-SOURCE-BLOCK`, `**:BLOCKED`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `UMBRELLA_OWNED` 3; `SHARED_OWNED` 1; Default `UNASSIGNED`
- Kanonischer Nachfolger: `A-TownChain-Okosystems/a-townchain:components/wallet` – REVIEW_REQUIRED_NOT_REBOUND
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `CONFIRM_BLOCKED` oder `REVISE_WITH_EXPLICIT_CANONICALITY_EVIDENCE`.

### A-21 – atc-zkp

- Quellrepository: `A-TownChain-Okosystems/atc-zkp`
- Source-HEAD / Tree-SHA: `40606f1eceb4bfe2b79e9e07601727b76f27f547` / `84c7a5fb88f1c14754d087e188f4903eb10621eb`
- Zielpfad: `components/atc-zkp`
- Historie / Modell: `NOT_PRESENT` / `LEGACY_COPY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `f989661c42fd8e275c995f4ef92cd43f5891f455`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `crates/**`, `docs/**`, `tools/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `GOVERNANCE.md`, `Cargo.toml`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 12; `SHARED_OWNED` 7; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-22 – atclang

- Quellrepository: `A-TownChain-Okosystems/atclang`
- Source-HEAD / Tree-SHA: `d27766782cf9bad6f34c900c86c5002eea9212f7` / `7a6b4708998089ca7188d5f58581dbf6dc193262`
- Zielpfad: `components/atclang`
- Historie / Modell: `IMPORTED` / `SUBTREE_FULL_HISTORY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `7f1be68cae5750b5a5ffd6482f045cc404f60aa1`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `crates/**`, `docs/**`, `examples/**`, `specs/**`, `tools/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `GOVERNANCE.md`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 13; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-23 – aurora-ai

- Quellrepository: `A-TownChain-Okosystems/aurora-ai`
- Source-HEAD / Tree-SHA: `e05b172b9fe65a5fd7b5e27f8c77558422e67cf6` / `4be0d7d56f4fd897aef57a59587ebbd53917c799`
- Zielpfad: `components/aurora-ai`
- Historie / Modell: `IMPORTED` / `SUBTREE_FULL_HISTORY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `36cf35bcc92c983f6e6afe1eda927079453f2d2f`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `docs/**`, `modules/**`, `schemas/**`, `sdk/**`, `tests/**`, `tools/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `GOVERNANCE.md`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 14; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-24 – genesis-chronicles

- Quellrepository: `A-TownChain-Okosystems/genesis-chronicles`
- Source-HEAD / Tree-SHA: `361dbc0a9e4340713c63894d5f4fb8e5bf031fb9` / `7d5bb27b6eb8a034b0dee0a45ecd71c3b891eebd`
- Zielpfad: `components/genesis-chronicles`
- Historie / Modell: `NOT_PRESENT` / `LEGACY_COPY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `d4c76ff4cf277e15a276d8201b6da9548d7adec0`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `api/**`, `contracts/**`, `docs/**`, `engine/**`, `modules/**`, `tests/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `COMPONENT_PLAN.md`, `GAME_SPEC.md`, `battle_system.atc`, `breeding.atc`, `genesis_chronicles_contract.atc`, `leaderboard.atc`, `marketplace_contract.atc`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 20; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.

### A-25 – genesis-engine

- Quellrepository: `A-TownChain-Okosystems/genesis-engine`
- Source-HEAD / Tree-SHA: `3c2be8c11c00bf5b6a1a4de87760004e9c5d35ef` / `f0dda75a1594dff540f3146fcec1aa99ccd8dc19`
- Zielpfad: `components/genesis-engine`
- Historie / Modell: `IMPORTED` / `SUBTREE_FULL_HISTORY`
- Kanonizitätsstatus: `SOURCE_IDENTITY_BOUND_CANONICALITY_REVIEW_REMAINS_A_PHASE_A_GATE`
- Repository-Owner-Deklaration: `ShivaCoreDev`; CODEOWNERS Blob `a010a8f0994d89ffcbc6d84cca1a123a65e9681c`, Regel `* @ShivaCoreDev`
- Maintainer-Deklaration: `ShivaCoreDev, aurora-superagent`; `.atc/ownership.yaml` Blob `8c2b1ed69dbff4fa7af4a19cd0d947adbaa01b27`; Architecture-Team `ShivaCoreDev`
- D2-Allowlist: `docs/**`, `franchise_factory/**`, `modules/**`, `tools/**`
- D2-Root-Dateien: `README.md`, `ARCHITECTURE.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `ROADMAP.md`, `Cargo.toml`
- D2-Exclusion-Referenzen: `D2-ATC-METADATA`, `D2-GITHUB-METADATA`, `D2-GENERATED-REGISTERS`, `D2-BUILD-ARTIFACTS`, `D2-LOCKFILES`, `D2-ATC-STANDARDS-WORKFLOWS`, `D2-ATC-STANDARDS-REGISTRY`, `D2-A-TOWNCHAIN-DUPLICATE-CONTRACTS`
- D3-Regelklassen (Regelanzahl, nicht Dateizahl): `SOURCE_OWNED` 12; `SHARED_OWNED` 8; Default `UNASSIGNED`
- Kanonischer Nachfolger: Kein Nachfolger im Mapping eingetragen.
- Sync-Autorisierung: `NONE_PHASE_C_NOT_AUTHORIZED`
- Owner-Entscheidung: **PENDING**
- Review-Identität / Zeitpunkt / Evidenz: **PENDING**

**Erforderliche Einzelentscheidung:** `ACCEPT_AS_MAPPED`, `REVISE_MAPPING` oder `BLOCK`.


## 5. Supply-Cap-Residual – korrigierte Pfadvollständigkeit

Die erneute Pfadprüfung hat die frühere Angabe **10 Dateien / 7 fehlende Pfade** korrigiert.

- **11 physische Pfadinstanzen** wurden in den drei Spiegelbäumen gefunden.
- Das entspricht **10 eindeutigen Repository+Blob-Instanzen**, da zwei Pfade im Repository `atc-contracts` denselben Governance-Blob referenzieren.
- Über alle drei Spiegelbäume existieren vier unterschiedliche Blob-Inhalte.
- Verteilung der physischen Pfade: `atc-contracts` 5; `a-townchain/apps/atc-contracts` 3; `a-townchain/components/contracts` 3.
- Die drei zuvor dokumentierten Pfade waren unvollständig. Acht weitere physische Pfadinstanzen wurden jetzt einzeln identifiziert.
- Alle 11 Spiegelpfade enthalten den 21M-Wert; die jeweils gebundenen Source-Blobs enthalten den 360M-Wert. Source- und Target-Blob-SHAs stehen vollständig in der Mapping-Datei.

| Nr. | Quellrepo | Quellpfad | Zielpfad | Source-Blob-SHA | Target-Blob-SHA | Source-Wert | Target-Wert |
|---:|---|---|---|---|---|---|---|
| 1 | `A-TownChain-Okosystems/atc-contracts` | `modules/atc-contracts/atc8300/atc8300.atc` | `components/atc-contracts/modules/atc-contracts/atc8300/atc8300.atc` | `ccf3c01419a7493bbdb1cc16d235d8268a257832` | `835b2181c857221c80af02bb938766cb74f00063` | `360_000_000_000_000_000_000_000_000` | `21_000_000_000_000_000_000_000_000` |
| 2 | `A-TownChain-Okosystems/atc-contracts` | `exec_chain/tests/t03_atcoin_supply_cap.atc` | `components/atc-contracts/exec_chain/tests/t03_atcoin_supply_cap.atc` | `2ccb39dc9c14a3bf448d4524a207ee090cc4a7ec` | `bc0a52daa077f1d62065f63c6dd43826dcc94d74` | `360000000` | `21000000` |
| 3 | `A-TownChain-Okosystems/atc-contracts` | `exec_chain/tests/vectors/t03.json` | `components/atc-contracts/exec_chain/tests/vectors/t03.json` | `2319167d3680dc8a223c28fc69a6793ac63b2f88` | `e0e6f132dc774e5175cf1b3645c78166fa12ce8e` | `minted_total=360000000` | `minted_total=21000000` |
| 4 | `A-TownChain-Okosystems/atc-contracts` | `governance/governance_contract.atc` | `components/atc-contracts/governance/governance_contract.atc` | `05ccbe27aef5f96e283ef91271cf29ebae0990c6` | `7f69941c4fd5dd4b35a155e44d3b8961caca3434` | `total_supply=360000000000000000000000000` | `total_supply=21000000000000000000000000` |
| 5 | `A-TownChain-Okosystems/atc-contracts` | `modules/atc-contracts/governance/governance_contract.atc` | `components/atc-contracts/modules/atc-contracts/governance/governance_contract.atc` | `05ccbe27aef5f96e283ef91271cf29ebae0990c6` | `7f69941c4fd5dd4b35a155e44d3b8961caca3434` | `total_supply=360000000000000000000000000` | `total_supply=21000000000000000000000000` |
| 6 | `A-TownChain-Okosystems/a-townchain` | `apps/atc-contracts/exec_chain/tests/t03_atcoin_supply_cap.atc` | `components/a-townchain/apps/atc-contracts/exec_chain/tests/t03_atcoin_supply_cap.atc` | `2ccb39dc9c14a3bf448d4524a207ee090cc4a7ec` | `bc0a52daa077f1d62065f63c6dd43826dcc94d74` | `360000000` | `21000000` |
| 7 | `A-TownChain-Okosystems/a-townchain` | `apps/atc-contracts/exec_chain/tests/vectors/t03.json` | `components/a-townchain/apps/atc-contracts/exec_chain/tests/vectors/t03.json` | `2319167d3680dc8a223c28fc69a6793ac63b2f88` | `e0e6f132dc774e5175cf1b3645c78166fa12ce8e` | `minted_total=360000000` | `minted_total=21000000` |
| 8 | `A-TownChain-Okosystems/a-townchain` | `apps/atc-contracts/governance/governance_contract.atc` | `components/a-townchain/apps/atc-contracts/governance/governance_contract.atc` | `05ccbe27aef5f96e283ef91271cf29ebae0990c6` | `7f69941c4fd5dd4b35a155e44d3b8961caca3434` | `total_supply=360000000000000000000000000` | `total_supply=21000000000000000000000000` |
| 9 | `A-TownChain-Okosystems/a-townchain` | `components/contracts/exec_chain/tests/t03_atcoin_supply_cap.atc` | `components/a-townchain/components/contracts/exec_chain/tests/t03_atcoin_supply_cap.atc` | `2ccb39dc9c14a3bf448d4524a207ee090cc4a7ec` | `bc0a52daa077f1d62065f63c6dd43826dcc94d74` | `360000000` | `21000000` |
| 10 | `A-TownChain-Okosystems/a-townchain` | `components/contracts/exec_chain/tests/vectors/t03.json` | `components/a-townchain/components/contracts/exec_chain/tests/vectors/t03.json` | `2319167d3680dc8a223c28fc69a6793ac63b2f88` | `e0e6f132dc774e5175cf1b3645c78166fa12ce8e` | `minted_total=360000000` | `minted_total=21000000` |
| 11 | `A-TownChain-Okosystems/a-townchain` | `components/contracts/governance/governance_contract.atc` | `components/a-townchain/components/contracts/governance/governance_contract.atc` | `05ccbe27aef5f96e283ef91271cf29ebae0990c6` | `7f69941c4fd5dd4b35a155e44d3b8961caca3434` | `total_supply=360000000000000000000000000` | `total_supply=21000000000000000000000000` |

**Wichtige Zählkorrektur:** `atc-contracts/governance/governance_contract.atc` und `atc-contracts/modules/atc-contracts/governance/governance_contract.atc` haben innerhalb desselben Source-Repositories denselben Blob-SHA. Es sind zwei physische Pfade, aber nur eine Repository+Blob-Instanz. Die alte Verteilung `4 + 3 + 3` zählte die vier unterschiedlichen Blob-Instanzen im `atc-contracts`-Mirror und nicht alle fünf physischen Pfade.

**Status aller elf Pfade:** `BLOCKED_RESIDUAL`. Keine automatische Korrektur und keine Synchronisation. Die 360M-Quelle ist ein gemessener Vergleichswert, aber diese Inventur ersetzt nicht die separate normative SSOT-, Implementierungs- und Testverifikation. Die Protokollabweichung bleibt außerhalb der Sync-Freigabe zu bearbeiten.

## 6. Weitere Phase-A-Residuals

| Residual | Aktueller Status | Erforderliche Behandlung |
|---|---|---|
| 7 archivierte Quellen | `BLOCKED` | `CONFIRM_BLOCKED` oder formelle Nachfolger-/Reaktivierungsentscheidung |
| 2 nicht-kanonische/frozen Quellen (`atc-vm`, `atc-shivacore`) | `BLOCKED` | Kanonische Nachfolger und Ownership ausdrücklich bestätigen; keine automatische Neubindung |
| `atc-contracts` Supply-Cap-Abweichung | `BLOCKED_RESIDUAL` | 11 Pfadinstanzen und Blob-SHAs einzeln geprüft; separate normative Auflösung erforderlich |
| `UNASSIGNED` | 1 Datei: `a-townchain/CHANGELOG.md` | Erzeugungsautorität und Owner entscheiden; bis dahin blockiert |
| D2 `UNMAPPED` | Alle nicht explizit erlaubten Pfade | Nicht synchronisieren; neue Pfade nur nach Review |
| `.atc/**` | `BLOCKED` | Governance-Metadaten-Vertrag fehlt |
| Generierte Register | `BLOCKED` | Generator- und Änderungsautorität klären |
| `atc-standards/registry/**` | `BLOCKED` | Normative SSOT bleibt unangetastet |
| `.github/**` außerhalb der expliziten Sonderregel | `UNMAPPED` | Per Pfad prüfen; D3 hebt D2 nicht auf |
| Lockfiles | `UNMAPPED` | Separate Entscheidung erforderlich |
| Neue Verzeichnisse | Reviewpflichtig | Keine implizite Allowlist-Erweiterung |

## 7. Abschlusskriterien Phase A

Phase A darf erst geschlossen werden, wenn alle folgenden Punkte nachgewiesen sind:

1. 25/25 Einzelentscheidungen mit Reviewer, Zeitstempel, Begründung und Evidenz.
2. 25/25 Source-Identitäten und kanonische Zuständigkeiten bestätigt oder ausdrücklich `BLOCKED`.
3. D2-Pfadregeln, Exclusions und D3-Ownership ohne widersprüchliche oder unbelegte Zuordnungen.
4. 11/11 Supply-Cap-Pfadinstanzen mit Source-/Target-Blob-SHA erfasst; separate Protokollabweichung weiterhin gesperrt, bis SSOT und Implementierung verifiziert sind.
5. Jedes `UNMAPPED`/`UNASSIGNED`-Residual entschieden oder ausdrücklich als gesperrt akzeptiert.
6. Source-HEADs, Source-Tree-SHAs, Target-HEAD und Blob-Evidenz unmittelbar vor Abschluss erneut geprüft.
7. Keine implizite Sync-Freigabe aus einer Owner-Review; `sync_authorization=NONE_PHASE_C_NOT_AUTHORIZED` bleibt bestehen.

## 8. Phasengrenzen

- **Phase A:** Review und Korrektur des Mapping-Vertrags. Status `IN_PROGRESS`.
- **Phase B:** D5/D7/D8 und Migrationsvertrag; erst nach Phase-A-Abschluss.
- **Phase C:** Workflow-Implementierung, CI-Integration und Betrieb; bis Abschluss von A und B ausdrücklich `NOT AUTHORIZED`.

Dieses Paket ändert keine Workflows, Manifeste oder Quell-Repositories. Es erteilt keine Sync-Freigabe und nimmt keine Owner-Entscheidung vorweg.
