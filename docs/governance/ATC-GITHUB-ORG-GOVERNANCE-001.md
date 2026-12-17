# ATC-GITHUB-ORG-GOVERNANCE-001 — Organization GitHub Governance Rollout

**Status:** Proposed rollout specification; not an applied GitHub configuration.
**Scope:** Active repositories governed by A-TownChain-Okosystems.
**Baseline repository:** `A-TownChain-Okosystems/a-townchain-ecosystem`
**Baseline commit:** `efafee46e03a58b64d4a7c64d9290f3ab206354b`
**Baseline date:** 2026-11-23 (commit timestamp); live configuration snapshot taken during preparation on 2026-11-28.

## 1. Authority and non-duplication

This document coordinates rollout and evidence. It does not create a competing normative standard.

Normative source:
- `components/atc-standards/governance/decision-rights/github-rulesets.md`
- ATC-GOV-001 and the ATC-GITHUB-001..010 control family.

Existing audit and execution references:
- `docs/system-readiness/ORG_PROTECTION_AUDIT_2026-11-17.md`
- `docs/governance/ATC-PR-REGISTRY-001-POLICY.md`

Where this rollout document conflicts with the normative source, the normative source prevails. Changes to normative policy must be made in `atc-standards` through its approval process; this repository remains the integration/control-plane evidence location.

## 2. Live baseline and discrepancy register

Read-only GitHub API observations for this repository at the baseline:
- Default branch: `main`.
- Branch protection reports enabled for `main`.
- Required status-check enforcement: `off`.
- Required status-check contexts: empty.
- Repository rulesets endpoint returned an empty list.
- Merge commit, squash, and rebase merge methods are enabled.
- Auto-merge is disabled.

The 2026-11-17 organization audit records this repository as unprotected. The later branch endpoint snapshot reports protection enabled, but with no required checks enforced. These observations are not equivalent: the state appears to have changed or the earlier inventory is stale. Preserve both records and resolve the discrepancy with a fresh organization-wide snapshot; do not silently rewrite historical evidence.

**Current classification for this repository:** PARTIALLY_PROTECTED / MERGE_GATE_NOT_ENFORCED.
This is not a claim that all organization repositories share the same state.

## 3. Rollout principles

1. **Catalog first, implementation second.** Inventory every active and archived repository, default branch, protection object, ruleset, merge setting, Actions workflow, and permission boundary before applying changes.
2. **Exact-SHA evidence.** Every CI and verification result must identify the tested commit SHA. A changed head invalidates prior exact-SHA evidence.
3. **No speculative required checks.** A check becomes required only after its exact GitHub check-run name is observed on a representative pull request head and its trigger behavior is verified.
4. **No merge on stale evidence.** Refresh PR head SHA, check runs, approvals, and mergeability immediately before merge.
5. **No parallel policy authority.** Use the ATC-GITHUB control family as the normative catalog. Avoid independently maintained duplicate rulesets.
6. **Fail closed.** Missing, stale, or unavailable evidence is BLOCKED, not PASS.
7. **No architecture or code changes as a side effect of governance configuration.**

## 4. Merge strategy

Current baseline allows merge commits, squash merges, and rebase merges simultaneously. This is a configuration choice, not a harmless default.

**Recommendation for standard application repositories:** prefer squash-only merging to keep one reviewed PR represented by one integration commit, provided the PR title/body and linked evidence preserve the audit trail.

**Exception:** repositories with an explicit release, signed-history, or multi-commit provenance requirement may retain merge commits, but the exception must be repository-specific, justified, and recorded.

Rebase merging should be disabled unless a repository has a documented reason and its commit-signing and provenance controls support it.

Do not change merge settings in this rollout until the repository profile and release/audit requirements have been reconciled. Auto-merge remains disabled until required checks are actively enforced and exact check names are validated.

## 5. Rulesets and legacy branch protection

Target state is a centrally governed ruleset profile aligned with ATC-GITHUB-001..010.

Migration sequence:
1. Snapshot current classic branch protection and rulesets.
2. Define the intended ruleset and repository profile.
3. Verify the ruleset's effective behavior on a pilot repository.
4. Compare effective ruleset behavior with legacy protection, including reviews, status checks, force-push restrictions, deletion restrictions, and bypass actors.
5. Keep legacy protection until the ruleset is demonstrably enforcing equivalent or stronger controls.
6. Remove redundant legacy rules only after a fresh API read proves the ruleset is active and effective.
7. Capture post-change API snapshots and PR enforcement evidence.

Temporary overlap is acceptable only during a controlled migration and must be documented. Do not assume that an empty repository-rulesets response means organization-level rulesets are absent; inspect organization-level policy with an appropriately authorized account.

## 6. Required checks admission gate

For every repository profile, record:

- workflow file path and workflow name;
- event trigger and branch filters;
- exact check-run name as GitHub reports it on a PR head;
- representative PR number and exact head SHA;
- run ID, job, conclusion, and URL;
- evidence that the check is produced for every relevant PR change;
- owner and last-verified timestamp.

