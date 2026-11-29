# 05 — Runtime Execution Pipeline (Layer B)
Agent CPX · P08 v1.0 · 2026-11-21 · RWX — BLAST RADIUS

## 1. Official runtime envelope [VF unless marked]
| Constraint | Value | Source |
| --- | --- | --- |
| invocation | the image's CMD with no arguments | kit Makefile `docker run $(RUN_FLAGS) $(IMAGE)` (S-186 set) |
| inputs | `/data/commits/<id>.patch` (ro), `/data/tests.json` (ro); "Each stands alone: none builds on another" | kit README (S-186) |
| CPU / memory | 2 cores, 4 GB (swap = memory) | track page (S-174), Makefile |
| wall | 3 min whole batch practice; 4.5 min final (≈ 1.5× commits) | S-174, S-186 |
| network | none | S-174 |
| filesystem | read-only; `/tmp` 64 MB tmpfs, empty at start | S-186, Makefile |
| user | 65534 (`nobody`), `HOME=/tmp`, ≤ 256 pids, caps dropped, no-new-privileges | Makefile, S-186 |
| stdout | answers only, ≤ 2 MB; logs to stderr | S-186 |
| score | busiest worker + 2 s per worker + 300 s per commit with a missed failing test + CPU seconds used; median of 3 runs | S-186, SCORING.md (S-173) |

## 2. Entrypoint [AD D-61]
```dockerfile
ENV PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
CMD ["python", "-I", "-B", "/app/selector/main.py"]
```
- `-I` ("isolated mode … implies -E, -P and -s"; `sys.path` contains neither the script's directory nor user site-packages, and `PYTHON*` variables are ignored, S-190) [VF]. Because `-I` drops the script directory, `main.py` inserts `/app` explicitly into `sys.path` before importing `selector.*`.
- `-B` (no `.pyc` writes, S-190) [VF] keeps the run quiet on the read-only filesystem. Bytecode is precompiled at build (`compileall`) so imports do not recompile.
- `PYTHONHASHSEED` has no effect under `-I` (ignored, S-190). Determinism therefore comes from sorted iteration, not from the hash seed (D-13). It is kept in the ENV only for dev runs without `-I`.

## 3. Batch sequence
```mermaid
sequenceDiagram
  participant D as M0 driver
  participant E as M1 env
  participant S as M4 maps
  participant K as M8 pack
  participant G as M10 guard
  participant O as stdout
  D->>E: load_environment(/data, /app)
  E-->>D: Environment (catalog, commits, mode)
  D->>S: MapStore.open (lazy) [skipped in DEGRADED_NO_MAPS]
  D->>K: runall_assignment(catalog)
  K-->>D: Assignment ALL (cost_ms, k)
  loop each commit, sorted by id
    D->>D: pipeline(ref) inside try/except
    Note over D: M2 parse, M3 analyze, M5 propagate, M6 select, M7 decide, M8 schedule, M9 serialize
    D->>G: check_line(line)
    alt line valid
      D->>O: append line
    else any exception or GuardError
      D->>G: fallback_line(commit, ALL) and diag to stderr
      D->>O: append fallback line
    end
  end
  D->>O: write buffer once, flush
```

## 4. Per-commit pipeline (one commit, independent of all others)
| Step | Module | Work | Output | Typical CPU (plan; measured analogue) |
| --- | --- | --- | --- | --- |
| 1 | M2 | read bytes; split per file; parse hunks | ChangeSet | < 1 ms (E-P8-2: below clock resolution for 30 patches) |
| 2 | M3 | apply hunks to pre-image; `ast.parse` pre/post of touched `.py`; region mapping; T1 check (`compile` only if AST-equal) | ChangeAnalysis | ~5–20 ms (E-P8-2: 0.44 s for 30 commits with both parses, dump and compile always) |
| 3 | M5 | rule evaluation, BFS, bitset ORs | ImpactEvidence | ≤ 5 ms (plan, X-04) |
| 4 | M6 | translate + reasons + unmapped | Candidate | ≤ 2 ms (plan) |
| 5 | M7 | tier → decision; widen; compare with run-all cost | Selection | ≤ 2 ms (plan) |
| 6 | M8 | k-sweep pack + fills + guard | Assignment | ≤ 10 ms worst case (plan; E-P8-3 ≈ 1 ms per random subset including the k-sweep) |
| 7 | M9 + M10 | serialize + check_line | bytes | ≤ 1 ms |

## 5. Modes chosen by M1
| Mode | Trigger | Behaviour for every commit |
| --- | --- | --- |
| FULL | maps and source verified | the pipeline above |
| DEGRADED_NO_MAPS | map missing, corrupt, or stale (UE-07) | RUN_ALL for every commit. T1 is **not** allowed, because its condition 4 (`source_readers`) needs the fixture map. Simple and safe; costs ≈ 36.8 s per commit on the sample `tests.json` (E-P8-3). |
| DEGRADED_NO_SOURCE | `/app/sqlglot` missing or hash mismatch | no apply/AST possible → RUN_ALL for every commit (always valid and safe) |
| FATAL | tests.json absent or unusable | exit 2, nothing on stdout, diagnostic on stderr (13 §4) |

## 6. Concurrency [AD D-62]
- **Single process, single thread** for the primary design. CPU seconds are charged whether or not they run in parallel, so parallelism would reduce wall time only. Wall time is not binding: the plan is ≪ 60 s against a 180 s limit.
- No `multiprocessing`, which avoids pid and `/tmp` use and fork-time copy costs.
- The optional XC variant (K22) would use at most 2 forked children (2 cores) and ≤ 32 MB of `/tmp` overlay (D-43/D-44).

## 7. Determinism contract
The same inputs must give byte-identical stdout, verified over 5 runs in X-10.
- No clock reads affect decisions (the 13 §5 safety valve aside).
- No RNG.
- All dict/set iteration that reaches output is sorted.
- Bitset expansion runs in index order.
- Ties in packing are broken by (load, worker index, test number).
