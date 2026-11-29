#!/usr/bin/env python3
"""Independent score verifier for RWX Blast Radius.

Recomputes a run's score from an output JSONL, tests.json and answers.json.
This file deliberately does NOT import, exec or call score.py; it reimplements
the rules in SCORING.md from scratch so it can be used as a cross-check.

Usage:
  python3 verify_score.py <tests.json> <answers.json> <output.jsonl> \
      [--cpu-seconds SECONDS | --cpu-microseconds US] [--report]

Without --cpu-* the emitted JSON object has exactly the same keys and values as
one element of `score.py --batch` results, so the two can be compared directly.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

WORKER_COST_MILLISECONDS = 2_000
MISS_PENALTY_MILLISECONDS = 300_000
MAXIMUM_WORKERS = 8

MICROSECONDS_PER_MILLISECOND = 1_000
MICROSECONDS_PER_SECOND = 1_000_000
HALF_TENTH_MICROSECONDS = 50_000
MICROSECONDS_PER_TENTH = 100_000

LONGEST_EXACT_INTEGER_LITERAL = 4_300


class NotJson(Exception):
    pass


def _reject_constant(constant_name: str) -> Any:
    raise NotJson(constant_name)


def _parse_integer_literal(literal: str) -> int | float:
    if len(literal) > LONGEST_EXACT_INTEGER_LITERAL:
        return float(literal)
    return int(literal)


def parse_json_line(line: str) -> Any:
    try:
        return json.loads(
            line,
            parse_constant=_reject_constant,
            parse_int=_parse_integer_literal,
        )
    except (ValueError, RecursionError) as error:
        raise NotJson(str(error)) from error


def split_lines(text: str) -> list[str]:
    if text == "":
        return []
    pieces = text.split("\n")
    if text.endswith("\n"):
        pieces.pop()
    return pieces


def whole_number(value: Any) -> int | None:
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, float) and value.is_integer():
        return int(value)
    return None


def duration_milliseconds(seconds: float) -> int:
    return math.floor(seconds * 1_000 + 0.5)


def rejection(code: str, line_number: int | None) -> dict:
    return {"ok": False, "code": code, "line": line_number}


def has_line_shape(value: Any) -> bool:
    return (
        isinstance(value, dict)
        and set(value.keys()) == {"commit", "workers"}
        and isinstance(value["commit"], str)
        and isinstance(value["workers"], list)
    )


def read_workers(value: dict) -> list[list[int]] | None:
    workers: list[list[int]] = []
    for worker_value in value["workers"]:
        if not isinstance(worker_value, list):
            return None
        worker: list[int] = []
        for item in worker_value:
            test_number = whole_number(item)
            if test_number is None:
                return None
            worker.append(test_number)
        workers.append(worker)
    return workers


def evaluate(stdout: bytes, tests: list[dict], answers: dict) -> dict:
    """Validate and evaluate one run, naming missed commits."""
    try:
        text = stdout.decode("utf-8")
    except UnicodeDecodeError:
        return rejection("not_utf8", None)

    duration_by_number = {
        test["number"]: duration_milliseconds(test["seconds"]) for test in tests
    }
    seen_commits: set[str] = set()
    missed_commits: list[str] = []
    simulated_milliseconds = 0

    for line_number, line in enumerate(split_lines(text), start=1):
        try:
            value = parse_json_line(line)
        except NotJson:
            return rejection("not_json", line_number)

        if not has_line_shape(value):
            return rejection("wrong_shape", line_number)

        commit = value["commit"]
        if commit not in answers:
            return rejection("unknown_commit", line_number)
        if commit in seen_commits:
            return rejection("repeated_commit", line_number)
        seen_commits.add(commit)

        workers = read_workers(value)
        if workers is None:
            return rejection("wrong_shape", line_number)

        selected = [number for worker in workers for number in worker]
        if any(number not in duration_by_number for number in selected):
            return rejection("unknown_test", line_number)

        distinct = set(selected)
        if len(distinct) != len(selected):
            return rejection("repeated_test", line_number)

        occupied = [worker for worker in workers if worker]
        if len(occupied) > MAXIMUM_WORKERS:
            return rejection("too_many_workers", line_number)

        if occupied:
            largest_load = max(
                sum(duration_by_number[number] for number in worker)
                for worker in occupied
            )
            simulated_milliseconds += (
                largest_load + WORKER_COST_MILLISECONDS * len(occupied)
            )

        if any(
            failing not in distinct for failing in answers[commit]["failing"]
        ):
            missed_commits.append(commit)

    if any(commit not in seen_commits for commit in answers):
        return rejection("missing_commit", None)

    simulated_milliseconds += MISS_PENALTY_MILLISECONDS * len(missed_commits)
    return {
        "ok": True,
        "simulated_milliseconds": simulated_milliseconds,
        "missed_commits": sorted(missed_commits),
    }


def score(stdout: bytes, tests: list[dict], answers: dict) -> dict:
    result = evaluate(stdout, tests, answers)
    if not result["ok"]:
        return result
    return {
        "ok": True,
        "simulated_milliseconds": result["simulated_milliseconds"],
        "misses": len(result["missed_commits"]),
    }


def total_microseconds(simulated_milliseconds: int, cpu_microseconds: int) -> int:
    return simulated_milliseconds * MICROSECONDS_PER_MILLISECOND + cpu_microseconds


def rounded_score_seconds(microseconds: int) -> float:
    return (microseconds + HALF_TENTH_MICROSECONDS) // MICROSECONDS_PER_TENTH / 10


def format_milliseconds(milliseconds: int) -> str:
    return f"{milliseconds // 1_000}.{milliseconds % 1_000:03d}"


def format_microseconds(microseconds: int) -> str:
    return (
        f"{microseconds // MICROSECONDS_PER_SECOND}."
        f"{microseconds % MICROSECONDS_PER_SECOND:06d}"
    )


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("tests", type=Path, help="tests.json (contains a 'tests' key)")
    parser.add_argument("answers", type=Path, help="answers.json (contains a 'commits' key)")
    parser.add_argument(
        "output", type=Path, help="saved stdout of the candidate run ('-' reads stdin)"
    )
    cpu_group = parser.add_mutually_exclusive_group()
    cpu_group.add_argument("--cpu-seconds", type=float)
    cpu_group.add_argument("--cpu-microseconds", type=int)
    parser.add_argument(
        "--report", action="store_true", help="print a score.py-style human report"
    )
    args = parser.parse_args(argv)

    tests = json.loads(args.tests.read_text("utf-8"))["tests"]
    answers = json.loads(args.answers.read_text("utf-8"))["commits"]
    stdout = (
        sys.stdin.buffer.read() if str(args.output) == "-" else args.output.read_bytes()
    )
    result = score(stdout, tests, answers)

    if args.cpu_seconds is not None:
        cpu_microseconds = round(args.cpu_seconds * MICROSECONDS_PER_SECOND)
    elif args.cpu_microseconds is not None:
        cpu_microseconds = args.cpu_microseconds
    else:
        cpu_microseconds = None

    if result["ok"] and cpu_microseconds is not None:
        total = total_microseconds(result["simulated_milliseconds"], cpu_microseconds)
        result["cpu_microseconds"] = cpu_microseconds
        result["total_microseconds"] = total
        result["score_seconds"] = rounded_score_seconds(total)

    if args.report:
        if not result["ok"]:
            where = "" if result["line"] is None else f" on line {result['line']}"
            print(f"Rejected: {result['code']}{where}")
            return 1
        simulated = result["simulated_milliseconds"]
        print(f"Simulated: {format_milliseconds(simulated)} s")
        print(
            f"Misses:    {result['misses']} "
            f"({format_milliseconds(MISS_PENALTY_MILLISECONDS * result['misses'])} s "
            "of the simulated time)"
        )
        if cpu_microseconds is None:
            print("CPU:       not included (no --cpu-seconds / --cpu-microseconds)")
        else:
            print(f"CPU:       {format_microseconds(result['cpu_microseconds'])} s")
            print(f"Total:     {format_microseconds(result['total_microseconds'])} s")
            print(f"Score:     {result['score_seconds']:.1f} s (middle-of-3 rounding rule)")
        return 0

    print(json.dumps(result, sort_keys=True))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
