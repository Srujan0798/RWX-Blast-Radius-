"""Merge recorded per-test observations into the coverage map.

The observations are kept in one compressed file per source file so that the
runtime only pays for the files a change actually touches, and the map itself
only carries the index that points at them.
"""

from __future__ import annotations

import argparse
import json
import zlib
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--map", type=Path, required=True)
    parser.add_argument("--observations", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    options = parser.parse_args()

    document = json.loads(zlib.decompress(options.map.read_bytes()))
    observations = json.loads(options.observations.read_text())
    test_index = {test_id: index for index, test_id in enumerate(document["test_ids"])}

    per_file: dict[str, dict[str, dict[str, dict]]] = {}
    unmatched = 0
    for context, files in observations.items():
        index = test_index.get(context)
        if index is None:
            unmatched += 1
            continue
        for path, lines in files.items():
            target = per_file.setdefault(path, {})
            for line, payload in lines.items():
                target.setdefault(line, {})[str(index)] = payload

    output_dir = options.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    index: dict[str, str] = {}
    for path, lines in per_file.items():
        name = path.replace("/", "__") + ".json.z"
        target = output_dir / name
        target.write_bytes(zlib.compress(json.dumps(lines, separators=(",", ":")).encode(), 9))
        index[path] = f"observations/{name}"

    document["observations_index"] = dict(sorted(index.items()))
    options.map.write_bytes(zlib.compress(json.dumps(document, separators=(",", ":")).encode(), 9))
    print(
        f"merged {len(per_file)} files, {sum(len(lines) for lines in per_file.values())} lines, "
        f"{unmatched} unmatched contexts"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
