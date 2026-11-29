"""taskgraph.py — E-P6-3: minimal deterministic task-graph validator + scheduler (DEV-TIME ONLY).

Not part of the RWX product. Never copied into the submission image (D-19, D-34).
Purpose: show, by a reproducible experiment, that the Phase 2 control plane needs a JSON task file,
a validator and a ready-queue - not a graph engine (LangGraph etc.).

Checks performed (each failure is reported, exit code 1 if any):
  F1 every task has the 15 required fields          F2 ids unique, deps resolve
  F3 no cycles (Kahn)                                F4 owner in roster, tier in T1..T4
  F5 skills only from the ACTIVE set of the skill registry CSV (05_THIRTY_SKILL_ACTIVATION_MATRIX.csv)
  F6 no two tasks with different owners may write overlapping output paths (anti-overwrite rule)
  F7 every task has an objective acceptance test and a reviewer different from its owner
  F8 retry budget is bounded (0..3) and status is a legal state
Then computes: topological order, earliest/latest start (CPM), critical path, slack, and a
list-scheduling simulation for global concurrency caps 1..7 with one task per owner at a time.
Usage: python3 taskgraph.py GRAPH.json REGISTRY.csv [--log events.jsonl]
"""
import csv, datetime as dt, hashlib, heapq, json, sys

REQ = ["id", "name", "owner", "objective", "deps", "tier", "skills", "tools", "inputs", "outputs",
       "acceptance", "deadline", "status", "retry", "review"]
STATES = {"todo", "ready", "running", "review", "done", "blocked", "failed", "escalated"}
TRANSITIONS = {"todo": {"ready", "blocked"}, "ready": {"running"}, "running": {"review", "failed"},
               "review": {"done", "failed"}, "failed": {"ready", "escalated"}, "blocked": {"ready"},
               "escalated": {"ready"}, "done": set()}


def load(graph_path, reg_path):
    g = json.load(open(graph_path))
    active = set()
    with open(reg_path, newline="") as f:
        for r in csv.DictReader(f):
            if r["p06_status"] in ("ACTIVATE", "ADAPT-COPY"):
                active.add(r["skill_id"])
    return g, active


def overlap(a, b):
    a, b = a.rstrip("/"), b.rstrip("/")
    return a == b or a.startswith(b + "/") or b.startswith(a + "/")


def validate(g, active):
    errs, tasks, roster = [], g["tasks"], set(g["roster"])
    ids = [t.get("id") for t in tasks]
    for t in tasks:
        miss = [k for k in REQ if k not in t]
        if miss: errs.append(f"F1 {t.get('id')}: missing {miss}")
    if len(ids) != len(set(ids)): errs.append("F2 duplicate ids")
    idset = set(ids)
    for t in tasks:
        for d in t.get("deps", []):
            if d not in idset: errs.append(f"F2 {t['id']}: unknown dep {d}")
        if t.get("owner") not in roster: errs.append(f"F4 {t['id']}: owner {t.get('owner')} not in roster")
        if t.get("tier") not in ("T1", "T2", "T3", "T4"): errs.append(f"F4 {t['id']}: bad tier")
        for s in t.get("skills", []):
            if s not in active: errs.append(f"F5 {t['id']}: skill {s} not ACTIVE in registry")
        if not t.get("acceptance"): errs.append(f"F7 {t['id']}: no acceptance test")
        if t.get("review") == t.get("owner"): errs.append(f"F7 {t['id']}: reviewer == owner")
        if not (0 <= int(t.get("retry", -1)) <= 3): errs.append(f"F8 {t['id']}: retry out of 0..3")
        if t.get("status") not in STATES: errs.append(f"F8 {t['id']}: bad status")
    for i, a in enumerate(tasks):
        for b in tasks[i + 1:]:
            if a["owner"] == b["owner"]: continue
            for pa in a["outputs"]:
                for pb in b["outputs"]:
                    if overlap(pa, pb): errs.append(f"F6 {a['id']}/{b['id']}: shared output {pa} ~ {pb}")
    # F3 Kahn
    indeg = {t["id"]: 0 for t in tasks}; succ = {t["id"]: [] for t in tasks}
    for t in tasks:
        for d in t["deps"]:
            if d in succ: succ[d].append(t["id"]); indeg[t["id"]] += 1
    q = sorted(k for k, v in indeg.items() if v == 0); order = []
    while q:
        n = q.pop(0); order.append(n)
        for s in sorted(succ[n]):
            indeg[s] -= 1
            if indeg[s] == 0: q.append(s); q.sort()
    if len(order) != len(tasks): errs.append(f"F3 cycle among {sorted(set(ids) - set(order))}")
    return errs, order, succ


