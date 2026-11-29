# 09 — Architecture G: CPU and Runtime Optimization

## Runtime envelope

Official challenge constraints:
- Build: 4 CPUs, 8 GB memory, 10 minutes; network allowed only from listed public sources.
- Run: no network, 2 CPUs, 4 GB RAM, 3 minutes for practice batch / 4.5 minutes final.
- User `nobody`, `HOME=/tmp`, read-only filesystem, empty 64 MB `/tmp`, at most 256 processes.
- Repository ≤20 MB.
- Stdout ≤2 MB and strict JSON only.
- Program runs three times for score; all valid.

Source: https://www.joinbuilders.org/buildathon/tracks/blast-radius

## Cost components

- **Build-time preparation:** build limit applies, but build CPU is not part of run score.
- **Runtime selector CPU:** every process's user+system CPU time from start to exit is added once to the batch score.
- **Simulated test execution:** comes from `tests.json` durations assigned to virtual workers; the selector does not execute those test processes to obtain the simulated makespan.

## Optimization levers

1. Generate permitted maps during build; do not re-run full tests at selector runtime unless justified.
2. Store compact integer IDs, sorted adjacency arrays and bitsets.
3. Parse each patch once.
4. Reuse immutable baseline indexes across commits within the single program process.
5. Avoid importing heavyweight packages at runtime unless necessary.
6. Avoid multiprocessing for analysis; two CPUs and actual CPU-time accounting make spawning costly.
7. Use deterministic JSON serialization.
8. Keep logs on stderr; no accidental debug output on stdout.
9. Bound caches and avoid unbounded per-commit retained objects.
10. Validate artifact version/checksum at startup; fallback on mismatch.

## Complexity targets (design objectives, not measured results)

Let:
- `P` be total bytes of patch text in batch;
- `V` be baseline graph nodes;
- `E` be baseline graph edges;
- `R_i` be reachable dependency edges from commit `i`;
- `Q_i` be size of selected test postings.

Potential runtime:
- diff parse: `O(P)`;
- changed-span lookup: `O(h log m)` using interval index for `h` hunks and `m` elements per changed file;
- graph traversal: `O(V_r + E_r)` for reached subgraph;
- candidate union: proportional to postings processed / bitset words;
- LPT: `O(|S_i| log |S_i| + |S_i| log k)` for each selected commit and at most eight workers.

Total memory should be bounded by compact baseline metadata plus temporary candidate bitsets and patches. Actual memory must be measured in the official container.

## Precompute vs runtime

Build-time artifacts may include official-named baseline-derived coverage/import/fixture maps. Candidate static AST/name indexes are plausible but their status beyond named maps must be clarified. The runtime should perform only patch-specific analysis, generic dependency traversal and candidate generation—not table lookup of prior patch outcomes.

## ARM64 versus amd64

The developer's MacBook M4 Pro is Apple Silicon. Local runs are useful for functional testing, but not authoritative for the official Linux/amd64 runtime. Prefer an amd64 native remote environment for final timing; QEMU emulation can distort performance and should not be the sole benchmark basis.

## Phase 2 experiment

Measure:
- startup CPU;
- per-patch parse CPU;
- index load CPU;
- candidate query CPU;
- serialization CPU;
- whole-container CPU;
- peak RSS;
- `/tmp` use;
- end-to-end batch wall time;
- output validity.

Record results for every commit and aggregate. Do not use simulated worker time as a proxy for selector CPU.
