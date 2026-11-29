"""E-P7-3: CPU cost of executing sqlglot tests inside the scoring box (sandbox measurement).

Question: what does 'execute candidate tests at decision time' cost in charged CPU, per commit,
before counting the tests' own runtime?  Measured on a private clone of sqlglot@eb11aec
(never the read-only /tmp/br/sq).  Every number is user+sys CPU of the child processes
(os.wait4 rusage), median of REPS repetitions.

Scenarios
  S1 python -c pass
  S2 python -c 'import sqlglot'
  S3 python -c 'import pytest'
  S4 python -m pytest <1 cheap test id>
  S5 python -m pytest <1 cheap whole file (tests/dialects/test_athena.py)>
  S6 python -m pytest <10 cheap ids from 3 files>
  S7 fork server: parent pre-imports pytest only; per 'commit' fork a child that puts a copy of
     the package first on sys.path and calls pytest.main(<1 cheap id>)   (child CPU only)
  S8 shutil.copytree(sqlglot/) into a temp dir (copy cost per commit), with __pycache__
  S9 S7 but the child imports a copy WITHOUT __pycache__ (forces compile of all imported modules)
  S10 fork child that imports the test module and runs one TestCase method with unittest (no pytest)
All pytest runs set PYTEST_DISABLE_PLUGIN_AUTOLOAD=1: the sandbox has ddtrace/anyio pytest plugins that are
not in the target lockfile; a first run without it (discarded) was dominated by ddtrace import time.

Usage: python3 e_p7_3_inbox_cpu_probe.py /tmp/p7/sqc > ../evidence/E-P7-3_inbox_cpu_probe.json
Sandbox only: x86_64, 2 vCPU, Python 3.14.8, pytest 9.2.0. NOT the target image (python:3.13-slim).
"""
import json, os, platform, shutil, statistics, subprocess, sys, tempfile, time

REPS = 5
CHEAP1 = "tests/dialects/test_athena.py::TestAthena::test_ctas"
CHEAPFILE = "tests/dialects/test_athena.py"
CHEAP10 = [
    "tests/dialects/test_athena.py::TestAthena::test_ctas",
    "tests/dialects/test_athena.py::TestAthena::test_create_table",
    "tests/dialects/test_athena.py::TestAthena::test_athena",
    "tests/dialects/test_duckdb.py::TestDuckDB::test_array",
    "tests/dialects/test_duckdb.py::TestDuckDB::test_cast",
    "tests/dialects/test_duckdb.py::TestDuckDB::test_isnan",
    "tests/test_expressions.py::TestExprs::test_depth",
    "tests/test_expressions.py::TestExprs::test_arg_key",
    "tests/test_expressions.py::TestExprs::test_identifier",
    "tests/test_expressions.py::TestExprs::test_is_int",
]
PYTEST = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider"]  # plugin autoload disabled via env (sandbox has ddtrace/anyio plugins the target lockfile lacks)


def run(cmd, cwd):
    t0 = time.perf_counter()
    p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "PYTEST_DISABLE_PLUGIN_AUTOLOAD": "1"})
    _, status, ru = os.wait4(p.pid, 0)
    return {"cpu_s": ru.ru_utime + ru.ru_stime, "wall_s": time.perf_counter() - t0,
            "exit": os.waitstatus_to_exitcode(status)}


def med(rows, key="cpu_s"):
    return round(statistics.median(r[key] for r in rows), 4)


def fork_child(pkg_root, test_ids, cwd):
    """Parent (this process) has imported pytest; child runs pytest.main against pkg_root."""
    import pytest  # noqa: F401  (pre-imported in parent; inherited by the child)
    t0 = time.perf_counter()
    pid = os.fork()
    if pid == 0:
        try:
            os.chdir(cwd)
            sys.path.insert(0, pkg_root)
            fd = os.open(os.devnull, os.O_WRONLY)
            os.dup2(fd, 1); os.dup2(fd, 2)
            rc = pytest.main(["-q", "-p", "no:cacheprovider", *test_ids])
            os._exit(int(rc))
        except BaseException:
            os._exit(99)
    _, status, ru = os.wait4(pid, 0)
    return {"cpu_s": ru.ru_utime + ru.ru_stime, "wall_s": time.perf_counter() - t0,
            "exit": os.waitstatus_to_exitcode(status)}


