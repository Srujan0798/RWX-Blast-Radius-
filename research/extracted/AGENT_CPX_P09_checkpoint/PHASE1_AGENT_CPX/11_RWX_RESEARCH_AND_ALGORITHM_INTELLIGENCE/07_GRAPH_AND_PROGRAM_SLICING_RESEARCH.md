# 07 — Graph and Program Slicing Research (Tier 3) (P05 v1.0)

## 1. Background (METADATA-level unless marked)
- **Program slicing** (B18, Weiser 1984): the statements that may affect the value of a variable at a point.
- **Inter-procedural slicing through system dependence graphs** (B19, Horwitz, Reps & Binkley 1988).
- **Dynamic impact analysis** (B20, Law & Rothermel 2003): the impact set of a change computed from execution paths.
- I did **not** read the full texts of B18–B20 in P05, and no claims from them beyond scope are used. They establish vocabulary only:
  - forward slice from a change = what the change can affect;
  - test selection = tests whose execution intersects the forward slice.

## 2. RTS as graph reachability (VERIFIED in B02, B12; INFERENCE for the unification)
All the safe techniques read in P05 are reachability questions on a dependency graph G built from P (baseline):
| Technique | Nodes | Edges | Selected iff |
| --- | --- | --- | --- |
| DejaVu (B02) | CFG nodes of P and P′ | control flow + per-test edge traces | a test's trace reaches a "dangerous" edge |
| Ekstazi (B05) | files | test → file (dynamic) | a test's file set ∩ changed files ≠ ∅ |
| Class/static RTS (B06) | types | inheritance + use | the transitive closure from the test class reaches a changed type |
| NameRTS (B12) | elements + names | Def/Use, gated by visibility, pruned by dynamic evidence | Reach(t) ∩ M ≠ ∅ |
| Coverage RTS (B14, B15) | lines/blocks | test → line (dynamic) | a covered line/block changed |

Unifying view (INFERENCE):
- **Safety** depends on G over-approximating the true dependence relation for every test.
- **Precision** depends on how little it over-approximates.
- Dynamic edges are exact for the *baseline* execution but miss what the change newly enables (new overrides, new registry entries).
- Static edges cover "could" but explode (E-P5-3: unpruned name reachability saturates at about 68% of elements for every test function).
- The productive combination is dynamic edges as the backbone plus static edges only for change kinds that can alter dispatch. NameRTS's CF pruning is exactly this combination, with "invoked in the previous run" as the dynamic gate.

## 3. Measured graph sizes for sqlglot (VERIFIED, sandbox Python 3.14.8)
| Graph | Nodes | Edges | Build | Serialized |
| --- | --- | --- | --- | --- |
| Module import graph (E-P4-1) | 250 modules | 1,155 | ≈1.3 s | 75 KB |
| Element/name bipartite (E-P5-3) | 9,184 elements + 6,559 names | 73,022 use + 10,770 def | 2.66 s | 1.87 MB JSON (unpruned) |
| Per-test line coverage (E-P5-4) | 53,579 covered source lines × 1,615 contexts | 25,988 line_bits rows | 219 s coverage run (IR-010) | cov.db 7.4 MB |

All fit within the repo ≤ 20 MB limit and the 64 MB /tmp. Load-time CPU for these maps at selection time is unmeasured on amd64 (E-P5-Q4).

## 4. Slicing-inspired refinements to evaluate (HYPOTHESIS)
1. **Forward slice of a changed table entry.** If a patch changes `TRANSFORMS[exp.Foo]`, the affected tests are those whose baseline execution *read that key*, not every test touching the module. This needs per-key read tracing at build time.
2. **Changed-signature slicing.** Changing a default argument affects call sites that rely on the default. That is statically resolvable within sqlglot for explicit calls, but not for `**kwargs` forwarding (common in sqlglot builders).
3. Neither refinement is safe without a fallback. Their failure mode is reading a table through `getattr`/dynamic keys (E-P5-1).

## 5. Rejected here
- A full SDG / data-flow slicer for Python: no stdlib implementation, high effort, and B06's evidence that finer granularity does not pay end to end (Java) is a warning. It is not pursued unless E-P5-Q2 shows a large precision gap that cheaper methods cannot close.
