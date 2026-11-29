# 16 — Final Recommendation

## Primary: G-Lite Conservative Hybrid

Build in gates, not as one large implementation.

### Stage 0 — A: baseline comparator
- Patch parser.
- Changed file and hunk extraction.
- Official permitted coverage/import/fixture maps.
- Conservative union and full fallback.
- Output validator.

### Stage 1 — E: categorical safety controller
- Explicit high-risk constructs and file classes.
- Monotone widening.
- No invented probabilities.
- No “no candidate means no tests” assumption.

### Stage 2 — B: AST span mapping
- Pinned baseline AST interval index.
- Map changed hunks to old baseline elements.
- Add symbol relation evidence; dynamic constructs widen.
- Keep compliance status explicit.

### Stage 3 — D1/C: graph evidence
- Add lightweight name-element adjacency only if allowed and useful.
- Union positive evidence.
- Keep runtime per-test access metadata disabled until approved.
- Keep D2 pruning in shadow experiment only.

### Stage 4 — F: virtual scheduling
- LPT baseline.
- Sweep k=1..8.
- Minimize busiest load + 2k.
- Do not spawn real workers.

### Stage 5 — G: optimize total
- Profile whole-run container CPU.
- Remove any analysis layer whose cost exceeds its score benefit.
- Verify full scorer output and three-run repeatability.

## Backup: A + E + F

If static/name graph integration introduces misses, excessive CPU, unclear permission or implementation risk, use the conservative baseline maps plus categorical fallback and the worker optimizer.

## Why G-Lite is preferred

- It directly addresses RWX's actual score rather than maximizing test reduction alone.
- It uses the official named map categories first.
- It treats a missed failure as much more expensive than running some extra tests.
- It keeps graph analysis additive and gated.
- It separates virtual worker partitioning from the selector's actual CPU.
- It has a simple rollback path to A+E+F.

## What would change the recommendation

Move to A+E+F if:
- AST/name layers add zero or negligible score improvement;
- any layer introduces an unexplained held-out miss;
- metadata is not clearly permitted;
- graph artifacts exceed the 20 MB repo budget or create expensive runtime queries.

Promote D2 only if:
- a pruning rule is explained;
- held-out validation shows no additional missed failures;
- score improves after CPU is counted;
- new/change categories remain covered by fallback.

Promote full NameRTS-inspired analysis only if:
- allowed metadata is confirmed;
- actual code extraction is compatible with pinned Python environment;
- build and runtime fit;
- measured end-to-end score beats the simpler hybrid.

## Final decision

P07 design-stage recommendation: **G-Lite staged conservative hybrid**.  
Backup: **A + E + F**.  
No actual implementation or measured benchmark has been performed in P07.
