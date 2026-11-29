"""E-P6-3 runner: positive run on the Phase 2 graph, 6 seeded faults (each must be detected),
an event-log replay with 1 illegal transition, determinism (2 runs, same bytes) and wall time."""
import copy, hashlib, json, subprocess, sys, time
G, R = "evidence/phase2_taskgraph.json", "05_THIRTY_SKILL_ACTIVATION_MATRIX.csv"
def run(path, extra=()):
    t = time.perf_counter()
    p = subprocess.run([sys.executable, "tools/taskgraph.py", path, R, *extra], capture_output=True, text=True)
    return p.returncode, p.stdout, round((time.perf_counter() - t) * 1000, 1)
out = {"experiment": "E-P6-3", "utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
rc, o1, ms = run(G); _, o2, _ = run(G)
out["positive"] = {"exit": rc, "wall_ms_incl_interpreter": ms, "deterministic": o1 == o2,
                   "output_sha256": hashlib.sha256(o1.encode()).hexdigest()[:16], "result": json.loads(o1)}
g = json.load(open(G)); T = {t["id"]: t for t in g["tasks"]}
faults = {
 "F3_cycle": lambda h: h["N2"]["deps"].append("N3"),
 "F6_overlap": lambda h: h["N8"]["outputs"].append("selector/"),
 "F7_self_review": lambda h: h.__getitem__("N6").__setitem__("review", "A4"),
 "F5_inactive_skill": lambda h: h["N3"]["skills"].append("S03"),
 "F8_retry": lambda h: h.__getitem__("N5").__setitem__("retry", 5),
 "F1_missing_field": lambda h: h["N7"].pop("acceptance"),
}
res = {}
for name, f in faults.items():
    m = copy.deepcopy(g); f({t["id"]: t for t in m["tasks"]})
    json.dump(m, open("/tmp/p6/fault.json", "w"))
    rc, o, _ = run("/tmp/p6/fault.json"); errs = json.loads(o)["errors"]
    res[name] = {"exit": rc, "detected": any(e.startswith(name[:2]) for e in errs), "errors": errs[:3]}
out["seeded_faults"] = res
ev = [("T0","ready"),("T0","running"),("T0","review"),("T0","done"),("N0","ready"),("N0","running"),
      ("N0","failed"),("N0","ready"),("N0","running"),("N0","review"),("N0","done"),("N1","done")]
with open("evidence/E-P6-3_sample_events.jsonl", "w") as f:
    for i, (t, s) in enumerate(ev): f.write(json.dumps({"seq": i + 1, "task": t, "to": s}) + "\n")
rc, o, _ = run(G, ["--log", "evidence/E-P6-3_sample_events.jsonl"])
out["event_log_replay"] = {"exit": rc, "violations": json.loads(o)["log_violations"], "expected": 1}
# what-if: owner bottleneck A3 (N3 + N4 both start at S+2.25). Reassign N4 to A5 (mechanical coverage run).
sys.path.insert(0, "tools"); import taskgraph as tg
wi = copy.deepcopy(g)
for t in wi["tasks"]:
    if t["id"] == "N4": t["owner"], t["tier"], t["review"] = "A5", "T3", "A3"
errs, _, _ = tg.validate(wi, tg.load(G, R)[1])
out["what_if_N4_to_A5"] = {"validator_errors": errs,
    "makespan_by_cap": {c: tg.simulate(tg.mandatory(wi), c) for c in (1, 2, 3, 4, 7)},
    "baseline_makespan_by_cap": {c: tg.simulate(tg.mandatory(g), c) for c in (1, 2, 3, 4, 7)}}
json.dump(out, open("evidence/E-P6-3_taskgraph_validation.json", "w"), indent=1)
print(json.dumps({k: v for k, v in out.items() if k != "positive"}, indent=0)[:2500]); print(out["positive"]["exit"], out["positive"]["deterministic"], ms)
