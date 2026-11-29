# Deep Analysis — NameRTS (`arXiv:2605.25356`, `ZJU-CTAG/NameRTS`)

## 1. Bipartite Graph & Bytecode Extraction (Inspected Full Paper & Repo Layout)
- **Code Elements ($E$):** `Module` (import-time side-effecting calls), `Class` (inheritance clauses), `Function` (top-level/methods), `SharedVariable` (globals/class statics).
- **Name Extraction:** Maps bytecode line numbers to snippets and reads `dis.hasname` operands (`co_names`), naturally excluding local variables (`co_varnames`).
- **Edges:** `Def = {(n, e) | e.name == n}` and `Use = {(e, n) | n in e.usedNames}`.
- **Import Visibility ($Visible[t]$):** Transitive closure of static imports + parent `__init__.py` + dynamic `importlib` events.

## 2. Two-Stage Pruning (RQ3 Ablation)
- **Critical-Function Pruning (CF):** Top-$N$ ($N=500$) cascade-inducing names are instrumented; pruned unless invoked by test $t$ (except newly added functions or removed subclass overrides). Removing CF drops `TestR` by `30.67%` relative (`69.90% -> 48.46%`).
- **Context-Aware Matching (NEM):** Bytecode classifies names into `non-attr` (file/import match), `sure-attr` (`self`/`cls` class hierarchy), and `amb-attr` (keep all candidates). Removing NEM drops `TimeR` by `6.79%` relative.

## 3. Repository & License Audit (`github.com/ZJU-CTAG/NameRTS`)
- **Files Inspected in Repo Tree:** `src/parser.py`, `src/namebdp.py`, `src/bytecode.py`, `src/import_collector.py`, `src/instrumentor/`, `src/checksum.py`, `src/framework.py`, `src/evaluate.py`, `src/config.py`, `src/pytest-xdist-isolation/`.
- **License:** **Apache-2.0**. Cannot be silently relicensed as MIT. **Decision:** Clean-room re-implementation from the paper algorithm.

## 4. RWX Applicability & Limitations
- **Strengths:** Avoids call graphs, handles `__init__.py`, fixtures, and decorators, and achieves `99.6%` commit safety across 500 commits (`69.90%` skip, `45.59%` time cut).
- **Gaps to Close for RWX:** (1) NameRTS operates at **test-file** granularity, whereas `tests.json` has **individual test IDs** (sub-file granularity can save much more in large dialect test files); (2) NameRTS ignores comments in bytecode checksums, whereas RWX warns comment-only edits can fail tests; (3) NameRTS `N=500` probes require runtime instrumentation (`4.45%` overhead), whereas we can collect `eb11aec` per-test call/coverage traces **at build time**!