def mandatory(g):
    """Optional tasks are validated but excluded from CPM and simulation."""
    return {**g, "tasks": [t for t in g["tasks"] if not t.get("optional")]}


def cpm(g, order, succ):
    T = {t["id"]: t for t in g["tasks"]}
    order = [n for n in order if n in T]
    es = {}
    for n in order:
        es[n] = max([es[d] + T[d]["est_h"] for d in T[n]["deps"] if d in T], default=0.0)
    span = max(es[n] + T[n]["est_h"] for n in order)
    ls = {}
    for n in reversed(order):
        ls[n] = min([ls[s] for s in succ[n] if s in T], default=span) - T[n]["est_h"]
    crit = [n for n in order if abs(ls[n] - es[n]) < 1e-9]
    return span, es, ls, crit


def simulate(g, cap):
    """List scheduling: priority = longest remaining path; one running task per owner; global cap."""
    T = {t["id"]: t for t in g["tasks"]}
    succ = {k: [] for k in T}
    for t in g["tasks"]:
        for d in t["deps"]: succ[d].append(t["id"])
    memo = {}
    def tail(n):
        if n not in memo: memo[n] = T[n]["est_h"] + max([tail(s) for s in succ[n]], default=0.0)
        return memo[n]
    remaining = {k: len(T[k]["deps"]) for k in T}
    ready = sorted([k for k in T if remaining[k] == 0], key=lambda k: (-tail(k), k))
    running, busy, t, done, peak = [], set(), 0.0, 0, 0
    while done < len(T):
        started = True
        while started:
            started = False
            for k in list(ready):
                if len(running) < cap and T[k]["owner"] not in busy:
                    heapq.heappush(running, (t + T[k]["est_h"], k)); busy.add(T[k]["owner"])
                    ready.remove(k); started = True; break
        peak = max(peak, len(running))
        t, k = heapq.heappop(running); busy.discard(T[k]["owner"]); done += 1
        for s in succ[k]:
            remaining[s] -= 1
            if remaining[s] == 0: ready.append(s)
        ready.sort(key=lambda x: (-tail(x), x))
    return round(t, 2), peak


def check_log(path, g):
    """Replay an append-only JSONL event log; reject illegal state transitions."""
    state = {t["id"]: "todo" for t in g["tasks"]}; bad = []
    for i, line in enumerate(open(path)):
        e = json.loads(line)
        if e["to"] not in TRANSITIONS[state[e["task"]]]:
            bad.append(f"line {i+1}: {e['task']} {state[e['task']]}->{e['to']} illegal")
        else:
            state[e["task"]] = e["to"]
    return bad, state


if __name__ == "__main__":
    g, active = load(sys.argv[1], sys.argv[2])
    errs, order, succ = validate(g, active)
    res = {"graph_sha256": hashlib.sha256(open(sys.argv[1], "rb").read()).hexdigest(),
           "n_tasks": len(g["tasks"]), "active_skills": sorted(active), "errors": errs}
    if not any(e.startswith(("F2", "F3")) for e in errs):
        opt = [t["id"] for t in g["tasks"] if t.get("optional")]
        res["optional_excluded_from_cpm"] = opt
        g = mandatory(g)
        span, es, ls, crit = cpm(g, order, succ)
        anchor = dt.datetime.fromisoformat(g["freeze_utc"].replace("Z", "+00:00"))
        lf = lambda n: (anchor - dt.timedelta(hours=span - ls[n] - {t["id"]: t["est_h"] for t in g["tasks"]}[n])).strftime("%a %H:%MZ")
        res["latest_start_of_phase2_utc"] = (anchor - dt.timedelta(hours=span)).strftime("%Y-%m-%dT%H:%MZ")
        res["latest_finish_utc"] = {n: lf(n) for n in order if n in es}
        res["topological_order"] = order
        res["critical_path"] = crit
        res["critical_path_h"] = round(span, 2)
        res["slack_h"] = {n: round(ls[n] - es[n], 2) for n in order if n in es and ls[n] - es[n] > 1e-9}
        res["total_work_h"] = round(sum(t["est_h"] for t in g["tasks"]), 2)
        res["makespan_by_cap"] = {c: dict(zip(("makespan_h", "peak_parallel"), simulate(g, c))) for c in range(1, 8)}
    if "--log" in sys.argv:
        bad, state = check_log(sys.argv[sys.argv.index("--log") + 1], g)
        res["log_violations"] = bad
    json.dump(res, sys.stdout, indent=1)
    sys.exit(1 if errs or res.get("log_violations") else 0)
