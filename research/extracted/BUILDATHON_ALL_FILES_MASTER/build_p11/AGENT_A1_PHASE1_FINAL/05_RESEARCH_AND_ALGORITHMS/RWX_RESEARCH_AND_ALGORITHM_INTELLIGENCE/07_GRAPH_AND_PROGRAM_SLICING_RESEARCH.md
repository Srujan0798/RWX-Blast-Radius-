# 07 — GRAPH ALGORITHMS AND PROGRAM SLICING RESEARCH (RESEARCH AREA E)

P05 FILE 07 | AGENT A1 | 2026-11-21 | Sources: R024–R033, R039; scale arithmetic code-verified (scripts/p05_math_check.py).

## 1. Candidate graph designs A–J (protocol §7 list)

| ID | Graph | Nodes | Edges | Directed? | Edge semantics | Construction | Reachability procedure | Memory | Processing | Incremental update | Accuracy implications |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | File dependency graph | files | file→file dep | yes | "changing target may affect source" | imports + observed coverage union [R006/R012] | reverse BFS from changed files | O(files) | O(V+E) per patch | re-derive touched files | Coarse; import collapse inflates [03 §1.2] |
| B | Import graph | modules | import edge (incl. parent `__init__`) | yes | static import scope | AST/bytecode parse [R012 REPO] | transitive closure precomputed | small | O(V+E) | append-only | Over-approximate; misses dynamic imports (handled as trigger) |
| C | Symbol-definition graph | names→def sites | def edges | bipartite | name labels elements | bytecode co_names + tree-sitter [R012] | with D below | small | DFS | reparse changed files only | Same-name collisions over-approximate unless class/file-constrained |
| D | Symbol-usage graph | elements→names | use edges | bipartite | element references name | bytecode hasname filter [R012] | alternate with C | small | DFS | same | Missing edges only from unmodeled constructs (enumerate + trigger) |
| E | Bipartite code-element/name graph | C∪D union | Def+Use | bipartite | NameRTS graph | full NameRTS static core [R012] | work-stack DFS with class gate | O(V+E) | ms at our scale | checksum-diff re-extraction | 44–48% skipping band achievable build-time [R012 rq3] |
| F | Test/code coverage graph | tests×files (or ×lines) | covered-by | bipartite | test executes element | coverage.py dynamic_context [R022 DOCS] | direct lookup via reverse index | largest but compressible (line_bits) | O(1) lookup | rebuilt each build | Empirical; ~23% escape at coarse granularity [R011] |
| G | Test/fixture graph | tests×fixtures | uses | bipartite | fixture execution dependency | pytest fixture scan + conftest [R012] | BFS over fixture chain | tiny | BFS | rebuilt each build | conftest changes → directory-level expansion |
| H | Combined dependency graph | union A–G | union | mixed | union semantics | build-time composite | single reverse-reachability | moderate | ms | rebuilt each build | Union = over-approximation (safe direction) |
| I | Program slicing graph | statements/PDG | data+control deps | yes | "affects value at point" | def-use chains (SSA à la Scalpel [R017]) | slice = reachability [R024/R025] | large at line granularity | build-time only | costly | Precision illusion in Python (aliasing); build-time refinement only |
| J | Incremental change-impact graph | elements | impact edges | yes | "change propagates" | derived closure of H | reverse reachability from patch | moderate | ms | refresh at build | Our actual runtime object |

RWX choice: runtime uses J (precomputed closures + reverse indexes); H/E/F are its build-time sources. A and B are the conservative base; E adds the name precision; F adds the observed-behavior identity; G guards pytest semantics; I stays build-time (if at all).

## 2. Algorithms (verified canonical records)

