# Architecture E — Uncertainty-Aware Conservative Selection

## Principle

The selector must expose uncertainty instead of silently making optimistic assumptions. No numerical risk probability is invented. Use categorical flags and deterministic widening.

## Evidence tiers

| Tier | Meaning | Action |
|---|---|---|
| T1 — Direct | Patch hunk cleanly maps to indexed code element or covered changed line | Include directly mapped tests and all other evidence paths |
| T2 — Transitive | Explicit import, fixture, symbol/name or dependency path reaches changed element | Include all reachable test postings |
| T3 — Ambiguous | Dynamic dispatch, ambiguous attribute, decorator registry, callback, shared state, metaclass, dynamic import or unresolved symbol touched/reached | Widen to enclosing module/package and related tests; retain all T1/T2 |
| T4 — Unbounded | Patch parse failure, unknown path, unsupported syntax, global runtime/config/entry-point change, missing/corrupt index | Full suite |

## Trigger examples

`eval`, `exec`, computed `__import__`, unresolved `importlib.import_module`, `getattr`/`setattr` with dynamic names, monkey patch patterns, module-level `__getattr__`, decorator-based registry mutation, plugin/callback registration, global mutable state writes, inheritance/override changes, source generated at runtime, extension modules without inspectable source, parser-version mismatch.

A trigger is not automatically proof that every test is affected; it is a conservative reason to widen in absence of a reliable bound.

## Decision rule

Start with `S = union(all direct and transitive evidence)`. Apply the most conservative fallback required by the highest uncertainty tier encountered. The fallback must be deterministic and logged. Never down-rank a test based on a hand-tuned probability absent calibration.

## Why this fits the scoring function

A commit with any omitted failing test incurs one 300-second penalty. Multiple omitted tests in the same commit do not multiply that penalty, but one miss is enough. A cautious selector can tolerate some extra test runtime if it avoids even a small increase in miss risk. The break-even expression is `saved_seconds > 300 × increase_in_miss_probability + additional_CPU_seconds`, but probabilities must come from held-out data with uncertainty reported; do not invent them.

## Formal status

The tiers are an engineering policy, not a formal safety proof. A full-suite fallback covers all provided tests for that commit; narrower tiers still require empirical and semantic validation.
