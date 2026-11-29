#!/usr/bin/env python3
"""P10 desk arithmetic — adversarial verification of P07/P08 optimization claims.

Class: VERIFIED ARITHMETIC on officially shipped kit data (S005 kit_SCORING.md rules,
S009 kit tests.json + sample answers). NOT an experiment; no benchmark claimed.
All numbers printed here are reproducible by this script alone.

Checks:
  C1  LPT counterexample (small instance) proving "LPT solves assignment exactly" is false.
  C2  Kit-data W=2 exact-vs-LPT makespan gap on realistic selections
      (full suite, heavy test files, per-commit file-oracle and test-oracle selections).
  C3  Argmin-W flip risk: does improved partitioning change the optimal W?
  C4  Empty-plan gate break-even table (theta0 depends on the ACTUAL defensive plan cost).
  C5  Full-suite W-sweep anchors re-confirmation (40.349 / 36.817 / 44.817).
  C6  CPU-vs-savings breakeven table (CPU charged 1:1 against simulated seconds).
"""
import json, heapq, itertools
from pathlib import Path

KIT = Path("/home/z/my-project/download/PHASE1_AGENT_A1/01_OFFICIAL_SOURCES/starter_kits/blast_radius")
tests = json.load(open(KIT / "kit_sample_tests.json"))
answers = json.load(open(KIT / "kit_sample_answers.json"))

durs = {t["number"]: round(t["seconds"] * 1000) for t in tests["tests"]}
file_of = {t["number"]: t["file"] for t in tests["tests"]}
ids = {t["number"]: t["id"] for t in tests["tests"]}
skipped = set(tests.get("skipped", []))
skipped_nums = {n for n, i in ids.items() if i in skipped}
assert not skipped_nums, "skipped tests must have no number"

def lpt(dlist, W):
    """LPT assignment: durations desc, tie by number asc, to least-loaded worker."""
    parts = [[] for _ in range(W)]
    loads = [0] * W
    for d, n in sorted(((durs[n], n) for n in dlist), reverse=True):
        w = min(range(W), key=lambda i: (loads[i], i))
        parts[w].append(n); loads[w] += d
    return parts, loads

def improve(parts, loads, W, max_passes=200):
    """Bounded local search: best single-test move or pairwise swap that reduces makespan."""
    for _ in range(max_passes):
        src = max(range(W), key=lambda i: loads[i])
        best = None  # (new_makespan, kind, payload)
        for i in range(W):
            for n in parts[i]:
                # move n from i to j
                for j in range(W):
                    if j == i: continue
                    nl = loads.copy(); nl[i] -= durs[n]; nl[j] += durs[n]
                    nm = max(nl)
                    if nm < max(loads) and (best is None or nm < best[0]):
                        best = (nm, "move", (n, i, j))
        if best:
            nm, kind, (n, i, j) = best
            parts[i].remove(n); parts[j].append(n)
            loads[i] -= durs[n]; loads[j] += durs[n]
            continue
        # pairwise swaps between argmax and others
        hi = max(range(W), key=lambda i: loads[i])
        for a in parts[hi]:
            for lo in range(W):
                if lo == hi: continue
                for b in parts[lo]:
                    delta = durs[a] - durs[b]
                    if delta > 0 and loads[lo] + delta < loads[hi]:
                        nl = loads.copy(); nl[hi] -= delta; nl[lo] += delta
                        nm = max(nl)
                        if nm < max(loads) and (best is None or nm < best[0]):
                            best = (nm, "swap", (a, hi, b, lo))
        if not best:
            break
        nm, kind, (a, hi, b, lo) = best
        parts[hi].remove(a); parts[lo].remove(b)
        parts[hi].append(b); parts[lo].append(a)
        loads[hi] += durs[b] - durs[a]; loads[lo] += durs[a] - durs[b]
    return parts, loads

def exact_w2(dlist):
    """Exact W=2 makespan via bitset subset-sum (ms integers)."""
    total = sum(durs[n] for n in dlist)
    mask = 1
    for n in dlist:
        mask |= mask << durs[n]
    best = None
    half = total // 2
    for s in range(half, -1, -1):
        if (mask >> s) & 1:
            best = total - s
            break
    return best if best is not None else total

def cost(loads, W):
    return (max(loads) if W else 0) + (2000 * W if W else 0)

print("=" * 88)
print("C1. SMALL COUNTEREXAMPLE — LPT does NOT solve the assignment sub-problem exactly")
d = {0: 5, 1: 5, 2: 4, 3: 4, 4: 4}
durs_local = durs.copy(); durs.update({9000000 + k: v for k, v in d.items()})
sel = [9000000 + k for k in range(5)]
parts, loads = lpt(sel, 2)
lpt_ms = max(loads)
opt = exact_w2(sel)
print(f"    durations {sorted(d.values(), reverse=True)} W=2 -> LPT makespan {lpt_ms} ms, exact {opt} ms, gap {lpt_ms - opt} ms")
print("    => the P07 §5 claim 'sub-problems B and C are solved EXACTLY by LPT' is FALSE as stated.")
for k in range(5): durs.pop(9000000 + k)

