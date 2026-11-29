#!/usr/bin/env python3
"""P09 desk arithmetic on OFFICIAL starter-kit data (S009).

Deterministic computation from shipped kit files only. This is VERIFIED ARITHMETIC
(same class as 08_RWX_OFFICIAL_INTELLIGENCE/scoring_math_reproduction.py), NOT an
experiment: no selector is evaluated, no benchmark is claimed, no result is
attributed to any architecture. Outputs feed P09 Stage A / Stage G anchor numbers.
"""
import json
from pathlib import Path

KIT = Path("/home/z/my-project/download/PHASE1_AGENT_A1/01_OFFICIAL_SOURCES/starter_kits/blast_radius")

tests_doc = json.loads((KIT / "kit_sample_tests.json").read_text())
answers = json.loads((KIT / "kit_sample_answers.json").read_text())

tlist = tests_doc["tests"]
skipped = tests_doc.get("skipped", [])
print("== tests.json ==")
print("top-level keys:", sorted(tests_doc.keys()))
print("n_tests:", len(tlist), "| n_skipped:", len(skipped))
nums = [t["number"] for t in tlist]
print("numbers contiguous 0..n-1:", nums == list(range(len(tlist))))
total_ms = sum(round(t["seconds"] * 1000) for t in tlist)
total_float = sum(t["seconds"] for t in tlist)
print(f"suite total: {total_ms} ms (official ms arithmetic) | {total_float:.3f} s (float)")
dur = sorted(t["seconds"] for t in tlist)
print("duration quantiles s: p50=%.3f p90=%.3f p99=%.3f max=%.3f" % (
    dur[len(dur) // 2], dur[int(len(dur) * .9)], dur[int(len(dur) * .99)], dur[-1]))
for thr in (0.1, 0.5, 1.0, 5.0):
    n = sum(1 for d in dur if d > thr)
    s = sum(d for d in dur if d > thr)
    print(f"  tests > {thr}s: n={n} ({100*n/len(dur):.1f}%) holding {s:.1f}s ({100*s/total_float:.1f}% of suite)")

print()
print("== sample answers.json ==")
commits = answers["commits"]
print("n_sample_commits:", len(commits))
kinds = {}
zero_fail = 0
fail_counts = []
for cid, info in commits.items():
    kinds[info.get("kind", "?")] = kinds.get(info.get("kind", "?"), 0) + 1
    f = info.get("failing", [])
    fail_counts.append(len(f))
    if not f:
        zero_fail += 1
print("kind distribution:", kinds)
print("zero-fail commits:", zero_fail, "| commits with >=1 failing test:", len(commits) - zero_fail)
print("failing-test slots total:", sum(fail_counts),
      "| per-commit min/median/max:", min(fail_counts), sorted(fail_counts)[len(fail_counts)//2], max(fail_counts))

def lpt(items, w, key_ms=False):
    loads = [0] * w if key_ms else [0.0] * w
    for t in sorted(items, key=(lambda t: round(t["seconds"] * 1000)) if key_ms else (lambda t: t["seconds"]), reverse=True):
        i = loads.index(min(loads))
        d = round(t["seconds"] * 1000) if key_ms else t["seconds"]
        loads[i] += d
    return loads

print()
print("== starter-selector arithmetic (all tests, LPT, W workers) ==")
print("official cost rule: busiest worker (ms) + 2000 ms per non-empty worker")
for w in (1, 2, 3, 4, 8):
    loads_ms = lpt(tlist, w, key_ms=True)
    loads_f = lpt(tlist, w)
    max_ms = max(loads_ms)
    ideal = total_ms / w
    per_commit_s = (max_ms + 2000 * w) / 1000
    print(f"W={w}: max-load {max_ms/1000:.3f}s (float-LPT {max(loads_f):.3f}s) | ideal {ideal/1000:.3f}s | "
          f"imbalance {max_ms - ideal:+.0f} ms | worker fee {2*w}s | per-commit cost {per_commit_s:.3f}s")

print()
print("== baseline identity check vs board 1,614.1 s ==")
loads3 = lpt(tlist, 3, key_ms=True)
per_commit_3 = (max(loads3) + 2000 * 3) / 1000
print(f"starter per-commit cost (W=3, ms arithmetic): {per_commit_3:.4f} s")
for N in (30, 40, 60):
    sim = N * per_commit_3
    resid = 1614.1 - sim
    print(f"N={N}: simulated={sim:.1f}s | residual to board 1614.1 (would be container CPU) = {resid:+.1f}s")
print("(board number = median-of-3 of (simulated + container CPU); residual plausibility is the H-B1 test)")
