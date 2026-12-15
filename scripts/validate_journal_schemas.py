#!/usr/bin/env python3
"""Validate KAI Developer Journal schemas and G2 inventory integrity."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
JOURNAL_DIR = ROOT / "docs/development-journal"
SCHEMA_DIR = JOURNAL_DIR / "schemas"
ENTRY_SCHEMA = SCHEMA_DIR / "journal-entry.schema.json"
REVIEW_SCHEMA = SCHEMA_DIR / "migration-review.schema.json"
REGISTRY_DIR = JOURNAL_DIR / "registry"
MANIFEST = REGISTRY_DIR / "migration-manifest.json"
REVIEW_PATTERN = "review-batch-*.json"
SHA1_RE = re.compile(r"^[0-9a-f]{40}$")


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def validate_inventory() -> int:
    manifest = load_json(MANIFEST)
    repositories = manifest["repositories"]
    candidates = manifest["candidates"]
    batches = manifest["batches"]
    summary = manifest["summary"]

    require(len(repositories) == manifest["scope"]["repository_count"],
            "manifest repository_count does not match repositories")
    require(len(repositories) == summary["active_repositories"] + summary["archived_repositories"],
            "active + archived repository counts do not match")
    repo_names = [item["repository"] for item in repositories]
    require(len(repo_names) == len(set(repo_names)), "duplicate repository in manifest")

    for item in repositories:
        require(SHA1_RE.fullmatch(item["head_sha"]) is not None,
                f'{item["repository"]}: invalid HEAD SHA')
        require(SHA1_RE.fullmatch(item["tree_sha"]) is not None,
                f'{item["repository"]}: invalid tree SHA')
        require(item["tree_truncated"] is False,
                f'{item["repository"]}: truncated tree cannot pass G2 inventory validation')

    candidate_ids = [item["candidate_id"] for item in candidates]
    require(len(candidate_ids) == len(set(candidate_ids)), "duplicate candidate_id")
    require(len(candidates) == summary["candidate_path_entries"],
            "candidate_path_entries does not match candidates")

    manifest_index = {
        (item["repository"], item["path"], item["git_blob_sha"])
        for item in candidates
    }
    require(len(manifest_index) == len(candidates),
            "duplicate repository/path/blob tuple in manifest candidates")

    batch_index = set()
    batch_repositories = set()
    for batch_ref in batches:
        batch_path = ROOT / batch_ref["path"]
        batch = load_json(batch_path)
        require(batch["repository_count"] == len(batch["repositories"]),
                f'{batch_path.name}: repository_count mismatch')
        for repository in batch["repositories"]:
            name = repository["repository"]
            require(name not in batch_repositories,
                    f"repository appears in multiple inventory batches: {name}")
            batch_repositories.add(name)
            require(name in set(repo_names), f"unknown repository in batch: {name}")
            for candidate in repository["candidate_files"]:
                blob = candidate["blob_sha"]
                require(SHA1_RE.fullmatch(blob) is not None,
                        f"{name}/{candidate['path']}: invalid Git blob SHA")
                key = (name, candidate["path"], blob)
                require(key not in batch_index,
                        f"duplicate candidate in inventory batches: {name}/{candidate['path']}")
                batch_index.add(key)

    require(batch_repositories == set(repo_names),
            "inventory batches do not cover the manifest repository set")
    require(batch_index == manifest_index,
            "inventory batch candidates differ from consolidated manifest")
    require(len(batch_index) == summary["candidate_path_entries"],
            "inventory candidate total differs from manifest summary")
    print(f"PASS G2 inventory: {len(repo_names)} repositories, {len(batch_index)} candidates, {len(batches)} batches")
    return len(batch_index)


def main() -> int:
    try:
        entry_schema = load_json(ENTRY_SCHEMA)
        review_schema = load_json(REVIEW_SCHEMA)
        Draft202012Validator.check_schema(entry_schema)
        Draft202012Validator.check_schema(review_schema)
    except (OSError, json.JSONDecodeError, ValueError, TypeError) as exc:
        print(f"ERROR: schema load/check failed: {exc}", file=sys.stderr)
        return 2

    format_checker = FormatChecker()
    review_validator = Draft202012Validator(review_schema, format_checker=format_checker)
    entry_validator = Draft202012Validator(entry_schema, format_checker=format_checker)
    failures = 0

    review_files = sorted(REGISTRY_DIR.glob(REVIEW_PATTERN))
    if not review_files:
        print(f"ERROR: no migration review batches found in {REGISTRY_DIR}", file=sys.stderr)
        return 2

    for path in review_files:
        try:
            document = load_json(path)
            errors = sorted(review_validator.iter_errors(document),
                            key=lambda error: list(map(str, error.absolute_path)))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"FAIL {path.relative_to(ROOT)}: {exc}")
            failures += 1
            continue
        if errors:
            failures += len(errors)
            for error in errors:
                location = ".".join(map(str, error.absolute_path)) or "<root>"
                print(f"FAIL {path.relative_to(ROOT)} [{location}]: {error.message}")
        else:
            print(f"PASS {path.relative_to(ROOT)}")

    record_dir = JOURNAL_DIR / "records"
    record_files = sorted(record_dir.rglob("*.json")) if record_dir.exists() else []
    for path in record_files:
        try:
            document = load_json(path)
            errors = sorted(entry_validator.iter_errors(document),
                            key=lambda error: list(map(str, error.absolute_path)))
        except (OSError, json.JSONDecodeError) as exc:
            print(f"FAIL {path.relative_to(ROOT)}: {exc}")
            failures += 1
            continue
        if errors:
            failures += len(errors)
            for error in errors:
                location = ".".join(map(str, error.absolute_path)) or "<root>"
                print(f"FAIL {path.relative_to(ROOT)} [{location}]: {error.message}")
        else:
            print(f"PASS {path.relative_to(ROOT)}")

    try:
        candidate_count = validate_inventory()
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"FAIL G2 inventory: {exc}", file=sys.stderr)
        failures += 1
        candidate_count = 0

    print(
        f"Validated 2 schema definition(s), {len(review_files)} review batch(es), "
        f"{len(record_files)} journal record(s), {candidate_count} inventory candidate(s); "
        f"{failures} error(s)."
    )
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