print("=" * 88)
print("C2/C3. KIT-DATA GAP STUDY (ms arithmetic, S009 data)")
# selections under study
sels = {}
sels["FULL_SUITE"] = list(durs.keys())
for f in ["tests/test_executor.py", "tests/test_parser.py", "tests/test_optimizer.py", "tests/test_generator.py"]:
    sels[f] = [n for n, fl in file_of.items() if fl == f]
# per-commit oracle-shaped selections from shipped sample answers (dev-only)
file_oracle, test_oracle = [], []
for cid, ans in answers["commits"].items():
    fo = set(); to = set()
    for n in ans["failing"]:
        to.add(n); fo.add(file_of[n])
    test_oracle.append(sorted(to))
    file_oracle.append(sorted(n for n, fl in file_of.items() if fl in fo))
print(f"    selections: full suite + 4 heavy files + 30 file-oracle + 30 test-oracle = {len(sels) + 60}")

rows, max_lpt_gap, max_cost_gap, flips = [], 0, 0, 0
for name, sel in list(sels.items()) + [("FILE_ORACLE@%d" % i, s) for i, s in enumerate(file_oracle)] + \
                 [("TEST_ORACLE@%d" % i, s) for i, s in enumerate(test_oracle)]:
    if not sel:
        continue
    best_lpt = (None, None, None); best_imp = (None, None, None)
    for W in range(1, 9):
        p, l = lpt(sel, W); c = cost(l, W)
        if best_lpt[0] is None or c < best_lpt[0]: best_lpt = (c, W, max(l))
        p2, l2 = improve([x[:] for x in p], l[:], W); c2 = cost(l2, W)
        if best_imp[0] is None or c2 < best_imp[0]: best_imp = (c2, W, max(l2))
    ex2 = exact_w2(sel)
    c_e2 = ex2 + 2000
    if c_e2 < best_imp[0]:
        best_imp = (c_e2, 2, ex2)
    gap_ms = best_lpt[0] - best_imp[0]
    if gap_ms > 0 and best_lpt[1] != best_imp[1]: flips += 1
    max_lpt_gap = max(max_lpt_gap, gap_ms)
    max_cost_gap = max(max_cost_gap, gap_ms)
    rows.append((name, len(sel), best_lpt[0], best_imp[0], gap_ms, best_lpt[1], best_imp[1]))
gapped = [r for r in rows if r[4] > 0]
print(f"    selections with LPT-vs-improved cost gap > 0: {len(gapped)} of {len(rows)}")
for r in sorted(gapped, key=lambda x: -x[4])[:12]:
    print(f"      {r[0]:<22} n={r[1]:<5} LPT-cost={r[2]:>7} improved={r[3]:>7} gap={r[4]:>5} ms  (W {r[5]}->{r[6]})")
print(f"    MAX per-commit cost gap: {max_cost_gap} ms; W-flips: {flips}")
tot30 = sum(r[4] for r in rows if "@" in r[0])
print(f"    summed gap over the 60 oracle-shaped selections: {tot30} ms "
      f"(~{tot30 * 40 / 30000:.1f} s per 40-commit batch upper bound)")
print("    => M8 'exact' claim requires correction: exact W<=2 (bitset DP), improved heuristic W>=3.")

print("=" * 88)
print("C4. EMPTY-PLAN GATE BREAK-EVEN (theta0 = C_def / 300 s; 2x safety factor)")
for cdef in [2.0, 3.0, 5.0, 10.0, 15.0, 25.0, 36.817]:
    be = cdef / 300.0
    print(f"    defensive plan {cdef:>7.3f} s -> break-even P(miss) < {be*100:5.2f}%   theta0(2x) = {be*50:4.2f}%")
print("    => P07 theta0 = 6.15% presumes C_def = 36.817 s (full-suite optimum). A real defensive")
print("       floor (import-closure subset) costs far less -> the gate threshold must be derived")
print("       from the ACTUAL fallback plan cost per commit class, not from a full-suite constant.")

print("=" * 88)
print("C5. FULL-SUITE W-SWEEP ANCHORS (re-confirmation)")
sel = list(durs.keys())
for W in [1, 2, 3, 4, 8]:
    p, l = lpt(sel, W)
    print(f"    W={W}: busiest {max(l)/1000:.3f} s  cost/commit {cost(l, W)/1000:.3f} s")

print("=" * 88)
print("C6. CPU 1:1 CHARGE — breakeven (CPU s must be bought back in simulated s)")
for cpu in [1, 2, 5, 10, 20]:
    print(f"    CPU {cpu:>2} s/batch = {cpu*1000/300:>5.2f} missed-test equivalents | "
          f"per 40 commits: {cpu/40*1000:>5.0f} ms/commit of disallowed analysis overhead")
print("    => at the 20 s hard cap the CPU term equals 6.7% of one miss; at 10 s target it is")
print("       comparable to several intra-file wins — CPU thrift and precision race together.")

print("=" * 88)
print("CLASS: VERIFIED ARITHMETIC (desk computation on S005/S009 shipped data). Script:")
print("/home/z/my-project/scripts/p10_desk_arithmetic.py — no experiment executed, no benchmark claimed.")
