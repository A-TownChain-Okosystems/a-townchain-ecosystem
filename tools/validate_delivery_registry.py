#!/usr/bin/env python3
"""Fail-closed structural and semantic validation for the ATC delivery registry."""
from __future__ import annotations

import copy
import json
import re
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "control-plane" / "DELIVERY_REGISTRY.json"
SCHEMA = ROOT / "control-plane" / "DELIVERY_REGISTRY.schema.json"
SHA1_RE = re.compile(r"^[a-fA-F0-9]{40}$")
SHA256_RE = re.compile(r"^[a-fA-F0-9]{64}$")


def run_key(value: dict) -> tuple:
    return (value.get("repository"), value.get("workflow"), value.get("run_id"), value.get("run_attempt"))


def _walk_dicts(value: object, path: str = "$"):
    if isinstance(value, dict):
        yield path, value
        for key, child in value.items():
            yield from _walk_dicts(child, f"{path}.{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from _walk_dicts(child, f"{path}[{index}]")


def record_meets_minimum(record: dict) -> bool:
    kind, m, run = record.get("kind"), record.get("measurement", {}), record.get("run", {})
    if run.get("conclusion") != "success" or record.get("source", {}).get("commit_sha") != run.get("tested_sha"):
        return False
    if kind == "TEST_STABILITY":
        if m.get("quarantine"):
            return False
        outcomes = m.get("outcomes", [])
        if len(outcomes) < 20 or m.get("execution_count") != len(outcomes):
            return False
        counts = Counter(outcomes)
        flaky = round((len(outcomes) - max(counts.values(), default=0)) * 100.0 / len(outcomes), 6)
        return all(x == "PASS" for x in outcomes) and flaky == 0.0 and abs(float(m.get("flaky_rate_pct", -1)) - flaky) < 0.000001
    if kind == "FUZZING":
        minimum_seconds = 1800 if m.get("run_mode") == "PR" else 14400
        property_tests = m.get("property_tests", [])
        property_ids = [x.get("invariant_id") for x in property_tests]
        property_counts = {x.get("invariant_id"): x.get("generated_cases", 0) for x in property_tests}
        changed = set(m.get("changed_invariant_ids", []))
        property_ok = len(property_ids) == len(set(property_ids)) and set(property_counts) == changed and all(property_counts.get(x, 0) >= 10000 for x in changed)
        return m.get("duration_seconds", 0) >= minimum_seconds and m.get("generated_cases", 0) >= 0 and property_ok and all(m.get(k, 0) == 0 for k in ("crash_count", "hang_count", "sanitizer_findings", "invariant_violations"))
    if kind == "HARDWARE_QEMU":
        return m.get("boot_attempts", 0) > 0 and m.get("boot_successes", 0) == m.get("boot_attempts") and m.get("panic_count", 0) == 0 and m.get("reset_count", 0) == 0
    if kind == "HARDWARE_PHYSICAL":
        return m.get("cold_boot_attempts", 0) >= 100 and m.get("cold_boot_successes", 0) == m.get("cold_boot_attempts") and m.get("stress_duration_seconds", 0) >= 86400 and m.get("kernel_panic_count", 0) == 0 and m.get("data_integrity_error_count", 0) == 0
    return False


def qemu_firmware_modes_complete(records: list[dict]) -> bool:
    modes = {r.get("measurement", {}).get("firmware_mode") for r in records if r.get("kind") == "HARDWARE_QEMU"}
    return modes == {"BIOS", "UEFI"}


def validate(document: object, schema: dict) -> list[str]:
    errors: list[str] = []
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors.extend(f"schema:{e.json_path}: {e.message}" for e in validator.iter_errors(document))
    if not isinstance(document, dict):
        return errors
    statuses, priorities = document.get("status_enum"), document.get("priority_enum")
    if not isinstance(statuses, list) or not statuses or any(not isinstance(x, str) for x in statuses):
        errors.append("status_enum must be a non-empty list of strings")
        statuses = []
    if not isinstance(priorities, list) or not priorities:
        errors.append("priority_enum must be a non-empty list")
        priorities = []

    for path, value in _walk_dicts(document):
        if "status" in value and value["status"] not in statuses:
            errors.append(f"{path}.status is outside status_enum: {value['status']!r}")
        if "priority" in value and value["priority"] not in priorities:
            errors.append(f"{path}.priority is outside priority_enum: {value['priority']!r}")
        if value.get("status") == "VERIFIED":
            if document.get("evidence_contract", {}).get("api_verifier_enabled") is not True:
                errors.append(f"{path}: VERIFIED is disabled until trusted API verifier is enabled")
            if value.get("verification_level") != "VERIFIED":
                errors.append(f"{path}: VERIFIED status requires verification_level=VERIFIED")
            refs = value.get("evidence_run_refs", [])
            if not refs:
                errors.append(f"{path}: VERIFIED status requires evidence_run_refs")
            attestation = value.get("verification_attestation", {})
            if attestation.get("api_verified") is not True or attestation.get("artifact_digests_verified") is not True:
                errors.append(f"{path}: VERIFIED requires API and artifact-digest verification attestation")

    for key in ("documentation_index", "roadmap", "milestones", "checkpoints", "components", "functions", "sprints", "todos", "repository_inventory", "repository_delivery_plans"):
        records = document.get(key)
        if isinstance(records, list):
            ids = [x.get("id") for x in records if isinstance(x, dict)]
            if len(ids) != len(set(ids)):
                errors.append(f"{key} contains duplicate IDs")

    annual = document.get("annual_milestones")
    expected_annual_ids = {f"M{i:02d}" for i in range(1, 13)}
    if not isinstance(annual, list):
        errors.append("annual_milestones must be an array containing M01-M12")
        annual = []
    annual_ids = [x.get("id") for x in annual if isinstance(x, dict)]
    if len(annual_ids) != len(set(annual_ids)):
        errors.append("annual_milestones contains duplicate IDs")
    if set(annual_ids) != expected_annual_ids or len(annual_ids) != 12:
        errors.append("annual_milestones must contain each ID M01-M12 exactly once")
    known_ms = {x.get("id") for x in document.get("milestones", []) if isinstance(x, dict)}
    known_rm = {x.get("id") for x in document.get("roadmap", []) if isinstance(x, dict)}
    known_components = {x.get("id") for x in document.get("components", []) if isinstance(x, dict)}
    known_repositories = {x.get("repository") for x in document.get("repository_inventory", []) if isinstance(x, dict)}
    for index, item in enumerate(annual):
        if not isinstance(item, dict):
            continue
        item_path = f"$.annual_milestones[{index}]"
        for field, known, label in (
            ("delivery_milestone_ids", known_ms, "milestone"),
            ("roadmap_ids", known_rm, "roadmap"),
            ("component_ids", known_components, "component"),
            ("owner_repositories", known_repositories, "repository"),
        ):
            refs = item.get(field, [])
            if not isinstance(refs, list) or not refs:
                errors.append(f"{item_path}.{field} must be a non-empty array")
                continue
            if len(refs) != len(set(refs)):
                errors.append(f"{item_path}.{field} contains duplicate references")
            unknown = set(refs) - known
            if unknown:
                errors.append(f"{item_path}.{field} contains unknown {label} references: {sorted(unknown)}")
        dependencies = item.get("depends_on", [])
        if item.get("id") in dependencies:
            errors.append(f"{item_path}.depends_on must not contain its own ID")
        unknown_dependencies = set(dependencies) - expected_annual_ids
        if unknown_dependencies:
            errors.append(f"{item_path}.depends_on contains unknown annual milestone IDs: {sorted(unknown_dependencies)}")

    inventory, plans = document.get("repository_inventory", []), document.get("repository_delivery_plans", [])
    if isinstance(inventory, list) and isinstance(plans, list):
        inv_repos = [x.get("repository") for x in inventory if isinstance(x, dict)]
        plan_repos = [x.get("repository") for x in plans if isinstance(x, dict)]
        if len(inv_repos) != len(set(inv_repos)) or len(plan_repos) != len(set(plan_repos)):
            errors.append("repository inventory or delivery plans contain duplicate repository names")
        if set(inv_repos) != set(plan_repos):
            errors.append("repository inventory and delivery-plan repository sets differ")

    census = document.get("repository_census")
    if isinstance(census, dict):
        if census.get("total") != census.get("active", 0) + census.get("archived", 0):
            errors.append("repository_census.total must equal active + archived")
        if isinstance(inventory, list) and census.get("total") != len(inventory):
            errors.append("repository_census.total does not match repository_inventory length")
        if isinstance(inventory, list):
            active = sum(1 for x in inventory if isinstance(x, dict) and x.get("repository_state") == "ACTIVE")
            archived = sum(1 for x in inventory if isinstance(x, dict) and x.get("repository_state") == "ARCHIVED")
            if active != census.get("active") or archived != census.get("archived"):
                errors.append("repository_census active/archived counts do not match inventory")

    evidence = document.get("evidence_records", [])
    if not isinstance(evidence, list):
        evidence = []
    identities, available_runs = set(), set()
    for index, record in enumerate(evidence):
        if not isinstance(record, dict):
            continue
        path, source, run = f"$.evidence_records[{index}]", record.get("source", {}), record.get("run", {})
        key, m = run_key(run), record.get("measurement", {})
        local_key = m.get("test_id") or m.get("target_id") or m.get("profile_id") or m.get("platform_id")
        identity = key + (record.get("kind"), local_key)
        if identity in identities:
            errors.append(f"{path}: duplicate run/domain/measurement identity")
        identities.add(identity)
        available_runs.add(key)
        if not SHA1_RE.fullmatch(str(source.get("commit_sha", ""))) or not SHA1_RE.fullmatch(str(source.get("tree_sha", ""))):
            errors.append(f"{path}: invalid source commit/tree SHA")
        if source.get("commit_sha") != run.get("tested_sha"):
            errors.append(f"{path}: source.commit_sha must equal run.tested_sha")
        if run.get("repository") != record.get("owner", {}).get("repository"):
            errors.append(f"{path}: run repository must match evidence owner repository")
        quarantine = m.get("quarantine")
        if quarantine:
            try:
                expiry = datetime.fromisoformat(quarantine["expires_at"].replace("Z", "+00:00"))
                created = datetime.fromisoformat(quarantine["created_at"].replace("Z", "+00:00"))
                produced = datetime.fromisoformat(record["produced_at"].replace("Z", "+00:00"))
                if expiry <= produced or expiry <= created or expiry <= datetime.now(timezone.utc):
                    errors.append(f"{path}: quarantine is expired or has invalid time ordering")
            except (KeyError, ValueError, TypeError):
                errors.append(f"{path}: quarantine timestamps are invalid")
        for artifact in record.get("artifacts", []):
            if not SHA256_RE.fullmatch(str(artifact.get("sha256", ""))):
                errors.append(f"{path}: artifact SHA-256 is missing or malformed")

    for path, value in _walk_dicts(document):
        if value.get("status") != "VERIFIED":
            continue
        resolved = []
        for ref in value.get("evidence_run_refs", []):
            if run_key(ref) not in available_runs:
                errors.append(f"{path}: evidence run reference does not resolve: {run_key(ref)!r}")
            else:
                resolved.extend(r for r in evidence if isinstance(r, dict) and run_key(r.get("run", {})) == run_key(ref))
        required = set(value.get("required_evidence_kinds", []))
        if not required:
            errors.append(f"{path}: VERIFIED requires explicit required_evidence_kinds")
        observed = {r.get("kind") for r in resolved}
        if required - observed:
            errors.append(f"{path}: missing required evidence kinds: {sorted(required - observed)}")
        if "HARDWARE_PHYSICAL" in required:
            fingerprints = {r.get("measurement", {}).get("hardware_fingerprint_sha256") for r in resolved if r.get("kind") == "HARDWARE_PHYSICAL"}
            if len(fingerprints) < 2:
                errors.append(f"{path}: HARDWARE_PHYSICAL requires two distinct platform fingerprints")
        if "HARDWARE_QEMU" in required:
            if not qemu_firmware_modes_complete(resolved):
                errors.append(f"{path}: HARDWARE_QEMU requires separate BIOS and UEFI evidence")
        expected_sha = value.get("last_verified_sha")
        if not isinstance(expected_sha, str) or not SHA1_RE.fullmatch(expected_sha):
            errors.append(f"{path}: VERIFIED requires a valid last_verified_sha")
        elif any(r.get("source", {}).get("commit_sha") != expected_sha for r in resolved):
            errors.append(f"{path}: referenced evidence is stale or not bound to last_verified_sha")
        owner_repo = value.get("owner_repo") or value.get("repository") or value.get("canonical_repo")
        if owner_repo and any(r.get("owner", {}).get("repository") != owner_repo for r in resolved):
            errors.append(f"{path}: evidence owner repository does not match delivery record owner")
        if any(not record_meets_minimum(r) for r in resolved):
            errors.append(f"{path}: one or more referenced evidence records fail acceptance thresholds")
    return errors


def main() -> int:
    try:
        document = json.loads(REGISTRY.read_text(encoding="utf-8"))
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    except Exception as exc:
        print(f"FAIL-CLOSED: cannot load registry/schema: {exc}", file=sys.stderr)
        return 2
    errors = validate(document, schema)
    if "--self-test" in sys.argv:
        mutated = copy.deepcopy(document)
        mutated["registry_id"] = "WRONG"
        if not validate(mutated, schema):
            errors.append("self-test failed: invalid registry_id was not rejected")
        mutated = copy.deepcopy(document)
        mutated["repository_census"]["total"] = -1
        if not validate(mutated, schema):
            errors.append("self-test failed: invalid census was not rejected")
        mutated = copy.deepcopy(document)
        mutated["components"][0]["status"] = "UNKNOWN_STATUS"
        if not validate(mutated, schema):
            errors.append("self-test failed: invalid nested status was not rejected")
        mutated = copy.deepcopy(document)
        mutated["schema_version"] = "1.0.0"
        if not validate(mutated, schema):
            errors.append("self-test failed: old schema version was not rejected")
        mutated = copy.deepcopy(document)
        mutated["evidence_records"] = [{
            "kind": "TEST_STABILITY",
            "owner": {"repository": "owner/repo", "component_id": "COMP-TEST"},
            "source": {"commit_sha": "0" * 40, "tree_sha": "0" * 40},
            "run": {"repository": "owner/repo", "workflow": "ci.yml", "run_id": 1, "run_attempt": 1, "tested_sha": "1" * 40, "conclusion": "success"},
            "artifacts": [{"artifact_id": 1, "name": "sample", "sha256": "0" * 64}],
            "measurement": {"test_id": "sample", "test_fingerprint_sha256": "0" * 64, "execution_count": 20, "outcomes": ["PASS"] * 20, "flaky_rate_pct": 0, "environment_digest": "0" * 64},
            "produced_at": "2026-12-23T00:00:00Z"
        }]
        mismatch_errors = validate(mutated, schema)
        if not any("source.commit_sha must equal run.tested_sha" in error for error in mismatch_errors):
            errors.append("self-test failed: source/tested SHA mismatch was not specifically detected")
        mutated = copy.deepcopy(document)
        mutated["components"][0]["status"] = "VERIFIED"
        mutated["components"][0]["verification_level"] = "VERIFIED"
        mutated["components"][0]["last_verified_sha"] = "0" * 40
        mutated["components"][0]["evidence_run_refs"] = [{"repository": "owner/repo", "workflow": "ci.yml", "run_id": 1, "run_attempt": 1}]
        mutated["components"][0]["required_evidence_kinds"] = ["TEST_STABILITY"]
        mutated["components"][0]["verification_attestation"] = {"api_verified": True, "artifact_digests_verified": True, "checked_at": "2026-12-23T00:00:00Z", "verifier_workflow_run": "owner/repo/actions/runs/1"}
        if not validate(mutated, schema):
            errors.append("self-test failed: VERIFIED was accepted while API verifier is disabled")
        stable_sample = {
            "kind": "TEST_STABILITY",
            "source": {"commit_sha": "a" * 40},
            "run": {"conclusion": "success", "tested_sha": "a" * 40},
            "measurement": {
                "execution_count": 20,
                "outcomes": ["PASS"] * 20,
                "flaky_rate_pct": 0.0,
            },
        }
        if not record_meets_minimum(stable_sample):
            errors.append("self-test failed: stable 20/20 test sample was rejected")
        stable_sample["measurement"]["quarantine"] = {"reason": "quarantined"}
        if record_meets_minimum(stable_sample):
            errors.append("self-test failed: quarantined test was accepted as PASS")
        bios_only = [{"kind": "HARDWARE_QEMU", "measurement": {"firmware_mode": "BIOS"}}]
        bios_uefi = bios_only + [{"kind": "HARDWARE_QEMU", "measurement": {"firmware_mode": "UEFI"}}]
        if qemu_firmware_modes_complete(bios_only) or not qemu_firmware_modes_complete(bios_uefi):
            errors.append("self-test failed: QEMU BIOS/UEFI separation is not enforced")
        missing_annual = copy.deepcopy(document)
        missing_annual.pop("annual_milestones", None)
        if not any("annual_milestones" in error for error in validate(missing_annual, schema)):
            errors.append("self-test failed: missing annual milestone bindings were not rejected")
        duplicate_annual = copy.deepcopy(document)
        duplicate_annual["annual_milestones"].append(copy.deepcopy(duplicate_annual["annual_milestones"][0]))
        if not any("annual_milestones" in error and "duplicate" in error for error in validate(duplicate_annual, schema)):
            errors.append("self-test failed: duplicate annual milestone IDs were not rejected")
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        print("PASS: schema and semantic negative self-tests")
        return 0
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("PASS: DELIVERY_REGISTRY.json matches Draft 2020-12 schema and semantic invariants")
    print(f"repositories={len(document['repository_inventory'])}; plans={len(document['repository_delivery_plans'])}; evidence_records={len(document.get('evidence_records', []))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
