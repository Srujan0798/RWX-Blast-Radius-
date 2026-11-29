#!/usr/bin/env python3
"""P07 math checks — official scoring economics on archived kit data.

Archives the computations cited in 13_RWX_WINNING_ARCHITECTURES/01 and 08:
  1. inventory statistics           5. oracle bounds (test-level / file-level)
  2. full-suite LPT W-table         6. heavy-file singleton costs
  3. starter reproduction x30/x40   7. per-kind failing cross-tab
  4. kind x failing distribution    8. sqrt worker rule spot-checks

Data: 01_OFFICIAL_SOURCES/starter_kits/blast_radius/{kit_sample_tests.json,kit_sample_answers.json}
Arithmetic in whole milliseconds per kit_SCORING.md. Dev-only measurement; no product use.
"""
import json, collections, statistics, sys
from pathlib import Path

KIT = Path("/home/z/my-project/download/PHASE1_AGENT_A1/01_OFFICIAL_SOURCES/starter_kits/blast_radius")

def main():
    tests = json.load(open(KIT / "kit_sample_tests.json"))["tests"]
    answers = json.load(open(KIT / "kit_sample_answers.json"))["commits"]
    tn = {t["number"]: t for t in tests}
    ms = {t["number"]: round(t["seconds"] * 1000) for t in tests}

    durs = sorted(t["seconds"] for t in tests)
    print("== 1. inventory ==")
    print(f"n={len(tests)} total={sum(durs):.3f}s median={statistics.median(durs):.3f} "
          f"p90={durs[int(len(durs)*.9)]:.3f} p99={durs[int(len(durs)*.99)]:.3f} max={durs[-1]:.3f}")
    heavy = collections.Counter()
    for t in tests: heavy[t["file"]] += t["seconds"]
    top = heavy.most_common(4)
    h4 = sum(s for _, s in top)
    print(f"files={len(heavy)} heavy-4={[(f.split('/')[-1], round(s,1)) for f,s in top]} = {h4:.1f}s = {h4/sum(durs)*100:.1f}%")

    def lpt(sel, W):
        loads = [0] * W
        for n in sorted(sel, key=lambda n: -ms[n]):
            i = loads.index(min(loads)); loads[i] += ms[n]
        return max(loads)

    print("== 2. full-suite W-table ==")
    for W in (1, 2, 3, 4, 8):
        c = lpt(list(tn), W)
        print(f"W={W}: busiest={c/1000:.3f}s cost={(c+2000*W)/1000:.3f}s")

    print("== 3. starter reproduction ==")
    per = (lpt(list(tn), 3) + 2000 * 3) / 1000
    print(f"per-commit={per:.3f}s x30={per*30:.1f}s x40={per*40:.1f}s board=1614.1 residual={1614.1-per*40:.2f}s")

    print("== 4. kind x failing ==")
    kt = collections.defaultdict(list)
    for cid, a in answers.items(): kt[a["kind"]].append(len(a["failing"]))
    for k, v in kt.items(): print(f"  {k}: commits={len(v)} zero={v.count(0)} counts={sorted(v)}")

    print("== 5. oracle bounds ==")
    tot_o = tot_f = 0
    def best_cost(sel):
        best = None
        for W in range(1, 9):
            c = lpt(sel, W) + 2000 * W
            if best is None or c < best[0]: best = (c, W)
        return best
    for cid, a in sorted(answers.items()):
        f = a["failing"]
        if not f: continue
        co, wo = best_cost(f)
        files = {tn[n]["file"] for n in f}
        cf, wf = best_cost([n for n, t in tn.items() if t["file"] in files])
        tot_o += co; tot_f += cf
        print(f"  {cid} {a['kind']:8s} fail={len(f):2d} oracle={co/1000:6.2f}s(W{wo}) file-oracle={cf/1000:6.2f}s(W{wf})")
    print(f"  TOTALS/30: oracle={tot_o/1000:.1f}s file-oracle={tot_f/1000:.1f}s  x4/3: {tot_o/1000*4/3:.1f} / {tot_f/1000*4/3:.1f}")

    print("== 6. heavy-file singletons ==")
    for f, _ in top:
        sel = [n for n, t in tn.items() if t["file"] == f]
        c, W = best_cost(sel)
        print(f"  {f.split('/')[-1]}: n={len(sel)} best={c/1000:.1f}s (W={W})")

    print("== 8. sqrt rule spot-checks (ideal L/w+2w) ==")
    for L in (8, 32, 103.047):
        w = max(1, min(8, round((L * 1000 / 2000) ** 0.5)))
        print(f"  L={L}s -> w*={w} cost={L/w+2*w:.2f}s")

if __name__ == "__main__":
    sys.exit(main())
