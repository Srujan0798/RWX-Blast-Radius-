# Primary vs backup architecture challenge

## Decision: SIMPLIFY PRIMARY

The P08 integrated design is a portfolio of plausible techniques, not a demonstrated winning product. Its richer AST, symbol, name and combined-graph components increase implementation and compliance uncertainty before any measured marginal value exists.

| Question | Adversarial answer | Decision |
|---|---|---|
| Is the primary over-complex? | Yes, as an initial submission under a short build/runtime window | phase capabilities |
| Can simpler score better? | Plausibly: lower CPU and fewer false edges may offset larger selected sets | measure A+E+F first |
| Does extra analysis reduce tests? | Not demonstrated in this branch | no credit before ablation |
| Is fallback sufficient? | Conceptually required but end-to-end untested | make fallback a first-class path |
| Is NameRTS worth it? | Unknown; source paper/repo cannot establish RWX permission or utility | shadow-only experiment gate |
| Is one merged graph better? | Not established; provenance-free merging is risky | maintain separate indexes and relation provenance |
| Is adaptive worker scheduling worthwhile? | Formula is simple, but CPU cost still matters | run deterministic k sweep |
| Does full design fit deadline? | high risk without baseline-first implementation | baseline + safe candidate before enrichment |
| Can simpler competitors win? | yes; runtime and safety matter more than sophistication | optimize official total, not design novelty |

## Primary for Phase 2

A + E + F:
- A: explicitly allowed baseline maps (coverage, imports and fixtures), keyed by canonical paths and base revision.
- E: patch parser + conservative selection policy, provenance and uncertainty; use full-suite fallback when inventory is valid but resolution is uncertain.
- F: virtual LPT or competing deterministic scheduler; select k by measured official objective.

Strictly speaking, patch parsing, inventory validation and output serialization are mandatory glue, not optional intelligence features.

## Backup

If graph/metadata use proves risky or costly: conservative path/package-level selection with full-suite fallback for all ambiguous cases, plus only the simplest deterministic scheduler. This may spend more simulated test time but can lower missed-test and implementation risk.

## Feature gate

AST/symbol/NameRTS features may enter only after (1) organizer permission is sufficiently clear, (2) build-time source and metadata provenance are documented, (3) zero known sample misses, (4) unseen structural holdouts improve selection cost, (5) total official score improves after charged CPU, and (6) no runtime/resource/compliance regressions. A+E+F is not yet empirically validated.
