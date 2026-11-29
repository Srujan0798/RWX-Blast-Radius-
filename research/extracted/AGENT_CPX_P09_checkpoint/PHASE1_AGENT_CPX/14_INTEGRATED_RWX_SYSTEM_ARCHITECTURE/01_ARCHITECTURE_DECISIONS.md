# 01 — Architecture Decision Register (P08)
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

**Evidence classes (P08 §15):**
- **VF** VERIFIED: an official source or our own reproducible experiment;
- **RS** RESEARCH-SUPPORTED: a paper or tool documentation;
- **AD** ARCHITECTURAL DECISION;
- **HY** HYPOTHESIS;
- **UN** UNRESOLVED;
- **RJ** REJECTED.

Every decision is AD unless noted. "Evidence" names what it rests on. All sources are in SOURCE_REGISTER; all experiments are in `evidence/`.

---
### D-49 PRIMARY = CPX-P (coverage + rules + T1 + tiers + widening + k-sweep packing; XC off)
- **Problem:** choose one primary architecture from P07 A–H and P08 options A–J.
- **Options:** pure file-level (A); static import (B); AST-only (C); a NameRTS port (D); coverage + rules (CPX-1); coverage + XC (CPX-1 + H).
- **Selected:** CPX-P (18 §3).
- **Evidence:**
  - coverage is explicitly allowed (S-174, VF);
  - function-level precision (P05 E-P5-2, VF);
  - runtime cost analogues: 0.01 s decode (E-P8-1) and ≈ 15 ms/commit analysis (E-P8-2), both VF in the sandbox and **not** amd64;
  - name-dependency safety (S-181/S-182) is RS on other projects.
- **Rejected:** A as primary, since it is a floor only. B as selector, because it misses 38/60 runtime files (P05, VF). XC by default, because it is not yet faithful (D-43).
- **Compliance:** baseline-derived maps only; no patch→failure data (14 C3).
- **Performance:** budget in 12 §3.
- **Unresolved:** UE-01, 02, 03, 05, 06.
- **Reconsider if:** X-02 shows primary misses that cannot be fixed as rule bugs (18 §5).

### D-50 BACKUP = CPX-B (no name graph, no def BFS; wider class/module rules)
- **Problem:** a simpler design that survives if the primary's least-proven parts fail.
- **Options:** file-level + run-all; CPX-B; primary minus T1.
- **Selected:** CPX-B (18 §4).
- **Evidence:** it uses only VF-backed evidence sources; it shares M1, M2, M8, M9, M10 with the primary.
- **Rejected:**
  - file-level as the backup: too costly. Run-all costs 36.8 s/commit on the sample (E-P8-3).
  - primary minus T1: T1 is cheap and is validated separately (X-06).
- **Compliance:** same as D-49.
- **Performance:** larger selections, size unmeasured (HY).
- **Unresolved:** the primary-vs-backup cost gap.
- **Reconsider if:** the backup also misses → widen those strata.

### D-51 Offline committed maps; the image clones sqlglot at the pinned commit and verifies the hash; no coverage at image-build time
- **Problem:** where Layer A runs.
- **Options:**
  1. run coverage during `docker build`;
  2. build offline and commit the maps;
  3. build at runtime.
- **Selected:** option 2, plus a source clone in the Dockerfile.
- **Evidence:**
  - S-186 (VF): the build may download only from PyPI, npm, Docker Hub, GitHub releases at a fixed tag, and sqlglot's repository at the pinned commit;
  - the repo limit is 20 MB, with "commit maps as plain files";
  - the final rebuilds every image.
  - A coverage run costs ≈ 103 s of test time plus coverage overhead (E-P8-3 sum, VF), within the build but non-deterministic.
- **Rejected:**
  - option 1: officially **permitted** (the build "may clone sqlglot at the pinned commit, install it and run its tests to make coverage or import maps", S-186 line 54, VF), so this is a design preference, not a compliance issue. It is rejected because timing and order variance would enter the scored image, and a 4-core, 10-minute build that fails when the final rebuilds every image costs the whole submission;
  - option 3: no time budget.
- **Compliance:** 14 C5/C7.
- **Performance:** zero build-time compute beyond the clone and compileall.
- **Unresolved:** UE-08.
- **Reconsider if:** GitHub clone failures are observed (R-55).

### D-52 Map format: zlib-compressed binary bitsets + compact JSON; no pickle, marshal or SQLite
- **Problem:** the artifact encoding.
- **Options:** JSON lists; pickle; marshal; SQLite; binary bitsets.
- **Selected:** binary (DS-1) + compact JSON for small maps.
- **Evidence (E-P8-1, VF):**
  - binary is 1.718 MB raw / 221,463 B zlib, decoding in 0.01 s CPU;
  - JSON lists are 12.13 MB raw / 487 KB zlib, decoding in 0.24 s CPU.
- **Rejected:**
  - pickle and marshal: unsafe or version-coupled, because marshal is not stable across Python versions;
  - SQLite: unneeded infrastructure (P08 §8).
- **Compliance:** plain files, readable by `nobody` (S-186).
- **Performance:** 12 §3.
- **Reconsider if:** decoding exceeds 5% of the budget on amd64 (X-04).

### D-53 Layered acyclic module graph L0–L5, stdlib only
- **Problem:** structure and no cycles (P08 §5).
- **Selected:** 03 §2; enforced by X-14 (AST import scan in CI).
- **Evidence:** design; checked mechanically.
- **Rejected:** framework or plugin registries.
- **Reconsider if:** never for cycles. Layering changes need an A1 ticket.

