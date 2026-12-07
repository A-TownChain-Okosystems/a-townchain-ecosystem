# G1 SSOT Reconciliation — ShivaCore Canonical Ownership — 2026-12-07

**Audit:** KAI-WEAKNESS-2026-12-07  
**Normative repository:** atc-standards  
**Evidence branch:** audit/kai-weakness-2026-12-07 in a-townchain-ecosystem  
**Scope:** ShivaCore kernel ownership only. No standards or implementation files changed.

## Executive finding

**P0 — normative capability ownership is semantically ambiguous against the active source tree and the supporting repository's own role declaration.**

The current `atc-standards/registry/repositories.yaml` declares:
- `capabilities.kernel.canonical_repo: atc-shivacore`
- `repositories[].name: atc-shivacore` with `canonical: true`

However, the current `atc-shivacore/README.md` explicitly states that:
- the active kernel source-of-truth is `globus-os/modules/atc-shivacore/kernel/`;
- this repository is for support, specifications, governance and audit material;
- this repository is not a second canonical kernel source.

The current `globus-os` tree contains the active kernel crate at `modules/atc-shivacore/kernel/`, including `Cargo.toml` and the kernel source tree. Its component README describes ShivaCore as the kernel inside GlobusOS.

This is not merely an ecosystem README wording discrepancy. The registry uses `kernel.canonical_repo: atc-shivacore` and marks that repository canonical, while the repository's own README limits it to support/specification/governance and identifies the kernel implementation under GlobusOS. The likely defect is an overloaded `canonical`/capability meaning (specification authority versus implementation ownership); it must not be described as proof that the kernel implementation is duplicated.

## Exact live evidence

| Evidence | Current main SHA / blob SHA | Observation |
|---|---|---|
| atc-standards main | `5ef28537b8d076dd9548b86ca53819d869a34d1a` | Registry source commit |
| atc-standards `registry/repositories.yaml` | blob `81cb6898001804d9a1c774e302cf39248d7860fc` | generated date 2026-09-17; kernel canonical_repo points to atc-shivacore; repo marked canonical true |
| globus-os main | `95bce804be58e6e7a471284a850a4f128b347d0c` | Active OS/kernel implementation repository |
| globus-os `modules/atc-shivacore/README.md` | blob `95bf2a53d336d0557b1d43ef73ae791eb65fb69c` | Describes ShivaCore as the kernel within GlobusOS |
| globus-os `modules/atc-shivacore/kernel/Cargo.toml` | blob `9043f13a948d55e9e039524b6cdb97b7801d69c7` | Actual kernel Cargo package `shivacore` |
| atc-shivacore main | `d817de2deccb348f7f3bc82eb13ec015992aa7b8` | Support/specification repository |
| atc-shivacore `README.md` | blob `61bef10493254d9c851f6d2afee33ab701b217fa` | Explicitly says active kernel source-of-truth is in globus-os and no duplicate canonical kernel is maintained |

The repository registry was generated 2026-09-17, while the current GlobusOS main is 2026-12-07. The date difference alone does not prove a defect; the explicit ownership statements and live source-tree location establish the contradiction.

### Evidence-freshness defect in the ecosystem README

The current ecosystem README also embeds the abbreviated text `HEAD 9472b4c` beside its ShivaCore ownership statement. The live `globus-os` default-branch SHA resolved for this audit is `95bce804be58e6e7a471284a850a4f128b347d0c`. The embedded abbreviated SHA therefore does not identify the current observed default-branch HEAD and must not be used as current evidence. This does not invalidate the path/ownership statement, which is independently supported by the live kernel manifest and both repository READMEs; it does mean the README's inline SHA is stale or refers to an earlier snapshot and should be replaced with a generated full-SHA evidence reference or removed.


## Required normative correction

Proposed target ownership, pending formal standards ratification. The current review did not identify an existing dedicated SCR for this ShivaCore ownership distinction; do not reuse SCR-0131, whose scope is the post-SCR-0127 VM/consensus capability ambiguity. The atc-standards owner must allocate the next valid SCR ID through the normative change-control process.

| Capability / repository role | Target |
|---|---|
| Active ShivaCore kernel implementation | `globus-os/modules/atc-shivacore/kernel/` |
| GlobusOS operating-system integration | `globus-os` |
| ShivaCore specifications, HAL/ABI/boot contracts, governance and support material | `atc-shivacore` |
| Normative ownership registry | `atc-standards/registry/repositories.yaml` |

The registry must distinguish repository capability roles rather than use one ambiguous `canonical` boolean:
- `canonical_implementation_repo: globus-os`
- `canonical_implementation_path: modules/atc-shivacore/kernel`
- `support_specification_repo: atc-shivacore`
- `implementation_status: active`

The exact schema must be agreed by the registry owner before implementation. Do not copy the kernel implementation back into atc-shivacore or create a new standalone kernel repository.

## Required governance sequence

1. Open or identify the standards change request (SCR) for canonical kernel ownership.
2. Have the atc-standards owner ratify the repository/path mapping and the schema semantics.
3. Update the normative registry in atc-standards through its normal PR and validation gates.
4. Update ecosystem architecture and repository-integrity checks to consume the registry's canonical implementation path.
5. Keep atc-shivacore support documents and contracts; remove any CI rule that treats it as the implementation source.
6. Verify that only the GlobusOS kernel path is built/tested as the active ShivaCore implementation.
7. Record exact standards PR/merge SHA, GlobusOS source SHA, CI run/job/log and artifact digests.

## Non-goals

- Do not modify the kernel implementation.
- Do not archive atc-shivacore; it still has a legitimate specification/support role.
- Do not merge this audit PR as a substitute for standards ratification.
- Do not claim the entire GlobusOS kernel is verified based on path ownership evidence.

## Status

**G1: BLOCKED_PENDING_SHIVACORE_SCR_AND_STANDARDS_RATIFICATION.** The mismatch between registry role labels and implementation ownership declarations is proven from current repository content. The proposed implementation/support split is evidence-supported but remains a candidate until the normative standards owner ratifies it.
