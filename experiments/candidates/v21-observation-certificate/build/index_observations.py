"""Turn the recorded observations into the compact per-file index the runtime uses.

The raw recording stores one entry per test and comparison site, which repeats
the operand values for every test. The runtime only needs the opposite
question answered: for a changed comparison, which tests saw which operand
values. So the index is inverted: one line holds the distinct observed
signatures and, for each signature, the tests that observed it.

Long operand values are replaced by an opaque marker. The certificate then
refuses that site instead of comparing truncated values, so the proof stays
honest.
"""

from __future__ import annotations

import argparse
import json
import zlib
from pathlib import Path


MAX_TOKEN_LENGTH = 160


def truncate(token: str) -> str:
    if len(token) > MAX_TOKEN_LENGTH:
        return "o:long"
    return token


def iter_top_level(text_path: Path, chunk_size: int = 1 << 23):
    """Yield (key, value) pairs of a huge top-level JSON object."""

    decoder = json.JSONDecoder()
    with text_path.open("r", encoding="utf-8") as handle:
        buffer = handle.read(chunk_size)
        position = 0
        while position < len(buffer) and buffer[position] in " \n\r\t":
            position += 1
        if position >= len(buffer) or buffer[position] != "{":
            raise ValueError("expected a top-level object")
        position += 1
        while True:
            while position < len(buffer) and buffer[position] in " \n\r\t":
                position += 1
            if position >= len(buffer):
                more = handle.read(chunk_size)
                if not more:
                    return
                buffer += more
                continue
            if buffer[position] == "}":
                return
            if buffer[position] == ",":
                position += 1
                continue
            try:
                key, position = decoder.raw_decode(buffer, position)
            except json.JSONDecodeError:
                more = handle.read(chunk_size)
                if not more:
                    return
                buffer += more
                continue
            while position < len(buffer) and buffer[position] in " \n\r\t":
                position += 1
            if position >= len(buffer):
                more = handle.read(chunk_size)
                if not more:
                    return
                buffer += more
                continue
            if buffer[position] != ":":
                raise ValueError(f"expected ':' after key {key!r}")
            position += 1
            while True:
                try:
                    value, end = decoder.raw_decode(buffer, position)
                except json.JSONDecodeError:
                    more = handle.read(chunk_size)
                    if not more:
                        raise
                    buffer += more
                    continue
                position = end
                break
            yield key, value
            if position > chunk_size:
                buffer = buffer[position:]
                position = 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--observations", type=Path, required=True)
    parser.add_argument("--map", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    options = parser.parse_args()

    document = json.loads(zlib.decompress(options.map.read_bytes()))
    test_index = {test_id: index for index, test_id in enumerate(document["test_ids"])}

    per_file: dict[str, dict[str, dict[tuple, set]]] = {}
    unmatched = 0
    total_contexts = 0
    for context, payload in iter_top_level(options.observations):
        total_contexts += 1
        index = test_index.get(context)
        if index is None:
            unmatched += 1
            continue
        for path, lines in payload.items():
            target = per_file.setdefault(path, {})
            for line, record in lines.items():
                signatures = target.setdefault(line, {})
                for entry in record.get("cmp", []):
                    op_id, left, right, outcome = entry
                    signature = (op_id, truncate(left), truncate(right), bool(outcome))
                    signatures.setdefault(signature, set()).add(index)

    options.output_dir.mkdir(parents=True, exist_ok=True)
    index_map: dict[str, str] = {}
    for path, lines in per_file.items():
        name = path.replace("/", "__") + ".json.z"
        payload = {
            line: {
                "sigs": [list(signature) for signature in signatures],
                "tests": [sorted(tests) for tests in signatures.values()],
            }
            for line, signatures in sorted(lines.items())
        }
        target = options.output_dir / name
        target.write_bytes(zlib.compress(json.dumps(payload, separators=(",", ":")).encode(), 9))
        index_map[path] = f"observations/{name}"

    document["observations_index"] = dict(sorted(index_map.items()))
    options.map.write_bytes(zlib.compress(json.dumps(document, separators=(",", ":")).encode(), 9))
    print(
        f"indexed {total_contexts} contexts ({unmatched} unmatched), "
        f"{len(per_file)} files, {sum(len(lines) for lines in per_file.values())} lines"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
