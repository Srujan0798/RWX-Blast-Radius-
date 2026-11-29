#!/usr/bin/env python3
"""Independent reproduction of the RWX Blast Radius scoring mathematics from the
official SCORING.md text (P02 v2.0 Section 4 + acceptance gate item 3).
Implements the documented rules from scratch and verifies boundary conditions on
toy inputs. Does NOT execute the starter kit; uses only the documented rules."""

from math import floor

# ---- Documented rules (S005 SCORING.md) ----

def to_ms(seconds: float) -> int:
    """'A test's duration is round(seconds * 1000) milliseconds.' [S005 L23]"""
    return floor(seconds * 1000 + 0.5)  # round-half-up on positives; docs say "rounded"

def commit_cost(assignments: list[list[int]], dur: dict[int, int], failing: set[int]) -> tuple[int, bool]:
    """S005 L22-L29, with identity/cost separation: workers hold TEST NUMBERS; a worker's
    load = sum of its tests' DURATIONS; empty workers dropped; no workers -> 0; otherwise
    largest load + 2 s per non-empty worker; miss = a failing test number in no worker."""
    nonempty = [w for w in assignments if w]
    if not nonempty:
        cost = 0
    else:
        cost = max(sum(dur[t] for t in w) for w in nonempty) + 2_000 * len(nonempty)
    selected = {t for w in nonempty for t in w}
    missed = any(f not in selected for f in failing)
    return cost + (300_000 if missed else 0), missed

def run_total(commit_costs_ms: list[int], misses: int, cpu_us: int) -> dict:
    """S005 L31-L33: simulated = sum(commit costs) + 300 s x misses; total = simulated + CPU."""
    simulated_ms = sum(commit_costs_ms) + 300_000 * misses
    return {"simulated_s": simulated_ms / 1000, "total_us": simulated_ms * 1000 + cpu_us}

def score_of_3(totals_us: list[int]) -> float:
    """S005 L35: all 3 valid; middle total; rounded to 0.1 s, halves up:
    floor((microseconds + 50000) / 100000) / 10."""
    assert len(totals_us) == 3
    middle = sorted(totals_us)[1]
    return floor((middle + 50000) / 100000) / 10

# ---- Boundary condition checks (documented behaviors) ----

def check(name: str, got, want) -> bool:
    ok = got == want
    print(f"{'PASS' if ok else 'FAIL'} | {name}: got={got} want={want}")
    return ok

results = []
# 1. Duration rounding: 0.031 s -> 31 ms; 0.0005 -> round(0.5) behavior documented as rounding
results.append(check("duration 0.031 s -> ms", to_ms(0.031), 31))
# 2. No workers (empty selection) costs 0
results.append(check("zero workers cost", commit_cost([], {}, set())[0], 0))
# 3. Empty worker dropped: [[1],[]] is ONE worker (test #1, 1000 ms)
results.append(check("empty worker dropped", commit_cost([[1], []], {1: 1_000}, set())[0], 3_000))
# 4. Worker overhead: two nonempty workers -> +4 s (tests #1=1000ms, #2=500ms)
results.append(check("two workers overhead", commit_cost([[1], [2]], {1: 1_000, 2: 500}, set())[0], 1_000 + 2_000 * 2))
# 5. Busiest worker governs: #1+#2 in w0 (9000+1000ms), #3 in w1 (2000ms) -> 10_000 + 4_000
results.append(check("busiest + overhead", commit_cost([[1, 2], [3]], {1: 9_000, 2: 1_000, 3: 2_000}, set())[0], 14_000))
# 6. Miss: failing test #7 not selected -> +300_000 ms, own cost kept
results.append(check("miss penalty", commit_cost([[1]], {1: 1_000}, {7})[0], 303_000))
results.append(check("miss flag", commit_cost([[1]], {1: 1_000}, {7})[1], True))
# 7. Selected failing test #1 -> no miss
results.append(check("failing test covered", commit_cost([[1]], {1: 7_000}, {1})[1], False))
# 7b. Two failing tests omitted on ONE commit = ONE miss (+300 s once): cost 7000+2000+300000
results.append(check("one miss per commit", commit_cost([[1]], {1: 7_000}, {1, 2, 3})[0], 309_000))
# 8. Rounding of score: 123456789 us -> 123.5 s (halves up)
results.append(check("score rounding", score_of_3([100_000_000, 123_456_789, 200_000_000]), 123.5))
# 9. Middle-of-3 selection
results.append(check("middle of 3", score_of_3([10_000_000, 50_000_000, 90_000_000]), 50.0))
# 10. CPU adds after simulation: 1_000_000 us CPU -> +1.0 s
results.append(check("cpu addition", run_total([2_000, 3_000], 0, 1_000_000)["total_us"], 5_000_000 + 1_000_000))
# 11. Misses counted per COMMIT (not per test): two failing omitted tests on one commit = ONE miss = 300 s
results.append(check("miss per commit", run_total([1_000], 1, 0)["simulated_s"], 301.0))

# ---- Reproduction of the shipped starter baseline from archived official data ----
import json, pathlib
kit = pathlib.Path("/home/z/my-project/download/PHASE1_AGENT_A1/01_OFFICIAL_SOURCES/starter_kits/blast_radius")
tests = json.load(open(kit / "kit_sample_tests.json"))["tests"]
answers = json.load(open(kit / "kit_sample_answers.json"))["commits"]
loads = [0.0, 0.0, 0.0]
for t in sorted(tests, key=lambda x: x["seconds"], reverse=True):
    i = loads.index(min(loads)); loads[i] += t["seconds"]
busiest_ms = to_ms(max(loads))
costs, misses = [], 0
for cid in sorted(pathlib.Path("/tmp/p02_assets/brx/sample/commits").glob("*.patch")):
    # starter runs EVERY test on EVERY commit in 3 workers -> no misses possible
    costs.append(busiest_ms + 2_000 * 3)
sim = run_total(costs, misses, 0)
print(f"starter-equivalent simulated seconds (3 workers, run-everything): {sim['simulated_s']:.1f} s")
print(f"official board baseline: 1614.1 s -> delta {1614.1 - sim['simulated_s']:.1f} s "
      f"(board adds server CPU + middle-of-3; conflict C-01 stands)")

print("ALL PASS" if all(results) else "SOME CHECKS FAILED")