### D-54 Error policy: per-commit RUN_ALL line on internal error; FATAL → exit 2 with nothing on stdout; never print invalid JSON
- **Problem:** errors must not produce invalid output (P08 §13).
- **Selected:** 13 decision table.
- **Evidence:** the economics. Run-all is always a valid answer, and a miss costs 300 s per commit (kit README, S-186, VF), whereas an invalid line can fail the whole run.
- **Rejected:**
  - printing partial selections on error: a miss risk with unbounded cost;
  - silently skipping commits: invalid output.
- **Reconsider if:** official scoring changes.

### D-55 Correction of P07's "T3 cap" (cost(S) ≤ cost(ALL)); replaced by the widening ladder + superset guard, framed by Δ/300 (300 s miss penalty, S-186)
- **Problem:** P07 proposed capping uncertain selections at run-all cost. With an optimal packer, any subset already costs ≤ run-all, so the cap never binds. With LPT, a subset can be packed worse than the full set.
- **Selected:** the L1/L2/L3 ladder (09) + the packer's superset guard (11).
- **Evidence:** E-P8-3 (VF), 0/2000 LPT superset anomalies in sampling; the guard is cheap insurance. The economics framing: a widening is worth it when the miss probability exceeds Δcost/penalty. The measured median premium of 34,214 ms implies break-even p = 0.114 (E-P8-3 + the 300 s penalty, S-186).
- **Status:** P07 erratum, recorded in DECISIONS as a correction rather than overwriting P07.
- **Reconsider if:** the penalty constant changes.

### D-56 Zero-ms fill and slack fill
- **Problem:** idle worker capacity.
- **Selected:** add the 94 zero-ms tests when they are relevant, and an optional slack fill from L1 users within the existing makespan (11).
- **Evidence:** E-P8-3: 94 zero-ms tests; slack quantiles 0 / 0 / 14,178 ms. These add safety at no makespan cost.
- **Unresolved:** UE-02.
- **Reconsider if:** the scorer turns out to charge for test count rather than makespan (re-read SCORING.md at G3).

### D-57 P07 erratum: "≈ 26k unique bitsets" → 6,958 line-level, 2,414 function-level
- **Problem:** P07 misread a `line_bits` row count as unique bitsets.
- **Evidence:** E-P8-1 (VF), recomputed from `/tmp/br/cov.db`.
- **Effect:** the map is smaller than P07 assumed. No design change.
- **Status:** recorded as a correction; P07 text is preserved.

### D-58 Module-level and class-level coverage lines are not used as selection evidence
- **Problem:** import-time lines execute for every test that imports the module, so coverage over them is uninformative and causes false precision.
- **Selected:** for class/module-level edits use R2: readers ∩ executed, plus import-time widening to `users(C)`.
- **Evidence:** E-P8-1 (VF), 18,721 hits only in the empty context (import time).
- **Reconsider if:** per-test import contexts become available (they are not, under pytest's single process).

### D-59 Two repositories + export allowlist
- **Problem:** no dev infrastructure in the product (V2/P08 §11).
- **Selected:** `rwx-dev` (private) and `rwx-blast-radius` (public submission), linked only through `export_submission.py`'s allowlist (15).
- **Rejected:** one repo with `.dockerignore`, since a leak there is one mistake away.
- **Reconsider if:** official rules require a single history.

### D-60 Unmapped tests are always included
- **Problem:** tests absent from the maps.
- **Selected:** always include them.
- **Evidence:** 6 tests, 0.494 s locally (VF, sandbox).
- **Reconsider if:** their cost grows above 1 s (X-11).

### D-61 Entrypoint `python -I -B /app/selector/main.py` + compileall at build + explicit `sys.path`
- **Problem:** startup isolation and speed.
- **Evidence:** S-190 (VF): `-I` isolates from the environment and user site, and `-B` suppresses bytecode writes, matching the requirement that files be readable by `nobody`. E-P8-2: `python -I -S -c pass` takes 0.008 s.
- **Reconsider if:** the base image changes.

### D-62 No multiprocessing in the selector
- **Problem:** whether to parallelise analysis.
- **Evidence:** E-P8-2: 0.44 s CPU for 30 commits in total. Process start-up and pickling would exceed the savings (HY, unmeasured). The user rule says not to assume maximum parallelism.
- **Reconsider if:** X-04 shows more than 5 s analysis for 90 commits on amd64.

### D-63 Agent ownership (16) and the DAG (17), validated by `taskgraph.py`
- **Evidence:** E-P8-4 (VF): 0 errors; critical path 19.5 h; cap-3 makespan 21.0 h vs 20.5 h available. Hour estimates are HY.
- **Mitigation:** 17 §3.
- **Reconsider if:** actual progress at G1 deviates by more than 2 h.

### D-64 Wall-clock safety valve (120 s → RUN_ALL for the remaining commits), an exception to D-13
- **Problem:** D-13 bans runtime timing as a selection input. A runaway analysis, however, risks the whole run.
- **Selected:** the valve, used only for error containment. It never changes a selection to anything narrower.
- **Evidence:** the run limit is 3 minutes for the whole batch in practice and 4.5 minutes in the final (S-186 kit README line 56, VF). The miss penalty is 300 s per commit (S-186 line 22, VF).
- **Unresolved:** UE-09, A2 review at G1.
- **Reconsider if:** X-04 shows that worst-case analysis is far below 120 s on amd64 (keep it anyway as insurance).
