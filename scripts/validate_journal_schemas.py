#!/usr/bin/env python3
"""Validate KAI Developer Journal schemas and migration review batches."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_DIR = ROOT / "docs/development-journal/schemas"
ENTRY_SCHEMA = SCHEMA_DIR / "journal-entry.schema.json"
REVIEW_SCHEMA = SCHEMA_DIR / "migration-review.schema.json"
BATCH_DIR = ROOT / "docs/development-journal/registry"
PATTERN = "review-batch-*.json"


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> int:
    try:
        entry_schema = load_json(ENTRY_SCHEMA)
        review_schema = load_json(REVIEW_SCHEMA)
        Draft202012Validator.check_schema(entry_schema)
        Draft202012Validator.check_schema(review_schema)
    except (OSError, json.JSONDecodeError, Exception) as exc:
        print(f"ERROR: schema load/validation failed: {exc}", file=sys.stderr)
        return 2

    validator = Draft202012Validator(review_schema, format_checker=FormatChecker())
    files = sorted(BATCH_DIR.glob(PATTERN))
    if not files:
        print(f"ERROR: no migration review batches found in {BATCH_DIR}", file=sys.stderr)
        return 2

    failures = 0
    for path in files:
        try:
            document = load_json(path)
        except (OSError, json.JSONDecodeError) as exc:
            print(f"FAIL {path.relative_to(ROOT)}: {exc}")
            failures += 1
            continue
        errors = sorted(validator.iter_errors(document), key=lambda error: list(map(str, error.path)))
        if errors:
            failures += len(errors)
            for error in errors:
                location = ".".join(map(str, error.absolute_path)) or "<root>"
                print(f"FAIL {path.relative_to(ROOT)} [{location}]: {error.message}")
        else:
            print(f"PASS {path.relative_to(ROOT)}")
    print(f"Validated 2 schema definition(s) and {len(files)} review batch file(s); {failures} error(s).")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
