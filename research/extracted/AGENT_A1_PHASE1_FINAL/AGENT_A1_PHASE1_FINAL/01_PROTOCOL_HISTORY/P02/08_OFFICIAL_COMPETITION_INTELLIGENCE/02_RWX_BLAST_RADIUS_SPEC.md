# Track A — RWX: Blast Radius (`SRC-02`)

## A. Problem Definition (`VERIFIED FACT`)
- **Input:** Batch of standalone code patches against `sqlglot` pinned at commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`.
- **Available Tests:** `/data/tests.json` lists every test, numbered, with its file path and recorded runtime in seconds.
- **Required Output:** One JSON line per commit to `stdout` assigning test numbers to up to 8 workers.
- **Failing Test:** A test fails when `pytest` reports a failure, error, or timeout, or when its file cannot be imported. Subtests count as one test (one failing subtest fails it).
- **Zero/Multiple Failures:** Most changes break >=1 test; some break nothing (`"workers": []` runs nothing, costs 0). Multiple tests can fail; omitting *any* failing test triggers the 300 s penalty.
- **Commit Independence:** Each patch against `eb11aec` stands alone.

## B. Input & Output Specification (`VERIFIED FACT` / `UNRESOLVED` for starter internals)
- **Paths:** `/data/commits/<id>.patch` (one unified diff per commit), `/data/tests.json`.
- **Valid `stdout` JSONL example (`SRC-02`):** `{"commit": "k7q2", "workers": [[12, 845, 901], [3, 77]]}` or `{"commit": "k7q2", "workers": []}`.
- **Restrictions:** Logs to `stderr` only. Any non-JSONL output on `stdout`, `> 2 MB` on `stdout`, `> 8` workers, duplicate test IDs in a commit, or unknown test IDs rejects the run.
- **Exact `tests.json` schema keys & `SCORING.md` edge cases:** `UNRESOLVED` (`SRC-06`, `SRC-07` inaccessible).

## C. Scoring Mechanics (`VERIFIED FACT`)
- **Formula:** `sum_over_commits(busiest_worker_test_seconds + 2 * num_workers + 300 * missed_commit_flag) + total_cpu_seconds`
- **Repetitions & Median:** Runs 3 times; middle total counts, rounded to `0.1 s`.
- **Baseline:** `1614.1 s` (Starter: run every test, split across 3 workers).
- **Scorer Version:** `blast-radius-1`.
- **Tie-Breaking:** Equal scores rank earlier submission first. In the final, scores within `1.0 s` of the best tie and rank earliest submission first (applied iteratively).
- **Mathematical Optimization:** Minimize `max_w(sum(t_i in w)) + 2*|W|` while keeping `missed_commit_flag == 0` and minimizing selector CPU seconds.

## D. Runtime & Packaging (`VERIFIED FACT`)
- **Repo Limit:** `<= 20 MB`; no Git submodules or Git LFS.
- **Build:** Network allowed, 4 cores, 8 GB RAM, 10 min cap; runs from scratch on every submission. Permitted downloads: PyPI, npm, Docker Hub, GitHub releases at fixed tag, `sqlglot@eb11aec`.
- **Runtime:** No network, **2 CPUs, 4 GB RAM**, `3 min` practice / `4.5 min` final (~1.5x commits), user `nobody`, `HOME=/tmp`, read-only disk, empty `64 MB /tmp`, max `256` processes.

## E. Restrictions & Fairness (`VERIFIED FACT`)
- **Prohibited:** Patch-to-failing-test lookup tables ("no table from a patch, or from a kind of edit, to the tests it breaks").
- **Permitted:** Maps built from pinned `eb11aec` (coverage, imports, fixtures), and running `sqlglot` tests at runtime (charged to CPU seconds).
- **Ownership & Sharing:** 1 submission/hr; public GitHub repo; top entries are inspected and must be explainable.

## F. Final Evaluation (`VERIFIED FACT`)
- Unseen commits including kinds of change not in practice (~1.5x batch size, 4.5 min cap). Top 5+ entries rescored 5 times one at a time on an idle machine (middle total replaces first score). Only final counts.
