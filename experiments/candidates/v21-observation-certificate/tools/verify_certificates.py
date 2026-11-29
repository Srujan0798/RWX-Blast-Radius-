"""Verify a certificate against the real test suite.

A certificate claims that a change cannot change any test's outcome. The
claim is checked outside the product: the pinned checkout is copied, the
commit patch is applied, and the real pytest suite runs against the patched
source. A certificate is only allowed to stand when the patched suite is
green apart from known environment-only failures.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path


KNOWN_ENVIRONMENT_FAILURE = "tests/dialects/test_dialect.py::TestDialect::test_lazy_load"
PYTEST_COMMAND = ("python3", "-m", "pytest", "-q", "--disable-warnings")


def _last_nonempty_line(*streams: str) -> str:
    for stream in streams:
        lines = [line.strip() for line in stream.splitlines() if line.strip()]
        if lines:
            return lines[-1]
    return ""


def _failure_ids(output: str, prefix: str) -> list[str]:
    test_ids: list[str] = []
    marker = f"{prefix} "
    for line in output.splitlines():
        stripped = line.strip()
        if not stripped.startswith(marker):
            continue
        test_id = stripped[len(marker) :].split(" - ", 1)[0].strip()
        if test_id and test_id not in test_ids:
            test_ids.append(test_id)
    return test_ids


def _base_result(commit: str, patch: Path, target: Path) -> dict:
    return {
        "commit": commit,
        "patch": str(patch),
        "worktree": str(target),
        "command": list(PYTEST_COMMAND),
        "exit_code": None,
        "status": "INVALID",
        "valid_suite_run": False,
        "summary_line": "",
        "failed_test_ids": [],
        "error_test_ids": [],
        "environment_failure_test_ids": [],
        "product_failure_test_ids": [],
        "known_environment_failure_observed": False,
        "green_apart_from_known_environment_failure": False,
        "invalid_reason": None,
        "stdout": "",
        "stderr": "",
        "duration_seconds": None,
        "started_at": None,
        "finished_at": None,
    }


def verify(
    commit: str,
    patch: Path,
    source_root: Path,
    workdir: Path,
    timeout_seconds: int,
) -> dict:
    target = workdir / commit
    result = _base_result(commit, patch, target)
    started = datetime.now(timezone.utc)
    started_monotonic = time.monotonic()
    result["started_at"] = started.isoformat()

    try:
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(
            source_root,
            target,
            symlinks=True,
            ignore=shutil.ignore_patterns(".pytest_cache", "__pycache__", "*.pyc"),
        )
        apply_result = subprocess.run(
            ["git", "apply", "--whitespace=nowarn", str(patch)],
            cwd=target,
            check=False,
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
        )
    except subprocess.TimeoutExpired as error:
        result["invalid_reason"] = f"patch application timed out after {timeout_seconds}s"
        result["stderr"] = str(error)
        result["exit_code"] = 124
        result["duration_seconds"] = round(time.monotonic() - started_monotonic, 3)
        result["finished_at"] = datetime.now(timezone.utc).isoformat()
        return result
    except OSError as error:
        result["invalid_reason"] = f"checkout or patch application error: {error}"
        result["stderr"] = str(error)
        result["duration_seconds"] = round(time.monotonic() - started_monotonic, 3)
        result["finished_at"] = datetime.now(timezone.utc).isoformat()
        return result

    if apply_result.returncode != 0:
        result["invalid_reason"] = "git apply failed"
        result["exit_code"] = apply_result.returncode
        result["stdout"] = apply_result.stdout
        result["stderr"] = apply_result.stderr
        result["duration_seconds"] = round(time.monotonic() - started_monotonic, 3)
        result["finished_at"] = datetime.now(timezone.utc).isoformat()
        return result

    environment = dict(os.environ)
    environment["SKIP_INTEGRATION"] = "0"
    environment.pop("PYTEST_ADDOPTS", None)

    try:
        pytest_result = subprocess.run(
            list(PYTEST_COMMAND),
            cwd=target,
            check=False,
            capture_output=True,
            text=True,
            env=environment,
            timeout=timeout_seconds,
        )
    except subprocess.TimeoutExpired as error:
        stdout = error.stdout.decode(errors="replace") if isinstance(error.stdout, bytes) else error.stdout or ""
        stderr = error.stderr.decode(errors="replace") if isinstance(error.stderr, bytes) else error.stderr or ""
        result["exit_code"] = 124
        result["status"] = "INVALID"
        result["invalid_reason"] = f"pytest timed out after {timeout_seconds}s"
        result["stdout"] = stdout
        result["stderr"] = stderr
        result["summary_line"] = _last_nonempty_line(stdout, stderr)
        result["duration_seconds"] = round(time.monotonic() - started_monotonic, 3)
        result["finished_at"] = datetime.now(timezone.utc).isoformat()
        return result

    output = "\n".join(part for part in (pytest_result.stdout, pytest_result.stderr) if part)
    failed_test_ids = _failure_ids(output, "FAILED")
    error_test_ids = _failure_ids(output, "ERROR")
    environment_failure_test_ids: list[str] = []
    if (
        KNOWN_ENVIRONMENT_FAILURE in failed_test_ids
        and "No such file or directory: 'python'" in output
    ):
        environment_failure_test_ids.append(KNOWN_ENVIRONMENT_FAILURE)

    non_environment_test_ids = [
        test_id
        for test_id in [*failed_test_ids, *error_test_ids]
        if test_id not in environment_failure_test_ids
    ]
    exit_code = pytest_result.returncode
    invalid_reason = None
    if exit_code in {137, -9}:
        invalid_reason = "suite was killed by SIGKILL (exit 137 / OOM)"
    elif exit_code not in {0, 1}:
        invalid_reason = f"pytest exited unexpectedly with code {exit_code}"

    product_green = not non_environment_test_ids
    green_apart_from_known_environment_failure = (
        exit_code in {0, 1}
        and product_green
        and (exit_code == 0 or bool(environment_failure_test_ids))
    )
    if invalid_reason:
        status = "INVALID"
    elif exit_code == 0:
        status = "PASS"
    elif green_apart_from_known_environment_failure:
        status = "PASS_WITH_ENVIRONMENT_FAILURE"
    else:
        status = "FAIL"

    result.update(
        {
            "exit_code": exit_code,
            "status": status,
            "valid_suite_run": invalid_reason is None,
            "summary_line": _last_nonempty_line(pytest_result.stdout, pytest_result.stderr),
            "failed_test_ids": failed_test_ids,
            "error_test_ids": error_test_ids,
            "environment_failure_test_ids": environment_failure_test_ids,
            "product_failure_test_ids": non_environment_test_ids,
            "known_environment_failure_observed": bool(environment_failure_test_ids),
            "green_apart_from_known_environment_failure": (
                green_apart_from_known_environment_failure
            ),
            "invalid_reason": invalid_reason,
            "stdout": pytest_result.stdout,
            "stderr": pytest_result.stderr,
            "duration_seconds": round(time.monotonic() - started_monotonic, 3),
            "finished_at": datetime.now(timezone.utc).isoformat(),
        }
    )
    return result


def _markdown(results: list[dict], metadata: dict) -> str:
    lines = [
        "# Real sqlglot Suite Verification",
        "",
        f"- Generated: {metadata['generated_at']}",
        f"- Pinned checkout: `{metadata['source_root']}`",
        f"- Command: `{metadata['command']}`",
        f"- Per-suite timeout: {metadata['timeout_seconds']} seconds",
        f"- Parallel jobs: {metadata['jobs']}",
        "- Known environment failure: "
        f"`{KNOWN_ENVIRONMENT_FAILURE}` fails because this environment has no "
        "`python` executable.",
        "",
        "| Commit | Exit code | Status | Summary | Failed test IDs | Green apart from known environment failure |",
        "| --- | ---: | --- | --- | --- | --- |",
    ]
    for item in results:
        summary = item["summary_line"].replace("|", "\\|")
        failed_ids = ", ".join(item["failed_test_ids"]) or "none"
        green = item["green_apart_from_known_environment_failure"]
        green_text = "yes" if green else "no"
        lines.append(
            f"| {item['commit']} | {item['exit_code']} | {item['status']} | "
            f"{summary} | {failed_ids} | {green_text} |"
        )
    lines.extend(
        [
            "",
            "The known `test_lazy_load` failure is classified as environmental, not "
            "as a product failure. Any other failed or errored test is a product failure.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--sample", type=Path, required=True)
    parser.add_argument("--commits", nargs="+", required=True)
    parser.add_argument("--workdir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--markdown-output", type=Path)
    parser.add_argument("--jobs", type=int, default=3)
    parser.add_argument("--timeout", type=int, default=1800)
    options = parser.parse_args()

    if options.jobs < 1 or options.jobs > 3:
        parser.error("--jobs must be between 1 and 3")
    if options.timeout < 1:
        parser.error("--timeout must be positive")

    options.workdir.mkdir(parents=True, exist_ok=True)
    options.output.parent.mkdir(parents=True, exist_ok=True)
    markdown_output = options.markdown_output or options.output.with_suffix(".md")
    markdown_output.parent.mkdir(parents=True, exist_ok=True)
    sample = options.sample.resolve()
    source_root = options.source_root.resolve()
    workdir = options.workdir.resolve()

    with ThreadPoolExecutor(max_workers=options.jobs) as pool:
        results = list(
            pool.map(
                lambda commit: verify(
                    commit,
                    sample / "commits" / f"{commit}.patch",
                    source_root,
                    workdir,
                    options.timeout,
                ),
                options.commits,
            )
        )

    metadata = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "source_root": str(source_root),
        "sample": str(sample),
        "workdir": str(workdir),
        "command": list(PYTEST_COMMAND),
        "timeout_seconds": options.timeout,
        "jobs": options.jobs,
        "known_environment_failure": KNOWN_ENVIRONMENT_FAILURE,
        "known_environment_failure_reason": (
            "The test invokes the unavailable `python` executable; only `python3` exists."
        ),
    }
    payload = {"metadata": metadata, "results": results}
    options.output.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    markdown_output.write_text(_markdown(results, metadata), encoding="utf-8")

    for item in results:
        print(f"{item['commit']:>6} rc={item['exit_code']} status={item['status']} {item['summary_line']}")
        for test_id in item["failed_test_ids"]:
            print(f"         FAILED {test_id}")
        for test_id in item["error_test_ids"]:
            print(f"         ERROR {test_id}")
        if item["invalid_reason"]:
            print(f"         INVALID: {item['invalid_reason']}")

    all_green = all(
        item["valid_suite_run"]
        and item["green_apart_from_known_environment_failure"]
        for item in results
    )
    return 0 if all_green else 1


if __name__ == "__main__":
    raise SystemExit(main())
