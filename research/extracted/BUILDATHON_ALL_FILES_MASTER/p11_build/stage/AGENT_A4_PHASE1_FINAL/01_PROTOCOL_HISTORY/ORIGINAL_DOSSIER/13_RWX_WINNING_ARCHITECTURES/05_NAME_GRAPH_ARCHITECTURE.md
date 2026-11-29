# 05 — ARCHITECTURE C: NAMER (NAMERTS-INSPIRED NAME-DEPENDENCY ANALYSIS)

P07 FILE 05 | AGENT A1 | 2026-11-21 | Family C (first list §4-C; refined §6). Donor paper: NameRTS —
"Names Are All You Need: Effective and Safe Regression Test Selection for Python", You Wang, Michael
Pradel, Zhongxin Liu, arXiv 2605.25356, accepted ISSTA 2026 (S035, verified again live this session S048).
Posture: independent re-implementation from the paper; zero vendored code (D-028, license R-021).

---

## 1. What the paper actually establishes (RESEARCH RESULT, S035; never claimed as ours)

- Program = bipartite graph: code-element nodes (module, class, function, shared variable) ↔ name
  nodes; edges capture definitions (element defines name) and references (element references name).
- RTS = reachability: a test is selected if any modified code element is reachable from the names
  that test uses. No call graph is constructed — name over-approximation subsumes dynamic dispatch.
- Results on THEIR corpus (500 commits, 10 Python projects, ground-truth at test-FILE level; sqlglot
  NOT included): 69.90% test-file skipping average; 45.59% end-to-end time reduction; selects all
  affected test files for 99.6% of commits (BabelRTS: 76.6%); precision 66.65%.
- Two pruning strategies drive the 69.90%: prior-execution evidence (critical-function probes) and
  context-aware name matching. Ablations: 48.46% skipping without critical-function pruning; 44.42%
  without it AND without context pruning — **the static core alone sits in the 44–48% band**.
- Implementation reality (repo, S035): instrumentor + modified pytest-xdist + bytecode checksums +
  static import extraction; runtime probes are NOT portable to the RWX runtime contract (D-027).

## 2. Transferable vs unsuitable vs expensive

| Aspect | Verdict | RWX treatment |
| --- | --- | --- |
| Bipartite name graph + Def/Use edges | TRANSFER (core) | build-time from pin AST + bytecode |
| Bytecode checksums for changed-element detection | TRANSFER (core) | H-04; comment-insensitive; docstrings DO change bytecode (07 §5) |
| Import-scoped visibility (Visible[t]) to damp name collisions | TRANSFER (core) | per-test visible-name sets from the build-time labeled run |
| Reachability propagation | TRANSFER (core) | reverse-edge BFS, ms-scale |
| Critical-function probes (top-500 runtime capture) | NOT portable at runtime; EXPENSIVE at build | build-time probed run only (H-10/E-03), optional, feasibility-gated |
| Context-aware name matching (NEM) | TRANSFER in weakened form | class/file context gates; no runtime evidence |
| Modified pytest-xdist isolation | NOT NEEDED | we never execute tests at runtime |
| Ground-truth dataset machinery | N/A | we have official sample answers (dev-only) + E-14 synthetic corpus |

## 3. The RWX graph (design)

- **Elements**: modules, classes, functions/methods, module-level variables. IDs are stable strings
  (`module.qualname`). **Names**: simple identifiers and dotted attribute paths actually referenced.
- **Edges**: Def(e→n), Use(e→n). Extracted from bytecode (co_names/co_varnames/class attrs — naming-
  stable, comment-insensitive) and cross-checked with AST (catches annotations/defaults the bytecode
  view may fold). **P07 addition — string-literal edges**: sqlglot dispatches through name-keyed
  registries (dialect registry `Dialect.get_or_raise`, `exp.` class lookup, TYPE_MAPPING). Any string
  constant equal to a known symbol name adds Use(element_that_holds_the_string → that name). This
  closes the registry-dispatch hole the paper's Python-native view already partially covers via
  getattr probes (which we cannot run at runtime); it is deliberately over-approximate.
