#!/usr/bin/env python3
"""Generate the committed pinned-source relation map.

The relation map records, for the pinned sqlglot commit, two static relations
that the selector uses to scope a class-level change:

* ``attribute_readers`` - the source lines where an upper-case class constant
  is read at run time.
* ``class_construction_sites`` - the source lines where a class is
  instantiated.

Both are derived from the pinned source tree alone: they contain no patch
identifiers, no edit kinds and no test outcomes.  Committing them keeps the
run-time cost of the selector at zero, as the brief allows ("A committed
pinned-source map avoids paying test-generation time on every clean build").

Usage:
    python3 build/generate_source_relations.py --source-root <sqlglot> --output maps/source_relations.json.z
"""

from __future__ import annotations

import argparse
import json
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.attribute_readers import build_source_relations  # noqa: E402

SOURCE_COMMIT = "eb11aec4be8cb2122afe713a4816662c3f0fb2fa"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=ROOT / "maps" / "source_relations.json.z")
    args = parser.parse_args()

    readers, sites = build_source_relations(args.source_root)
    document = {
        "source_commit": SOURCE_COMMIT,
        "attribute_readers": readers,
        "class_construction_sites": {name: sorted(value) for name, value in sites.items()},
    }
    payload = json.dumps(document, separators=(",", ":"), sort_keys=True).encode()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(zlib.compress(payload, 9))
    print(
        f"wrote {args.output} "
        f"({args.output.stat().st_size} bytes compressed, {len(payload)} bytes raw, "
        f"{len(readers)} attribute names, {len(sites)} class names)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
