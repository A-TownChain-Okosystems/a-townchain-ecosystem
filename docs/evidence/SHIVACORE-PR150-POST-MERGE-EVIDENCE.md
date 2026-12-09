# ShivaCore PR #150 — Post-Merge Evidence Record

- Record ID: `KAI-EVIDENCE-SHIVACORE-PR150-POSTMERGE-001`
- Date: 2026-12-08
- Canonical implementation repository: [globus-os](https://github.com/A-TownChain-Okosystems/globus-os)
- Evidence repository: `a-townchain-ecosystem`
- PR: [#150 — force portable ChaCha20 backend for bare-metal builds](https://github.com/A-TownChain-Okosystems/globus-os/pull/150)
- Merge commit / current `globus-os/main`: `4bb01acc4c953fa26d745a2ccb10f66348183c8d`
- PR head before merge: `0c8c385eee5c492823dd0321b103dd20914abac0`
- Merge time: `2026-12-08T09:41:50Z`
- Classification: `CI_VERIFIED` for the tested build and QEMU boot matrix only; not `E2E_VERIFIED`, not hardware verified, not release verified.

## 1. Main and merge verification

The live Git ref `refs/heads/main` in `A-TownChain-Okosystems/globus-os` resolves to the merge commit above. PR #150 is closed and merged. The merge commit changes five files (+40/-4).

## 2. Post-merge workflow evidence

All eight push-triggered workflows queried for the exact merge commit completed successfully:

| Workflow | Run | Conclusion |
|---|---:|---|
| ShivaCore Kernel Boot | [48032054552](https://github.com/A-TownChain-Okosystems/globus-os/actions/runs/48032054552) | success |
| Rust CI | [48032054491](https://github.com/A-TownChain-Okosystems/globus-os/actions/runs/48032054491) | success |
| GlobusOS System CI | [48032054540](https://github.com/A-TownChain-Okosystems/globus-os/actions/runs/48032054540) | success |
| ATC Test Suite | [48032054411](https://github.com/A-TownChain-Okosystems/globus-os/actions/runs/48032054411) | success |
| SDK Build and Test | [48032054344](https://github.com/A-TownChain-Okosystems/globus-os/actions/runs/48032054344) | success |
| Cargo Security Audit (RustSec) | [48032054562](https://github.com/A-TownChain-Okosystems/globus-os/actions/runs/48032054562) | success |
| CodeQL | [48032054479](https://github.com/A-TownChain-Okosystems/globus-os/actions/runs/48032054479) | success |
| Repository Governance | [48032054451](https://github.com/A-TownChain-Okosystems/globus-os/actions/runs/48032054451) | success |

The combined commit-status endpoint returned no legacy status entries; the eight Actions workflow conclusions above are the recorded CI evidence.

## 3. BIOS/UEFI QEMU matrix

Run `48032054552`, attempt 1, contains six completed/successful jobs:

- `intel-haswell`
- `intel-skylake`
- `amd-zen2`
- `amd-epyc`
- `qemu-x86-64-baseline`
- `qemu-x86-64-avx2`

Every job completed the kernel ELF build, init payload build, BIOS/UEFI image creation, BIOS smoke test, OVMF UEFI firmware detection, UEFI smoke test, ACPI guest validation, SHA evidence manifest creation and artifact upload.

All six manifests report:
- `schema=globusos.boot-evidence.v1`
- `source_sha=4bb01acc4c953fa26d745a2ccb10f66348183c8d`
- `pr_head_sha=4bb01acc4c953fa26d745a2ccb10f66348183c8d`
- `pr_base_sha=unknown` (post-merge workflow context; do not infer a base SHA)
- BIOS and UEFI smoke outcomes: `success`
- BIOS and UEFI QEMU process exit code: `124` (harness timeout; the smoke-test step itself concluded success after checking expected boot-log markers)
- `acpi_guest_validation=PASS`
- `secure_boot_status=RESIDUAL_NOT_ASSERTED`
- `bare_metal_status=NOT_TESTED_BY_QEMU`

The QEMU timeout code is recorded explicitly; it is not represented as a clean QEMU exit. The successful smoke-test conclusion is based on the workflow's expected log-marker assertions.

### Image and log SHA-256 values

| Matrix profile | BIOS image | UEFI image | BIOS log | UEFI log |
|---|---|---|---|---|
| qemu-x86-64-baseline | `e61f26d805e7059bc7246f5acad06e05219fae894ac0928eaa037fdf5843a6b3` | `5d77be58d23ce0137698e35b8d65ab8a16f273cc7d6c24c342a2a4801da10f7a` | `d7b7d906365b4440722116b9950fccfe71b4a1441490bdedf73448b7677703da` | `9d099acc2d5c3c8c50080e4d82e77ab0e539e159062ae01c99ec255b72c38820` |
| intel-skylake | `e61f26d805e7059bc7246f5acad06e05219fae894ac0928eaa037fdf5843a6b3` | `618744e45696a39eb1d71108fec5271f7497e116fba755174ce5a2ac5881fe00` | `85022650efd912e8c9c29c1ae1a07577e39d3336f2cae1ebd263bcaf56fe5a59` | `70c81723ad6ca2e022276cdfe30ca72ea98df2445ab42c8a5fba299a3382c46f` |
| qemu-x86-64-avx2 | `e61f26d805e7059bc7246f5acad06e05219fae894ac0928eaa037fdf5843a6b3` | `37d3579ec2429307c10f1e6218e9c21cd131c9e581c1fbae13290ccc102eb0fe` | `f43eaf45d79a70b9d67fcf083ced69f9d3529b485a773302248847baeaa1994b` | `8771e9dd4a91f4e71d943a8ce480b9072a470707b92b969b5560f57355bda73c` |
| amd-zen2 | `e61f26d805e7059bc7246f5acad06e05219fae894ac0928eaa037fdf5843a6b3` | `52063cb9b80259571d99892167e1a4604b78ecbcfd4ebd0787d68b7f3cf1d495` | `7a4a9bbaa5782103143d1a81112c2afc1a086926216ac1a848c0e12fe389ce46` | `69fce5c21648061279f62a8eb379fc79b0e648ecdc1af9f5f063ba0161e8e533` |
| amd-epyc | `e61f26d805e7059bc7246f5acad06e05219fae894ac0928eaa037fdf5843a6b3` | `1d91e74ec567ae4ac6aad134f894449a6f36317cd41133a3175038403537858d` | `80d80d30d6cba48c86601aa78bd0573b1cf834f628b4ca9ebf82f23220ae82e1` | `0239ebf4a44369adf42afb3c16e6edbb37a98cdcbc418641316a1a7808a1efcc` |
| intel-haswell | `e61f26d805e7059bc7246f5acad06e05219fae894ac0928eaa037fdf5843a6b3` | `1a785bf0908b0a593f6ecf3bdc40efef895d7cd9260a51c6075aa20f68030e5e` | `f73d419c023fb4ce618a57a381b53efc986c9c014225d5c7e1ce73a406b7b09d` | `847bbb8e26dcca82f62b3ec5fd14162052d32d1adf5ca5a2a168bacb5e80d4ed` |

### Uploaded artifact bundle SHA-256

| Profile | Artifact | SHA-256 |
|---|---|---|
| qemu-x86-64-baseline | [16155645324](https://api.github.com/repos/A-TownChain-Okosystems/globus-os/actions/artifacts/16155645324) | `d8114933e3f21680e95aac7b6b08a3021f324b8feb4cb140bdefa2497956f4e3` |
| intel-skylake | [16155500103](https://api.github.com/repos/A-TownChain-Okosystems/globus-os/actions/artifacts/16155500103) | `6d63ba6bb8c06dc78e2aa1164f95a407e9cd5b10e06791f2abbaaa9deb26c625` |
| amd-zen2 | [16155021561](https://api.github.com/repos/A-TownChain-Okosystems/globus-os/actions/artifacts/16155021561) | `1e1b27edc72432b69aa7522bcfb993aea0f601fdf4d88deaf0692a22de6ffc6c` |
| amd-epyc | [16154881782](https://api.github.com/repos/A-TownChain-Okosystems/globus-os/actions/artifacts/16154881782) | `c3ef7d09e9b0e94d3ef093217356e256689249caa653db815a0f9f01fadd0f7e` |
| intel-haswell | [16154816270](https://api.github.com/repos/A-TownChain-Okosystems/globus-os/actions/artifacts/16154816270) | `25e0724502bb6a3444d967cf33cc16db4253d1ec0f6c7b0ca65c7605dedbc0a1` |
| qemu-x86-64-avx2 | [16153389147](https://api.github.com/repos/A-TownChain-Okosystems/globus-os/actions/artifacts/16153389147) | `306dad15198b2f9bf33b59626300e15c97b195d3d2ac05d55fd815c8aa25fbe9` |

Artifacts were reported unexpired at evidence collection time, with expiry `2027-03-08`.

## 4. Residual gates — separate and open

### GATE-HW-001 — Physical hardware boot
- Status: `OPEN / NOT_TESTED`
- Scope: actual supported Intel/AMD reference hardware, firmware boot path, serial/console capture, device/ACPI behavior and reproducible evidence.
- Acceptance: hardware model + firmware version + exact tested commit, BIOS/UEFI boot logs, image hashes, observed boot milestones, failures and repeatability.
- QEMU results do not satisfy this gate.

### GATE-SECURE-BOOT-001 — Secure Boot chain
- Status: `OPEN / NOT_ASSERTED`
- Scope: signed boot artifacts, trust-anchor/key custody, firmware db/dbx behavior, signature verification, revocation and fail-closed rejection of modified/unsigned artifacts.
- Acceptance: documented key provenance and custody, reproducible signing, positive boot with trusted signature, negative boot with invalid/revoked signature, and SHA-bound logs.
- OVMF UEFI boot success alone does not satisfy this gate.

### Other boundaries
- User identity/login is not claimed by this record.
- QEMU CPU profiles are virtualized acceptance profiles, not hardware compatibility certification.
- The evidence manifest reports `pr_base_sha=unknown`; this field remains unknown and is not backfilled by inference.

## 5. Decision

The portable ChaCha20 backend fix is merged and post-merge CI verified on the exact `main` commit. The six-profile BIOS/UEFI QEMU smoke matrix passed its workflow assertions and produced SHA-bound artifacts. Physical hardware and Secure Boot remain separate open gates. Do not promote this record to `E2E_VERIFIED`, `VERIFIED`, or release-ready based on these results alone.