- **DFS/BFS reachability**: O(V+E) per query source; with reverse indexes, per-patch cost is proportional to the patch's fan-out. Trivially fits our CPU budget (06 §5).
- **SCC — Tarjan 1972** (SIAM J. Comput. 1(2):146–160, DOI 10.1137/0201010 [METADATA]): O(V+E); contract SCCs before closure computation to make graphs DAGs for cheaper closure and stable indexing.
- **Transitive closure O(V³)**: Warshall (JACM 9(1):11–12, 1962, DOI 10.1145/321105.321107) / Floyd (CACM 5(6):345, 1962, DOI 10.1145/367766.368168) [METADATA]. Not viable in pure Python at our scale — but neither needed (bitset variant below).
- **Bitset/bit-parallel closure**: represent each node's successor set as a machine-word bitset; closure ≈ O(V·E/w). Canonical anchor: SCC-based closure algorithms (Nuutila, IPL 52(4):207–213, 1994, DOI 10.1016/0020-0190(94)90128-7 [METADATA + TLDR: one graph scan, no unnecessary partial successor sets]); MEMTC (Discrete Applied Math, 2001, DOI 10.1016/s0166-218x(00)00304-8 [METADATA]). The commonly quoted Helsinki 1995 dissertation could NOT be verified — cite IPL'94 instead (correction logged). 3k×3k bits ≈ 1.1 MB — fits even the 64 MB /tmp.
- **Incremental reachability**: Italiano (TCS 48:273–281, 1986, DOI 10.1016/0304-3975(86)90098-8) maintains digraph reachability under arc insertion; fully dynamic TC (Demetrescu & Italiano, FOCS 2000, DOI 10.1109/sfcs.2000.892126) breaks the O(n²) barrier but is complex. The commonly quoted "amortized O(n) per insertion" wording is UNVERIFIED in accessible records — flagged. Practical verdict at our scale: **full rebuild each build (free) beats incremental machinery**; runtime never mutates the graph (patch applies to a fixed pin), so incremental updates are unnecessary by construction.
- **Reverse dependency indexes**: adjacency inversion + direct lookups; the workhorse for per-patch queries; O(1) file→tests, O(fan-out) element→tests.

## 3. Program slicing (concept donors, not runtime machinery)

- **Weiser 1984** (IEEE TSE SE-10(4):352–357, DOI 10.1109/TSE.1984.5010248 [METADATA; S2 1,205 citations]): static slice w.r.t. point+variables = statements that can affect those values; dependence representation on the flow graph. Full-text algorithm details UNVERIFIED (record verified).
- **Horwitz, Reps, Binkley 1988** (PLDI '88, pp. 35–46, DOI 10.1145/53990.53994 [METADATA + TLDR]): system dependence graph extends PDGs to procedures; slicing = graph reachability; **summary edges** precompute transitive parameter-to-parameter effects so traversal does not descend into every callee — the direct conceptual ancestor of our precomputed closure artifact (skip re-derivation at runtime).
- **Korel & Laski dynamic slicing** (IPL 29(3):155–163, 1988, DOI 10.1016/0020-0190(88)90054-3; JSS 13(3):187–195, 1990, DOI 10.1016/0164-1212(90)90094-3 [METADATA; venue correction — not TSE/IST]): dynamic slice = executed subset for a specific run — the formal grounding for per-test dynamic dependency identity (coverage sets ARE dynamic slices at file/line granularity).
- Practical cost: full SDG needs interprocedural data dependence (aliasing) — for Python this inherits PyCG's accuracy ceiling; at our scale imprecise edges, not computation time, are the problem. Slicing = build-time refinement only (e.g., intra-procedural SSA via Scalpel) or conceptual guidance. [R016/R017]

## 4. Where graphs beat indexes — and where they do not

Graph machinery adds value when: (a) multi-hop transitive effects matter (name→element→name cascades — NameRTS's core); (b) SCC/summary structure enables compact precomputation; (c) reachability must respect scoping constraints (Visible[t] gates).

Simple indexes beat graphs when: (a) the query is 1-hop (file→tests coverage lookup — a dict beats a walk); (b) the graph is collapsed anyway (import-star inflation — measure before trusting); (c) runtime CPU is charged and closure tables answer in O(1). Our runtime design is therefore: **precomputed closures + inverted indexes for the hot path; graph walk only for the rare ambiguous expansion**.

## 5. Complexity ledger for the RWX runtime (code-verified envelope)

| Operation | Complexity at our scale | Verdict |
| --- | --- | --- |
| Hash changed files (patch paths) | ~dozens of files → sub-ms | free |
| Coverage reverse lookup | O(changed files) dict hits | free |
| Name-graph reverse reachability | 10⁴–10⁵ ops | single-digit ms |
| Closure tables | precomputed at build | O(1) runtime |
| LPT + k search | 1620·log(1620) ≈ 1.4×10⁴ comparisons × 8 k-values | ms |
| Total runtime planning CPU | ≪ 1 s | fits 3-min wall + CPU score trivially |

## 6. Conclusion list

1. The runtime object is a change-impact graph (J) built from a composite (H) at build time; everything else is build-time. [synthesis]
2. Verified algorithmic anchors: Tarjan SCC, bitset closure (Nuutila), summary edges (HRB), reverse indexes; incremental TC rejected as over-engineering for a rebuild-free-build pipeline. [R028–R033]
3. Slicing contributes the per-test dynamic-identity idea (Korel–Laski) and the summary-edge idea (HRB) — both already embodied in coverage maps and closure artifacts. [R024–R027]
4. Graph precision is bounded by edge precision — Python's 69.9% call-graph recall ceiling applies to every edge-based safety claim. [R016]
