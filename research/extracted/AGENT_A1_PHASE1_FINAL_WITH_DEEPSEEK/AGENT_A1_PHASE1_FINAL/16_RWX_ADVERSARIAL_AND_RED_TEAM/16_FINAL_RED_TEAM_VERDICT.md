# P10 final adversarial verdict

**Surviving architecture:** staged A+E+F candidate, with explicit all-tests fallback on uncertainty and output validation. Keep baseline-derived coverage/import/fixture evidence isolated. Use simple, provenance-bearing indexes and deterministic virtual worker assignment. No model or agent runtime.

**Required corrections:** baseline-first; conservative widening; no negative inference from missing coverage; patch/schema validation; stale-base rejection; feature gates for AST/name/NameRTS; official-total CPU accounting; stable tie breaks; FMEA/holdout suite; license inventory.

**Rejected / prohibited for initial candidate:** hidden-answer lookup; data leakage; runtime LLM/MCP/network; unconditional AST/name metadata without compliance check; aggressive NameRTS pruning; unverified merged graph; spawning worker processes for virtual schedule; claiming LPT is globally optimal; claiming sample success proves future safety.

**Highest-priority unknown:** can allowed baseline maps + conservative fallback achieve a useful selection cost on actual sample patches without missing a known failure, and does extra metadata improve the complete official score after charged CPU?

**Most important Phase 2 experiment:** reproduce the official baseline first, then compare run-all, conservative A+E+F, and each optional feature one-at-a-time against all public samples in the official container, capturing simulated cost and CPU.

**Confidence:** high in the scoring tradeoff and need for strict compliance/uncertainty handling; moderate in the proposed module design; low in expected performance because no benchmark has been run. P10 is partially complete: independent analytical review authored, no actual adversarial execution and no peer challenge exchange.
