# 15 — PRODUCT-TIME BOUNDARY

P06 FILE 15 | AGENT A1 | 2026-11-21 | Protocol Section 12B executed: the second required diagram - how
the submitted RWX solution operates inside the competition's constrained runtime - plus the boundary
crossing register. This file extends P04 file 10 (the Mode-7 wall) with P05 research deltas; the wall
itself does not move.

## 1. Diagram A - PRODUCT-TIME (what the scored container runs)

```
OFFICIAL RUN (x3 scored, per submission; final: x5 after cutoff)
docker: --platform linux/amd64 --network none --cpus 2 --memory 4096m
        --memory-swap 4096m --pids-limit 256 --read-only
        --tmpfs /tmp:rw,size=64m,mode=1777 --cap-drop ALL
        --security-opt no-new-privileges --user 65534:65534 --env HOME=/tmp

  /data/commits/*.patch ──> selector.py (single process, stdlib + unidiff 1.0.1)
                               |  1. parse patch -> changed files
                               |  2. consult PRECOMPUTED MAPS (plain files):
                               |       G2 file->tests coverage inversion (primary)
                               |       G1 module import closure (backstop)
                               |       G5 fixture map
                               |       (optional) G4 symbol refinement
                               |  3. union -> per-commit selection
                               |  4. fail-safe: file outside tracked universe
                               |       -> full-suite-or-superset for that commit
                               |  5. no-impact gate (all layers empty, calibrated)
                               |  6. LPT pack across <= 8 workers (adaptive k*:
                               |       full-suite k*=4 vs k=8 verified P05;
                               |       small patches k*=1; worker fee 2 s each)
                               |  7. emit ONE JSON line per commit (stdout only;
                               |     stderr allowed; stdout <= 2 MB)
                               v
                          scorer: 3-minute batch wall budget (final 4.5 min);
                          CPU-seconds charged per microsecond; miss = +300 s/commit

  REPO (<= 20 MB, MIT, public until results): selector.py + maps + Dockerfile
  (FROM python:3.13-slim INDEX digest, no cache mounts) + requirements.lock
```

## 2. Diagram B - the boundary (what crosses, what never does)

```
 DEVELOPMENT TIME (files 01-14 of this dossier)          PRODUCT TIME (above)
 -------------------------------                          ----------------------
 Council / AG-1..AG-7 ................. NO CROSSING (nothing agent-like ships)
 Skills / plugins / MCP ............... NO CROSSING
 Harness / hooks / just / CI .......... NO CROSSING (dev-only machinery)
 Research papers / experiments ........ CROSS AS ALGORITHMS ONLY
                                        (Ekstazi closure, LPT bound, P05 static core -
                                        re-implemented from papers, zero vendored code
                                        per D-028; derivation chains documented)
 coverage.py / grimp .................. CROSS AS BUILD-TIME TOOLS ONLY
                                        (maps are PRECOMPUTED during the free build;
                                        libraries never ship in the decision path)
 Maps (G2/G1/G5[/G4]) ................. CROSS AS DATA (plain files, <= 20 MB total
                                        WITH code; derived from the PINNED COMMIT
                                        eb11aec only - permitted artifact classes)
 unidiff 1.0.1 ........................ CROSS AS CODE (the sole product dependency)
 Memory / ledgers / OTel .............. NO CROSSING (audit evidence lives in the repo
                                        as provenance docs, not runtime state)
```

## 3. Precomputed vs live (which dependencies are precomputed)

| Artifact | When computed | Where it lives at run time |
| --- | --- | --- |
| G2 coverage inversion (per-test x file) | free BUILD phase (networked, 4 CPU / 8 GB / 10 min) via coverage.py dynamic_context | plain file in repo |
| G1 import closure | build (grimp/modulefinder) | plain file |
| G5 fixture map | build (pytest fixture scan) | plain file |
| G4 symbol refinement (optional) | build (ast/PyCG-class static only; NEVER a safety mechanism - 69.9% recall) | plain file |
| Patch parse | LIVE per commit (patch arrives at run) | - |
| Selection decision | LIVE (set lookups + closure + LPT in integer ms) | - |

