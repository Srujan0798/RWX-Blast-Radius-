"""E-P7-4: exact score trade-off arithmetic (no data beyond the inputs named below).

Inputs: SCORING.md constants (K = 2 s per worker, P = 300 s per missed commit), the sample tests.json
durations (via E-P7-1), and the sandbox in-box CPU overheads from E-P7-3.  Outputs break-even thresholds,
not predictions.  Every probability here is a THRESHOLD the selector would have to beat; none is an estimate.
Usage: python3 e_p7_4_score_tradeoffs.py ../evidence/E-P7-1_inventory_structure.json ../evidence/E-P7-3_inbox_cpu_probe.json
"""
import json, sys

K, P = 2.0, 300.0


def main(e1, e3):
    inv = json.load(open(e1))
    cpu = json.load(open(e3))["median_cpu_s"]
    heavy = inv["heaviest"]
    out = {"constants": {"worker_s": K, "miss_s": P}}
    # 1. include-a-test threshold: adding test of d seconds that raises the busiest load by d
    out["include_threshold_p"] = {h["id"]: round(h["seconds"] / P, 5) for h in heavy}
    out["include_threshold_p"]["any 5 ms test raising the max"] = round(0.005 / P, 7)
    # 2. emitting [] instead of one worker holding load L
    out["empty_vs_one_worker_threshold_p"] = {f"L={L}s": round((K + L) / P, 5) for L in (0.0, 0.05, 0.5, 2.0)}
    # 3. run-all fallback vs a selection of cost c: fallback pays iff p_miss(selection) > (36.817 - c)/300
    ra = inv["run_all_best"]["cost_s"]
    out["run_all_fallback_threshold_p"] = {f"c={c}s": round((ra - c) / P, 5) for c in (2.0, 5.0, 10.0, 20.0)}
    # 4. execute-to-certify (XC) per commit: CPU overhead o + sum of run tests' CPU r, versus the emitted cost saved.
    #    Non-breaking commit: saves K + L(S) - 0 ; breaking commit: saves L(S) - L(F) (worker fee still paid).
    o_unittest = cpu["S10_fork_child_unittest_direct_1_cheap_id"]
    o_pytest_fork = cpu["S7_fork_child_1_cheap_id_pycache"]
    o_pytest_fresh = cpu["S4_pytest_1_cheap_id"]
    out["xc_overhead_cpu_s_sandbox"] = {"fork+unittest": o_unittest, "fork+pytest.main": o_pytest_fork,
                                        "fresh pytest process": o_pytest_fresh}
    rows = []
    for name, o in out["xc_overhead_cpu_s_sandbox"].items():
        for share_nonbreaking in (0.2, 0.4, 0.6):
            # per 60 commits; candidate tests are cheap (r ~ 0.05 s), L(S) ~ 0.05 s, L(F) ~ 0.02 s
            r, LS, LF = 0.05, 0.05, 0.02
            nb = 60 * share_nonbreaking
            br = 60 - nb
            gain = nb * (K + LS - (o + r)) + br * ((LS - LF) - (o + r))
            rows.append({"runner": name, "share_nonbreaking": share_nonbreaking, "net_gain_s_per_60_commits": round(gain, 2)})
    out["xc_net_gain_scenarios"] = {
        "assumptions": "XC applied to EVERY commit; candidate set cheap (run CPU 0.05 s, L(S) 0.05 s, L(F) 0.02 s); "
                       "overheads from E-P7-3 sandbox medians; positive = score improves. Scenario arithmetic, not a prediction.",
        "rows": rows,
        "break_even_share_nonbreaking": {
            name: round(((o + 0.05) - (0.05 - 0.02)) / ((K + 0.05) - (0.05 - 0.02)), 4)
            for name, o in out["xc_overhead_cpu_s_sandbox"].items()},
    }
    # 5. CPU equivalences
    out["cpu_equivalences"] = {
        "1 s of CPU": "= 1 s of score (same units)",
        "50 ms per commit x 60 commits": 3.0,
        "one unnecessary worker x 60 commits": 120.0,
        "tie band (final)": "1.0 s; = 0.0033 of one miss",
    }
    # 6. worker count break-even (perfect balance)
    out["worker_break_even_T_s"] = inv["worker_break_even"]["T_threshold_s_for_k_to_k_plus_1"]
    json.dump(out, sys.stdout, indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
