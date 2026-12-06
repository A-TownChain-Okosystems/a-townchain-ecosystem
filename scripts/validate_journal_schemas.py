#!/usr/bin/env python3
"""Validate KAI Developer Journal migration review batches against their JSON Schema."""
from __future__ import annotations

import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "docs/development-journal/schemas/migration-review.schema.json"
BATCH_DIR = ROOT / "docs/development-journal/registry"
PATTERN = "review-batch-*.json"


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    files = sorted(BATCH_DIR.glob(PATTERN))
    if not files:
        print(f"ERROR: no migration review batches found in {BATCH_DIR}", file=sys.stderr)
        return 2

    failures = 0
    for path in files:
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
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
    print(f"Validated {len(files)} batch file(s); {failures} error(s).")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