- **Test side**: per-test used-name set AN[t] captured during ONE build-time labeled suite run
  (permitted: build may run sqlglot's tests; this is exactly the paper's labeling step moved into the
  free build). Visible[t] = import-reachable scope of t's module.
- **Changed elements**: parse patch → re-compile changed files' AST AND bytecode-comparable structure
  → checksum diff vs build-time table (H-04) → changed element set. Deleted/renamed elements are
  changed elements; their old names become "used-nothing" seeds handled by L2b.
- **Selection**: changed elements → (reverse Def/Use) reachable names → user elements → names used
  by tests within Visible[t] → tests. Then AEGIS tiering and PIVOT scheduling.

## 4. Computational cost and size (TECHNICAL INFERENCE with explicit basis)

sqlglot scale: ~50 kLOC, order 10⁴ elements, order 10⁵ Def/Use edges (incl. string-literal edges);
AN[t] = 1,620 sets × avg names-per-test. Compact columnar binary (arrays + varint) ≈ 3–8 MB —
comfortably inside the 20 MB repository cap. Build: one compile+scan pass (seconds) + one labeled
suite run (~103 s test time + capture overhead, build budget 10 min — feasible; E-12 verifies).
Runtime: BFS over reverse indexes, order (changed elements × degree) — single-digit ms per commit
(06 §5 P05 estimate; E-16 measures real CPU).

## 5. Dynamic-language risks (paper's own failure classes + ours)

- **Shared-state pruning unsafety** (paper's miss class #1): pruning that assumes module variables
  are local can miss cross-module state flows → RULE: shared-variable paths are never pruned.
- **External callbacks** (class #2): framework-invoked callables → trigger registry (L3) seeds them.
- **Name-collision inflation** (ours): common names (`name`, `parse`, `type`) collide across modules
  → Visible[t] scoping; measured in E-12; if inflation is extreme, fall back to module-level matching.
- **Bytecode drift across CPython versions** (ours): pin the interpreter version at build and assert
  it (H-04 failure mode).
- **Comment-only patches**: `#` comments change no bytecode and no AST semantics → changed-element
  set empty → but the official text warns comment changes are not guaranteed harmless → L1 file-hash
  layer still fires (file changed) → conservative file-level response. Docstrings DO change bytecode
  (co_consts) → L2 fires naturally. This asymmetry is designed, not assumed (07 §5).

## 6. Can it be adapted to the pinned sqlglot? (protocol questions answered)

1. Transferable: static core (graph, checksums, Visible, propagation). 2. Unsuitable: runtime probes,
   modified xdist. 3. Expensive: probed pruning (build-time only, optional). 4. Simplifications that
   work for sqlglot: fixed test inventory; no third-party plugin surface; registries handled by
   string-literal edges; small suite → AN[t] feasible. 5. Dynamic-feature risks: as §5; sqlglot is
   registry-heavy but metaclass-light (audit at build, E-12 audit report). 6. Size: 3–8 MB ≪ 20 MB;
   runtime ms ≪ CPU cap. 7. Official rules governing precomputed metadata: build-time generation
   sanctioned; must contain no patch/failure-derived data; derivation chain documented (12 §3).

## 7. Self-challenge and rejection conditions

Strongest counterargument: the paper's headline numbers (69.90%/45.59%) ride on runtime evidence we
cannot legally or economically reproduce at runtime; our reachable band is the 44.42–48.46% static
ablation floor ON THEIR PROJECTS — on sqlglot it may collapse toward the Ekstazi import-collapse band
(EkstaP 7.42%, R-020). If E-12 measures <15% duration-weighted skipping at zero misses, NAMER's
complexity is not paying for itself → drop to L1+L1b+L2b and keep only checksum-based changed-element
detection for the import-safety rule. Second counterargument: name-graph maintenance (two extraction
paths to keep consistent) is the most bug-prone component in the portfolio; a subtle Def/Use omission
is a silent miss. Mitigation: E-14 mutation corpus as the binding backstop (a graph bug shows up as
a corpus miss, not as a silent production miss).
Phase 2 validation: E-12 (build + replay), E-14 (safety), E-03 (optional probed pruning).
