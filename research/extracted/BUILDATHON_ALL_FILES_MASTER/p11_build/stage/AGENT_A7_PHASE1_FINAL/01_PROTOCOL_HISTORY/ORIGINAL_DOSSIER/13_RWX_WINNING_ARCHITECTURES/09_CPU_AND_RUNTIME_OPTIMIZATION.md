# 09 — CPU AND RUNTIME OPTIMIZATION (THRIFT DISCIPLINE)

P07 FILE 09 | AGENT A1 | 2026-11-21 | Refined §10 (first list Architecture-G direction). THRIFT is a
cross-cutting discipline, not a selector: it decides where engineering complexity pays off by pricing
every runtime second against the simulated seconds it can save.

---

## 1. The accounting truth (VERIFIED FACT)

`total = simulated + CPU`, CPU = user+system of EVERY process in the container, start→exit, µs
precision; the BUILD is free. Structural conclusion (P02 consequence 5, re-affirmed): **build-time
precomputation is the only place where compute is free; every runtime cycle is score.**

## 2. Budget arithmetic (TECHNICAL INFERENCE, explicit assumptions)

| Scenario | simulated est. | CPU cap | CPU share | Verdict |
| --- | --- | --- | --- | --- |
| Aggressive INTEGRAL, clean batch | 150–250 s | ≤ 10 s | 4–6% | comfortable |
| INTEGRAL + heavy artifacts | 150–250 s | 20 s (hard cap) | 8–13% | acceptable, never exceed |
| SENTINEL backup | 300–400 s | ≤ 10 s | 3% | trivial |
| Any selector + runtime test execution | — | unbounded | — | REJECTED (charged; contract-risk; H-03/R-H3) |
| Runtime call-graph construction per commit | — | tens of s | — | REJECTED: must buy > its own seconds to pay |

Per-commit wall budget: 4.5 min / ~60 commits ≈ 4.5 s (H-B1 batch estimate). Target per-commit CPU
≤ 0.15 s. Container: 2 cores, 4 GB, read-only disk, /tmp 64 MB (fresh each run), user nobody,
≤256 processes, stdout ≤ 2 MB, no network.

## 3. Where the CPU actually goes (and the fixes)

| Cost center | Naive cost | THRIFT design |
| --- | --- | --- |
| tests.json parse (once) | ~10–30 ms | stdlib json once at startup; numbers cached as int arrays |
| Map/artifact load | 50–200 ms each if JSON bloat | columnar compact binary + dict-of-int-lists; target total load < 0.5 s |
| Patch parse (60 patches) | ~1–3 ms each | single tokenizer pass, unified-diff only; no regex backtracking |
| Changed-file re-parse (ast) | ~1–5 ms/file | only changed files; skipped entirely if no .py changed |
| Checksum lookups | µs | precomputed per-element hashes; runtime only queries |
| Graph reachability | ms | reverse-index BFS over int arrays; no object graph |
| Scheduling | µs–ms | integer LPT (file 08) |
| Output | ~10 KB/commit | single buffered write; UTF-8; newline discipline |

Aggregate estimate: ≤ 2–4 CPU s per 60-commit batch for the full INTEGRAL stack — an order inside
the 10 s target (E-16 measures the real number; TECHNICAL INFERENCE until then).

## 4. Compact data-structure rules

- Ints over strings everywhere at runtime (test numbers, element ids interned at build).
- Python `int` bitsets for set union/dedupe (1,620 tests → 203-byte integers; union is one OR).
- No per-commit object churn beyond a few dicts; no pandas/numpy dependency in the product
  (D-020 whitelist: stdlib + unidiff only).
- Artifacts mmap-friendly layout; total store ≤ 10 MB (budget 20 MB) so page cache warms instantly.
- Startup: load all artifacts ONCE, share across commits (the batch is one process run).

## 5. Process and environment discipline

- ONE process; zero subprocesses (also avoids the 256-process ceiling entirely).
- No writes except ≤ a few KB of /tmp scratch (64 MB cap); artifacts are read-only image files,
  mode readable by `nobody` (kit README's explicit trap).
- Logs → stderr ONLY (stdout discipline is a validity gate, not a style choice).
- Fail-safe emission: any unexpected exception mid-batch → emit full-suite plans for all remaining
  commits (valid output beats a crash: a `missing_commit`/partial stdout invalidates ALL 3 runs —
  02_SCORING_MATHEMATICS boundary table). Implemented in the emitter (file 13 §4).

## 6. Trade-off table: preprocessing vs runtime vs quality (refined §10 final question)

| Design choice | Build cost (free) | Runtime CPU | Selection quality | Verdict |
| --- | --- | --- | --- | --- |
| L1 coverage map | 1 labeled run | ~0 | file-granularity safety | KEEP |
| AN[t] name sets | same run | ~0 | enables L2 reachability | KEEP (drop to per-file aggregates if E-16 breaches) |
| Bytecode checksums | compile pass | ~0 | precise changed elements + import-safety rule | KEEP |
| Probed critical pruning (H-10) | probed run | ~0 | +10–20pp skipping (paper band) | OPTIONAL, feasibility-gated (E-03) |
| Runtime AST re-parse | — | ms/file | import-safety proof | KEEP (cheap insurance, 07 §4) |
| Runtime deep analysis (live call graph, per-commit bytecode recompute) | — | seconds | marginal | REJECT |
| 8-worker fan-out emulation at runtime | — | process storm | zero | REJECT (scheduling is arithmetic, not execution) |

**Where complexity pays off**: anything movable to build time; anything purchasable with build CPU
that removes runtime ambiguity (AN[t], checksums, trigger audit). **Where it does not**: runtime
generality (per-commit graph rebuilds), framework indirection, speculative layers without ablation
evidence. The best solution may be smaller than the most complex one (17 §).

## 7. Self-challenge and rejection conditions

Strongest counterargument: CPU thrift can silently degrade safety — e.g., replacing JSON artifacts
with a custom binary format risks a deserialization bug that misreads a map → wrong selection →
miss; the 10 s target must never pressure correctness. Mitigation: artifact format carries a magic
header + version + row-count checksums; a failed integrity check at startup → fall back to
full-suite plans (defensive mode) rather than guess. Rejection conditions: E-16 CPU > 20 s →
downgrade artifacts (drop AN[t] to file-level); any artifact-integrity incident → format rollback.
Phase 2 validation: E-16 (CPU measurement), E-19 (batch-scale dry run under wall-clock).
