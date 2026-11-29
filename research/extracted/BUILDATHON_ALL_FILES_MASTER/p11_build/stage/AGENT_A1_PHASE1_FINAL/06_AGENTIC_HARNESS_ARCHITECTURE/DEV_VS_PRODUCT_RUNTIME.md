# DEVELOPMENT-TIME vs PRODUCT-TIME: STRICT SEPARATION

P11 §6 requires the distinction be maintained without ambiguity. The controlling rule:

> **Nothing in the shipped container may depend on, call, or assume the existence of any
> development-time infrastructure.** The shipped program must be reproducible from the public
> repository alone on a clean machine.

## Layer table

| Aspect | Development layer (never ships) | Product layer (ships) |
| --- | --- | --- |
| Purpose | Research, design, tuning, red-teaming | Produce stdout JSON lines for `/data` |
| Components | Modes 1–7, foundations 8–9 | A–O artifacts: metadata + selector + scheduler + validator |
| Compute | MacBook Pro M4 Pro + cloud models as needed | Official container; CPU time is charged to the score |
| Network | Free (dev-time) | None assumed (C16 UNRESOLVED — designed offline) |
| LLM calls | Allowed, encouraged for review councils | **None.** CPU-charged and pointless for deterministic selection (ADR-002) |
| Data access | Sample answers (30 commits), papers, catalogues | `/data/tests.json`, `/data/commits/*.patch` only — **never sample answers** |
| Dependencies | Anything licensed and useful | stdlib-first (ADR-007); any addition must pass CPU + license review |
| State | Experiment ledger, registers, councils | Stateless per run except read-only metadata |
| Failure mode | Iteration friction | Invalid run or score loss → guards in M, fallback ladder J |

## Data-flow boundary (the one-way street)

Dev layer produces: metadata tables (build artifacts), policy constants, thresholds, docs.
These are **frozen into the repository**. Product layer consumes them read-only. The product
never reads: experiment ledgers, council notes, sample answers, or dev configs.

## Anti-violation checks (Phase 2, Testing Engineer owns)

1. Clean-room run: build the image from a fresh clone with dev directories excluded; the run
   must produce valid output.
2. Static import scan of shipped code: no imports of dev packages, no network clients, no
   answer-file paths.
3. CPU audit: measure shipped-container CPU; flag any regression above budget.