## 4. External services never required

At product time NOTHING external is contacted: no network (--network none), no LLM/API calls, no
package downloads (deps installed at build from PyPI), no telemetry, no time-based heuristics (3 runs
must agree). Development-time conveniences (research endpoints, OTel collectors, leaderboards,
council models) are never referenced by product code.

## 5. Restrictions enforced (compliance control register, P04 C-1..C-12 + P06 deltas)

| # | Control | Enforcement point |
| --- | --- | --- |
| C-1 | Banned tables (patch->tests, edit-kind->tests lookups): every map derives from the pinned-commit analysis (coverage/imports/fixtures - permitted classes); selection computed LIVE from the patch | derivation chain in RULE_PROVENANCE; AG-4 review; hook grep |
| C-2 | "Top entries are read" audit: documented derivation for every baked constant; no answer-derived tuning | g4 review + P10 red team |
| C-3 | Independent implementation (same-repo DQ rule) | zero competitor code; P03 read-only rule |
| C-4 | MIT release; no GPL/LGPL/AGPL ship | whitelist (D-020); license check at g4 |
| C-5 | stdout discipline: JSON lines only, <= 2 MB, no library prints, BOM safety | hook format rules 1-8 + CI check |
| C-6 | Determinism across 3 scored runs: no timing heuristics, no races, no /tmp persistence (64 MB tmpfs, emptied per run) | CI byte-identical x3 test |
| C-7 | CPU thrift is score: single process, set lookups, LPT in integer ms, lazy map load, no subprocesses | py-spy budget check at g3; CI profile smoke |
| C-8 | 64 MB tmpfs / read-only disk / 256 pids | CI RUN_FLAGS fail-mode tests (P04 file 09 checklist) |
| C-9 | No runtime network | --network none; nothing fetches; maps committed |
| C-10 | 20 MB repo cap, no submodules/LFS | CI size audit |
| C-11 | Final = unseen commits + broader kinds + 4.5 min: fail-safe superset rule for blind-spot files; adaptive k* (P05: k*=4 full-suite vs k=8; k*=1 small patches) refutes always-8; empty-plan gate uses the /2 safety factor | mutant kinds >= 10 at g3; T5 robustness selection |
| C-12 | Finals rebuild from nothing: digest-pinned base, uv lock, no cache mounts | CI rebuild-from-scratch test; digest re-verify at freeze |

P06 delta to C-7: the decision path must ALSO respect the calibrated no-impact gate (P05 09 file:
empty-plan risk 12.3% -> /2 factor) and the marginal-gain rule T/(k(k+1)) > 2 for k selection - both
implemented as integer-ms arithmetic, no new dependencies.

## 6. Dev-time vs product-time validation (protocol Section 12 requirement)

Crossing-the-wall test - a dev-time capability may enter the product ONLY with written answers to all
four (default: NO):
1. NECESSITY: measured score delta on replay (ledger rows, not estimates).
2. PERMISSION: permitted artifact class under the rules (pinned-commit derivation, MIT license).
3. COST: CPU microseconds + MB + determinism impact inside the run envelope.
4. AUDIT: derivation chain documentable in RULE_PROVENANCE.

Both layers are validated separately and never conflated: dev-time validation = gates g0-g6 + loop
acceptance + CI; product-time validation = official RUN_FLAGS replay + official practice feedback +
finals-rebuild simulation. Development productivity (tokens, agent hours, council sessions) NEVER
appears as a product argument - the product is judged on simulated seconds, CPU seconds and misses
only.

## 7. The one-sentence wall

Everything in this dossier exists to produce four artifacts that survive g4 - selector.py, the maps,
the Dockerfile, and their provenance - and NOTHING else crosses the wall.
