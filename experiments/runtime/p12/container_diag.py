#!/usr/bin/env python3
"""Container-exact selection diagnostic.

Runs inside the competition image so it sees the real /data inputs, the real
/app/maps map and the real /app/sqlglot source. It never reads answers.json.
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, "/app")

from src.changeset import build_all_changesets
from src.coverage_selector import CoverageSelector
from src.input_validator import InputValidator
from src.patch_parser import parse_all_patches


def main() -> int:
    map_path = Path("/app/maps/maps.json.z")
    print("map sha256:", hashlib.sha256(map_path.read_bytes()).hexdigest())
    tests_path = Path("/data/tests.json")
    print("tests sha256:", hashlib.sha256(tests_path.read_bytes()).hexdigest())
    print("source_root exists:", Path("/app/sqlglot").is_dir())

    validator = InputValidator()
    result = validator.validate_all()
    print("validation:", result.success, result.errors, result.warnings)
    print("tests:", len(validator.tests))

    selector = CoverageSelector(validator.tests, map_path)
    print("unmapped_numbers:", len(selector.unmapped_numbers))
    print("source_root:", selector.source_root)

    patches = parse_all_patches(Path("/data/commits"))
    changesets = build_all_changesets(patches)

    rows = []
    for commit_id in sorted(changesets):
        cs = changesets[commit_id]
        decision = selector.select_tests(cs)
        rows.append(
            {
                "commit": commit_id,
                "status": decision.analysis_status,
                "selected": len(decision.selected_test_numbers),
                "paths": list(cs.get_all_changed_paths()),
                "added": {k: list(v) for k, v in cs.added_lines.items()},
                "removed": {k: list(v) for k, v in cs.removed_lines.items()},
            }
        )
    print(json.dumps(rows, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