A workflow that runs only on `push`, `schedule`, or `workflow_dispatch` is not sufficient unless the PR status-check behavior is separately proven.

Do not copy check names from another repository. Do not make a check required based solely on a workflow filename or job label. If no stable PR check exists, first repair the workflow trigger/reporting, then admit the check to the required set.

## 7. Reviews, admin enforcement, and Break-Glass

Target normal path:
- PR required for governed default branches;
- at least one independent approval, subject to repository profile and available reviewer model;
- dismiss stale approvals when new commits are pushed;
- require CODEOWNERS approval where ownership is defined;
- enforce rules for administrators;
- no routine bypass actors.

Break-Glass is an exceptional, auditable emergency path, not a routine merge route. Any emergency bypass must record:
- incident or security/audit issue ID and severity;
- reason normal review/check gates could not be completed;
- approving authority and actor performing the bypass;
- repository, target branch, PR, exact head SHA, and resulting merge SHA;
- available CI/security evidence and explicit residual risks;
- compensating review, remediation, and post-incident audit deadline.

A bypass without this record is a governance finding. Where GitHub does not expose a sufficiently restricted or attributable bypass mechanism, do not claim that Break-Glass is safely implemented.

## 8. Repository profiles and rollout order

Use the profiles already defined in the normative standards repository. Apply controls in risk order, not alphabetically.

Initial priority candidates from the existing 2026-11-17 audit:
1. `a-townchain` — consensus, state, and protocol-critical code.
2. `atc-shivacore` — kernel trusted computing base.
3. `atc-contracts` — contract execution.
4. `atclang` — language and compiler toolchain.
5. `globus-os` — operating system.
6. `a-townchain-ecosystem` — integration and evidence control plane.
7. `aurora-ai` — AI platform.

This is a rollout priority list, not a statement that these repositories currently satisfy their gates. Revalidate active/archive status and current HEAD before each rollout batch. Explicitly excluded repositories must have a documented owner decision and scope rationale.

## 9. Label taxonomy

Adopt the shared taxonomy only after checking existing organization and repository labels for duplicates, spelling variants, and conflicting meanings.

Suggested canonical groups:
- Layer: `layer:01-kernel`, `layer:02-os`, `layer:03-blockchain`, `layer:04-vm`, `layer:05-ai`
- Type: `type:bug`, `type:feature`, `type:security`, `type:audit`
- Priority: `priority:P0`, `priority:P1`, `priority:P2`, `priority:P3`
- Specification: `spec:kai-os`

Do not create organization labels until the complete current label inventory and ownership model have been checked. Preserve existing labels and migrate references before retiring duplicates.

## 10. Security and Actions baseline

Assess and record, per repository:
- least-privilege workflow token permissions;
- pinned third-party Actions and dependency update policy;
- secret scanning and push protection availability;
- CodeQL/code scanning applicability and actual workflow execution;
- Dependabot alerts and security updates;
- artifact retention and provenance;
- environment protection and deployment approvals where releases are performed.

A feature being enabled in settings is not equivalent to a passing security control. Evidence must include effective configuration and a representative successful or correctly blocking test.

## 11. Evidence and status vocabulary

Every rollout item must include:
- repository full name and default branch;
- observed HEAD full SHA;
- API endpoint or settings page and observation timestamp;
- before/after configuration snapshot;
- ruleset or protection identifier and effective target;
- workflow/check name and run/job evidence where relevant;
- actor/approver and change record;
- verification result and residual limitations.

Use controlled statuses: `IMPLEMENTED`, `TESTED`, `CI_VERIFIED`, `E2E_VERIFIED`, `VERIFIED`, `RESIDUAL`, `BLOCKED`, `EXCLUDED`.

Configuration write success alone is not verification. CI green is not E2E verification. Never promote a status without its corresponding evidence.

## 12. Acceptance gates

The organization rollout is complete only when:
- repository inventory reconciles with the live organization inventory;
- every active repository has an assigned governance profile or an approved exclusion;
- every governed default branch has an effective PR/review/CI gate;
- exact required check names are proven on current PR heads;
- merge strategies and auto-merge settings match the approved profile;
- admin enforcement and Break-Glass are explicitly tested/documented;
- security controls are assessed with applicability and evidence;
- before/after API snapshots and resulting commit SHAs are retained;
- a drift audit can detect subsequent configuration changes.

## 13. Current open blockers

- Organization-level rulesets and organization settings require an authorized administrative read; repository-scoped visibility alone is insufficient.
- The connected GitHub integration returned HTTP 403 for the classic branch-protection detail endpoint. The branch summary endpoint was readable, but does not expose the full protection payload.
- Exact required PR check-run names have not yet been admitted for this repository.
- Merge-strategy choice requires profile/release-policy confirmation before changing settings.
- Break-Glass mechanism and audit-log retention require an administrative capability review.

**No GitHub settings were changed by this specification.** This document is a proposed, reviewable rollout control and must pass the repository's normal PR and governance process before becoming binding.
