# 07 — GRAPH ENGINEERING MAP FOR RWX

**Full document (seat A5): `/workspace/verify/graph_engineering_map.md` (38 KB)**, which builds a real coverage→graph instrument, runs it over the 30 practice commits, and **measures** what each candidate graph is worth.

## 7.1 The verdict table (A5's, condensed)

| Graph | Nodes · Edges | Cost to build | Measured value | Verdict |
|---|---|---|---|---|
| **Fixture dependency graph** | fixture file → pytest function | **20 min** | 15 → 5 misses; **−2 980 s** | **the best value in the project** — we have it |
| **Change-impact layer 2 (line → scope)** | line → enclosing scope, via the symbol index | **1 h** | enables scope-level precision; enables the import-time edge | **have it** |
| **Import-time state edge type** | class/module definition → its readers → their tests | **2–3 h** | 5 → 4 misses; **−300 s** | **adopt (P8e)** |
| **Test-execution graph** (fork + `sys.monitoring`) | test → executed line, **including child processes** | 3–4 h (optimizer file) / 6 h (whole suite) | 4 → 0–1 misses; **−1 200 s** | **the highest ceiling and the riskiest** — our `poolfix.py` is the cheap substitute |
| **Import graph** | module → module | 75 min | **0** — selects everything | **REJECTED** (measured: 4524 s) |
| Coverage graph (test → line) | test → executed source line | 36–40 min | the backbone | **have it** |
| Source-file graph | file → file | substrate | needed by the above | have it |
| Symbol graph (def → use) | symbol → reading scope | 1 h | enables the reader refinement | **have it** |
| Agent task DAG | task → dependency | minutes | keeps the fleet coherent | have it |

## 7.2 What A5 measured that we had not

**The child-process blind spot, quantified.** A5's independent instrument reproduces our pre-fix state and attributes the misses precisely: of the remaining misses, **3utz contributes 13, 2jrq 5, ary6 3 and rszg 1** — and **all four come from `tests/test_optimizer.py`**, whose work runs in a spawned child process. That is our Trap 1, independently confirmed from the other direction.

**And the consequence, stated as A5 states it — and it is the sharpest line in the whole dossier:**

> "even 1 miss costs 300 s, so the leaderboard's best scores imply **0 misses and a very tight selection**; the competitive goal is therefore not 'few misses' but **exactly the failing set, every time**."

**A5's sequencing recommendation:** land the cheap, measured items first (fixture graph, then layer 2, then the import-time edge type), and **attempt the fork/`sys.monitoring` re-map only with ≥ 6 hours of slack before the cut-off**. If it does not land, the submission is still strong.

## 7.3 The import-time state edge type — the node/edge definition

| | |
|---|---|
| **Nodes** | class attributes and module globals of the pinned tree (one per definition site) |
| **Edges** | *defines* (definition → the scope that reads it) and *reads* (the read site → the definition) — plus a **value edge** carrying the value at the pinned commit |
| **Direction** | definition → reader scope |
| **Weight** | 1; the value edge carries the fingerprint |
| **Construction** | a build-time pass that imports the pinned tree and fingerprints every class attribute and module global; a run-time pass that re-imports the *patched* tree and diffs the fingerprints |
| **Storage** | one fingerprint file per module — the same per-file split we already use |
| **Computation** | the import cost of the patched modules (small: sqlglot imports in ~1 s) |
| **Accuracy benefit** | catches **class-body, decorator and metaclass changes that line coverage cannot see** — because those lines execute at *import* time, before any test runs |

**Why this is sound, and why it is a *dependency* claim:** the edge says "these
tests read this attribute", not "this patch breaks these tests". It is a map
built from the pinned commit, exactly as the rules permit.

## 7.4 Our maps: storage and compute cost, and why the per-file split is right

| Artefact | Raw | Shipped | Load cost at run time |
|---|---|---|---|
| coverage map (all lines) | 87.5 MB | **1.13 MB gzipped**, split **one file per source file** (181 files) | only the 1–3 files a patch touches |
| symbol index (scopes, def→use, statement-start) | 4.1 MB | **0.73 MB gzipped** | one file |
| repo model (enums, `__eq__` classes, members) | 0.4 MB | **0.10 MB gzipped** | one file (precomputed, not scanned — that change took CPU from 6.2 s to 1.8 s) |
| fixture map, dialect map | small JSON | ~15 KB each | two files |

**Why the split is right:** the raw line map is 87.5 MB; decoding it at start-up
cost **1.45 s of CPU** (measured, over a NAS-backed filesystem). Split per file,
we decode only what a patch touches. **CPU seconds are scored**, so this is
worth ~1.4 s of the final score — about 1.4 tie-band widths.

## 7.5 The graphs we must never build

| Graph | Why not |
|---|---|
| **Full import-graph reachability** | measured **4524 s** and *still misses* — sqlglot's import graph is far too dense; the cost is 48× the oracle for no recall gain |
| **A learned/ML impact model** | a flat per-commit penalty makes ranking worthless |
| **A whole-file dependency graph at file granularity** | 451.4 s at one worker — 4.8× the oracle for zero extra recall |
| **A query-level fixture graph beyond what the AST gives** | the AST-derived map already reaches per-test granularity for 20 min of work |
| **A graph over the *practice* commits** | that is memorisation — prohibited, and worthless |
