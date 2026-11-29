"""Independent reference implementation of Blast Radius SCORING.md (scorer version blast-radius-1).

Written only from the text of SCORING.md (retrieved 2026-11-21, sha256 prefix 26a9941ca2980d8d).
It does NOT use or import the kit's score.py. Purpose: make every scoring rule executable and testable.
"""
import json, math

WORKER_COST_MS = 2000
MISS_PENALTY_MS = 300_000
MAX_WORKERS = 8

class Rejected(Exception):
    def __init__(self, code, line=None):
        super().__init__(f"{code}" + (f" on line {line}" if line else ""))
        self.code, self.line = code, line

def _strict_json(s):
    def bad_const(c):  # NaN, Infinity, -Infinity are not standard JSON
        raise ValueError(c)
    return json.loads(s, parse_constant=bad_const)

def _is_whole(x):
    # 3.0 counts as 3; true, "3", 3.5 do not
    if isinstance(x, bool):
        return False
    if isinstance(x, int):
        return True
    if isinstance(x, float):
        return math.isfinite(x) and x == int(x)
    return False

def parse_stdout(raw: bytes, commit_ids, test_numbers):
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        raise Rejected("not_utf8")
    pieces = text.split("\n")
    if text.endswith("\n"):
        pieces = pieces[:-1]
    if text == "":
        pieces = []
    seen, out = set(), {}
    for i, line in enumerate(pieces, start=1):
        try:
            obj = _strict_json(line)              # BOM is not stripped -> not_json
        except Exception:
            raise Rejected("not_json", i)
        if not (isinstance(obj, dict) and set(obj) == {"commit", "workers"}
                and isinstance(obj["commit"], str) and isinstance(obj["workers"], list)):
            raise Rejected("wrong_shape", i)
        c = obj["commit"]
        if c not in commit_ids:
            raise Rejected("unknown_commit", i)
        if c in seen:
            raise Rejected("repeated_commit", i)
        seen.add(c)
        workers = obj["workers"]
        if not all(isinstance(w, list) and all(_is_whole(t) for t in w) for w in workers):
            raise Rejected("wrong_shape", i)
        workers = [[int(t) for t in w] for w in workers]
        if any(t not in test_numbers for w in workers for t in w):
            raise Rejected("unknown_test", i)
        flat = [t for w in workers for t in w]
        if len(flat) != len(set(flat)):
            raise Rejected("repeated_test", i)
        workers = [w for w in workers if w]       # empty workers dropped
        if len(workers) > MAX_WORKERS:
            raise Rejected("too_many_workers", i)
        out[c] = workers
    missing = set(commit_ids) - seen
    if missing:
        raise Rejected("missing_commit")
    return out

def duration_ms(seconds):
    return round(seconds * 1000)   # NOTE: Python round = banker's rounding; irrelevant since seconds has 3 decimals

def commit_cost_ms(workers, dur_ms):
    if not workers:
        return 0
    return max(sum(dur_ms[t] for t in w) for w in workers) + WORKER_COST_MS * len(workers)

def is_miss(workers, failing):
    sel = {t for w in workers for t in w}
    return any(f not in sel for f in failing)

def simulated_ms(selection, failing_by_commit, dur_ms):
    total = 0
    misses = 0
    for c, workers in selection.items():
        total += commit_cost_ms(workers, dur_ms)
        if is_miss(workers, failing_by_commit.get(c, [])):
            misses += 1
    return total + MISS_PENALTY_MS * misses, misses

def run_total_us(sim_ms, cpu_us):
    return sim_ms * 1000 + cpu_us

def submission_score(run_totals_us):
    assert len(run_totals_us) == 3          # 5 in the final re-run of top entries
    mid = sorted(run_totals_us)[len(run_totals_us)//2]
    return math.floor((mid + 50_000) / 100_000) / 10

def best_split_ms(tests, dur_ms, max_w=MAX_WORKERS):
    """Exact optimum for small sets is NP-hard (makespan); this is LPT for each w, min over w."""
    if not tests:
        return 0, []
    d = sorted(tests, key=lambda t: -dur_ms[t])
    best = None
    for w in range(1, max_w + 1):
        bins, loads = [[] for _ in range(w)], [0]*w
        for t in d:
            k = loads.index(min(loads)); bins[k].append(t); loads[k] += dur_ms[t]
        bins = [b for b in bins if b]
        cost = max(sum(dur_ms[t] for t in b) for b in bins) + WORKER_COST_MS*len(bins)
        if best is None or cost < best[0]:
            best = (cost, bins)
    return best
