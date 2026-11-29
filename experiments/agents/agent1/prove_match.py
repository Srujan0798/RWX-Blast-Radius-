#!/usr/bin/env python3
"""Cross-check verify_score.py against score.py --batch.

Neither module is imported: score.py is driven as a subprocess through its
--batch JSON interface, and verify_score.py is driven as a subprocess too.
"""

from __future__ import annotations

import base64
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TESTS = ROOT / "evaluation/sample/tests.json"
ANSWERS = ROOT / "evaluation/sample/answers.json"
VERIFIER = ROOT / "experiments/agents/agent1/verify_score.py"

FILES = [
    "experiments/OUTPUT.v19.jsonl",
    "/tmp/oracle-floor3.jsonl",
    "experiments/agents/agent1/malformed.jsonl",
    "experiments/agents/agent1/malformed_not_json.jsonl",
    "experiments/agents/agent1/malformed_wrong_shape.jsonl",
    "experiments/agents/agent1/malformed_miss.jsonl",
    "experiments/runtime/harness-v19-union-map/output.seed1.jsonl",
    "experiments/runtime/harness-v19-union-map/output.seed31337.jsonl",
    "experiments/runtime/harness-v19-union-map/output.seed90210.jsonl",
    "experiments/runtime/p12/rwx-v19-union-map.jsonl",
    "experiments/runtime/p12/blast-radius-v20.jsonl",
    "experiments/runtime/p12/rwx-final-root.jsonl",
]


def batch(tests: list, answers: dict, outputs: list[bytes]) -> list[dict]:
    request = {
        "tests": tests,
        "answers": answers,
        "outputs": [base64.b64encode(data).decode() for data in outputs],
    }
    process = subprocess.run(
        [sys.executable, str(ROOT / "score.py"), "--batch"],
        input=json.dumps(request),
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(process.stdout)


def verify(data: bytes) -> dict:
    process = subprocess.run(
        [sys.executable, str(VERIFIER), str(TESTS), str(ANSWERS), "-"],
        input=data,
        capture_output=True,
    )
    return json.loads(process.stdout)


def main() -> int:
    tests = json.loads(TESTS.read_text())["tests"]
    answers = json.loads(ANSWERS.read_text())["commits"]
    fixtures: list[tuple[str, bytes]] = []
    for name in FILES:
        path = Path(name)
        fixtures.append((name, path.read_bytes()))

    oracle_lines = [
        json.loads(line) for line in Path("/tmp/oracle-floor3.jsonl").read_text().splitlines()
    ]

    def rendered(lines: list[dict]) -> bytes:
        return ("\n".join(json.dumps(line, separators=(",", ":")) for line in lines) + "\n").encode()

    def changed(commit: str, workers: list) -> bytes:
        return rendered(
            [dict(line, workers=workers) if line["commit"] == commit else line for line in oracle_lines]
        )

    fixtures.extend(
        [
            ("edge:empty stdout", b""),
            ("edge:BOM", b"\xef\xbb\xbf" + rendered(oracle_lines)),
            ("edge:not utf8", b"\xff\xfe"),
            ("edge:float 1377.0", changed("2vdj", [[1377.0]])),
            ("edge:bool true", changed("2vdj", [[True]])),
            ("edge:9 workers", changed("2vdj", [[1377]] + [[n] for n in range(1, 9)])),
            ("edge:duplicate test", changed("2vdj", [[1377], [1377]])),
            ("edge:unknown test", changed("2vdj", [[999999]])),
            ("edge:Infinity", rendered(oracle_lines).replace(b"[[1377]]", b"[[Infinity]]")),
            ("edge:extra key", rendered(oracle_lines).replace(b'{"commit":"2haz","workers":[]}', b'{"commit":"2haz","workers":[],"x":1}')),
            ("edge:no final newline", rendered(oracle_lines).rstrip(b"\n")),
            ("edge:missing commit", rendered([line for line in oracle_lines if line["commit"] != "2haz"])),
        ]
    )

    expected = batch(tests, answers, [data for _, data in fixtures])
    failures = 0
    print(f"{'fixture':75s} {'score.py --batch':56s} {'verify_score.py':56s} match")
    for (name, data), want in zip(fixtures, expected):
        got = verify(data)
        left, right = json.dumps(want, sort_keys=True), json.dumps(got, sort_keys=True)
        ok = left == right
        failures += not ok
        print(f"{name:75s} {left:56s} {right:56s} {ok}")
    print(f"{len(fixtures)} fixtures, {failures} mismatches")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
