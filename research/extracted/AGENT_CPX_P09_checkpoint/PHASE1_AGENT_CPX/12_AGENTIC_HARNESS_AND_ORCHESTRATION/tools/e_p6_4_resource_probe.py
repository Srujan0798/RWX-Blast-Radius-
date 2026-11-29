"""E-P6-4 — development-time resource probe (sandbox, x86_64 Linux, 2 vCPU).

Measures two quantities that bound safe agent concurrency on a development machine:

 (a) git worktree cost: wall time and disk for creating N isolated worktrees of the pinned
     sqlglot checkout (eb11aec), the isolation primitive used by Claude Code `isolation: worktree`,
     Hermes Kanban `worktree` workspaces and Grok's fast-worktree crate.
 (b) peak RSS, wall and CPU of ONE full sqlglot pytest run (the heaviest routine loop an
     execution agent triggers), run serially and as 2 concurrent runs on the 2 vCPUs.

Source repo is cloned locally to WORK first so the pinned checkout /tmp/br/sq is never modified.
Nothing from the competition kit is executed. Python stdlib only (+ pytest already present).\nv2 (12:31Z): -x removed after v1 stopped early on a failing test; full suite, failures listed.
Usage: python3 e_p6_4_resource_probe.py /tmp/br/sq /tmp/p6/res > ../evidence/E-P6-4_resource_probe.json
"""
import json, os, platform, resource, shutil, subprocess, sys, time

SRC, WORK = sys.argv[1], sys.argv[2]
shutil.rmtree(WORK, ignore_errors=True); os.makedirs(WORK)
base = os.path.join(WORK, "base")
subprocess.run(["git", "clone", "-q", "--no-hardlinks", SRC, base], check=True)
subprocess.run(["git", "-C", base, "checkout", "-q", "eb11aec4b"], check=True)

def du(p):
    return int(subprocess.check_output(["du", "-sb", p]).split()[0])

out = {"experiment": "E-P6-4", "host": {"machine": platform.machine(), "system": platform.system(),
       "cpus": os.cpu_count(), "python": platform.python_version()},
       "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
out["base_checkout_bytes"] = du(base)
out["base_git_dir_bytes"] = du(os.path.join(base, ".git"))

wts = []
for i in range(1, 5):
    p = os.path.join(WORK, f"wt{i}")
    t = time.perf_counter()
    subprocess.run(["git", "-C", base, "worktree", "add", "-q", "-b", f"agent-{i}", p, "eb11aec4b"], check=True)
    dt = time.perf_counter() - t
    wts.append({"n": i, "create_s": round(dt, 3), "worktree_bytes": du(p)})
out["worktrees"] = wts
out["git_dir_after_4_worktrees_bytes"] = du(os.path.join(base, ".git"))

def pytest_run(cwd):
    cmd = [sys.executable, "-m", "pytest", "-q", "-rf", "-p", "no:cacheprovider", "tests"]
    t = time.perf_counter()
    p = subprocess.Popen(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    return p, t

def finish(p, t):
    _, status, ru = os.wait4(p.pid, 0)
    lines = p.stdout.read().splitlines() if p.stdout else []
    tail = [l for l in lines if l.startswith("FAILED") or " passed" in l or " failed" in l][-12:]
    return {"wall_s": round(time.perf_counter() - t, 2), "cpu_s": round(ru.ru_utime + ru.ru_stime, 2),
            "maxrss_MB": round(ru.ru_maxrss / 1024, 1), "exit": os.waitstatus_to_exitcode(status), "summary": tail}

serial = []
for _ in range(1):
    p, t = pytest_run(os.path.join(WORK, "wt1")); serial.append(finish(p, t))
out["pytest_serial_runs"] = serial
p1, t1 = pytest_run(os.path.join(WORK, "wt1")); p2, t2 = pytest_run(os.path.join(WORK, "wt2"))
out["pytest_two_concurrent_runs"] = [finish(p1, t1), finish(p2, t2)]
for i in range(1, 5):
    subprocess.run(["git", "-C", base, "worktree", "remove", "--force", os.path.join(WORK, f"wt{i}")], check=True)
out["cleanup"] = "worktrees removed"
json.dump(out, sys.stdout, indent=1)
