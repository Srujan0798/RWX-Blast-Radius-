# 14 — Novel Combinations (P07 v1.0)

Each combination is checked for **genuine value vs duplication**, measured against a named lever of the official score (file 10 §3). The best solution may be smaller than the most complex one. Every verdict is an ARCHITECTURE HYPOTHESIS until its Phase 2 experiment (file 15) runs.

## 1. The brief's example combinations (§11 A–G)
| Brief ID | Combination | Lever | Genuine value or duplicate? | Verdict |
| --- | --- | --- | --- | --- |
| A | AST + NameRTS-style graph | recall/precision of static reach | **Mostly duplicate.** Both are static, and both saturate on core symbols (unpruned reach median 53.9–68%, E-P5-3/3b). Adding AST detail does not fix saturation; only dynamic evidence does. The one genuine part is the AST no-op detector, which is not a graph feature. | REJECT as a backbone; keep the AST no-op detector (T1) |
| B | Coverage + static dependency propagation | recall in coverage blind spots | **Genuine, if propagation is confined to blind spots** (class-body tables, import-time lines = 28.7% of covered lines, new/overriding code). Propagating statically *from covered lines* duplicates coverage and re-introduces saturation. | ADOPT as D's rules R2/R5/R6 only |
| C | Import graph + symbol graph | recall | **Duplicate given B.** The import graph is subsumed by M_module_users (dynamic import trace, stronger: it catches lazy loads missed for 38/60 files statically, E-P5-2b). The symbol graph is subsumed by coverage + R5. | REJECT (keep the dynamic import trace) |
| D | Dependency graph + uncertainty-aware fallback | miss avoidance | **Genuine.** The fallback is what bounds the cost of model gaps at ≤ 36.8 s instead of 300 s. It is small and cheap. | ADOPT (E tiers T3/T4) |
| E | Hybrid selection + score-aware scheduling | worker fee, max load | **Genuine but bounded**: mostly "k = 1 when T ≤ 4 s", plus k = 4 for fallbacks (saves 8 s vs k = 8 per fallback on the sample tests.json). Slack fill gives free safety. | ADOPT (F) |
| F | Incremental analysis + cached baseline metadata | CPU | **Half duplicate.** Every patch is against the same pinned commit (VF), so cross-commit incremental state has no value (08 §2). The genuine half is cached baseline metadata: maps built at build time, sharded, loaded lazily. | ADOPT caching; REJECT incremental state |
| G | Multiple confidence tiers + conservative expansion | miss avoidance vs cost | **Genuine** when tiers are defined by evidence type (not learned probabilities) and expansion is to the module-user superset. | ADOPT (E) |

## 2. Additional combinations found in P07 (ours)
| ID | Combination | Lever | Genuine value or duplicate? | Verdict |
| --- | --- | --- | --- | --- |
| N-1 | Coverage candidates + execute-to-certify, XC-lite (H) | `[]` on harmless *code* edits (9/30 samples) | **Genuine and the largest lever found.** No static or coverage method can certify harmlessness of a real code edit. Allowed by the track page ("running sqlglot's tests while you decide is allowed and charged", VF). | ADOPT, gated on X-01 |
| N-2 | Coverage + finer evidence only for heavy tests (arc coverage, input-argument traces) | heavy-test leakage (≤ +28.8 s/commit) | **Genuine.** Precision is paid for only where seconds are. For ~1.5k cheap tests, finer maps cost CPU/size for ms gains. | ADOPT for the ≈ 25 tests with d ≥ τ |
| N-3 | XC with partial re-import (pre-imported parent, fork, re-import only the reverse-dependency closure of changed modules) | XC CPU | **Genuine if fidelity holds.** It avoids the 0.121 s sqlglot import for leaf-module edits. Risk: stale cached references (`dialects/__init__.py` stores `globals()[name] = attr`, VF). | HYPOTHESIS; X-01b |
| N-4 | XC-full (prune to observed failures) on top of XC-lite | precision on breaking commits | **Mostly duplicate.** On breaking commits pruning saves ms (the 2 s fee remains), but it adds false-pass exposure. | REJECT for v1 |
| N-5 | Two-pass shuffled coverage ("once-lines") | recall for cache-filling lines | **Genuine for safety.** It costs a second build-time coverage run (~219 s sandbox precedent). | ADOPT if the build budget allows; else R2 module-user attribution |
| N-6 | Learned P(fail) model / build-time mutation outcome tables | precision | Prohibited: a "table from a patch, or from a kind of edit, to the tests it breaks" (VF). Also uncalibratable on 30 samples. | REJECT |
| N-7 | Static equivalence prover (`is`↔`==` etc.) | `[]` on harmless code | Unsafe and narrow; N-1 gets the same lever by observation | REJECT |

## 3. Smallest design that keeps every adopted lever (TI)
D's coverage backbone + R2–R8 rules + T1 (AST no-op) + F (k-sweep, slack fill) + XC-lite (N-1, selective), with N-2 for heavy tests.
- N-3 and N-5 are optional increments, each with its own gate.
- Everything rejected above is omitted. This design is smaller than G, and smaller than D + full static graphs.