def fork_unittest(pkg_root, cwd, module, cls, meth):
    """Child imports the test module directly and runs one TestCase method with unittest (no pytest)."""
    t0 = time.perf_counter()
    pid = os.fork()
    if pid == 0:
        try:
            os.chdir(cwd)
            sys.path.insert(0, pkg_root); sys.path.insert(1, cwd)
            fd = os.open(os.devnull, os.O_WRONLY)
            os.dup2(fd, 1); os.dup2(fd, 2)
            import importlib, unittest
            mod = importlib.import_module(module)
            r = unittest.TextTestRunner(stream=open(os.devnull, "w")).run(getattr(mod, cls)(meth))
            os._exit(0 if r.wasSuccessful() else 1)
        except BaseException:
            os._exit(99)
    _, status, ru = os.wait4(pid, 0)
    return {"cpu_s": ru.ru_utime + ru.ru_stime, "wall_s": time.perf_counter() - t0,
            "exit": os.waitstatus_to_exitcode(status)}


def main(sq):
    os.environ["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
    sys.dont_write_bytecode = True
    # warm the source tree's own __pycache__ once (as a build step would with compileall)
    subprocess.run([sys.executable, "-m", "compileall", "-q", "sqlglot", "tests"], cwd=sq, check=True,
                   stdout=subprocess.DEVNULL)
    res = {}
    res["S1_python_pass"] = [run([sys.executable, "-c", "pass"], sq) for _ in range(REPS)]
    res["S2_import_sqlglot"] = [run([sys.executable, "-c", "import sqlglot"], sq) for _ in range(REPS)]
    res["S3_import_pytest"] = [run([sys.executable, "-c", "import pytest"], sq) for _ in range(REPS)]
    res["S4_pytest_1_cheap_id"] = [run(PYTEST + [CHEAP1], sq) for _ in range(REPS)]
    res["S5_pytest_1_cheap_file"] = [run(PYTEST + [CHEAPFILE], sq) for _ in range(REPS)]
    res["S6_pytest_10_cheap_ids_3_files"] = [run(PYTEST + CHEAP10, sq) for _ in range(REPS)]

    tmp = tempfile.mkdtemp(prefix="p7cpu_")
    copy_rows, fork_rows, fork_nocache_rows, ut_rows = [], [], [], []
    for i in range(REPS):
        dst = os.path.join(tmp, f"c{i}")
        os.makedirs(dst)
        r0 = os.times()
        shutil.copytree(os.path.join(sq, "sqlglot"), os.path.join(dst, "sqlglot"))
        r1 = os.times()
        copy_rows.append({"cpu_s": (r1.user - r0.user) + (r1.system - r0.system)})
        fork_rows.append(fork_child(dst, [CHEAP1], sq))
        dst2 = os.path.join(tmp, f"n{i}")
        os.makedirs(dst2)
        shutil.copytree(os.path.join(sq, "sqlglot"), os.path.join(dst2, "sqlglot"),
                        ignore=shutil.ignore_patterns("__pycache__"))
        fork_nocache_rows.append(fork_child(dst2, [CHEAP1], sq))
        ut_rows.append(fork_unittest(dst, sq, "tests.dialects.test_athena", "TestAthena", "test_ctas"))
    res["S7_fork_child_1_cheap_id_pycache"] = fork_rows
    res["S8_copytree_sqlglot_pkg"] = copy_rows
    res["S9_fork_child_1_cheap_id_no_pycache"] = fork_nocache_rows
    res["S10_fork_child_unittest_direct_1_cheap_id"] = ut_rows
    size = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(os.path.join(tmp, "c0")) for f in fs)
    shutil.rmtree(tmp)

    out = {
        "env": {"python": platform.python_version(), "machine": platform.machine(), "cpus": os.cpu_count(),
                "note": "sandbox; target is python:3.13-slim linux/amd64, 2 cores - re-measure there (Phase 2)"},
        "reps": REPS,
        "copied_pkg_bytes_with_pycache": size,
        "median_cpu_s": {k: med(v) for k, v in res.items()},
        "median_wall_s": {k: med(v, "wall_s") for k, v in res.items() if "wall_s" in v[0]},
        "exit_codes": {k: sorted({r.get("exit") for r in v}) for k, v in res.items()},
        "raw": res,
    }
    json.dump(out, sys.stdout, indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
