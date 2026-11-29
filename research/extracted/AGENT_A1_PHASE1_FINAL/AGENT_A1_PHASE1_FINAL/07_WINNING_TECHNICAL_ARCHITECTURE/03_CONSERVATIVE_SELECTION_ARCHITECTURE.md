# Architecture Family A — Conservative Baseline Selection

- **Pipeline:** Unified diff -> changed `.py` paths -> reverse transitive `import` graph + `conftest.py` fixture closure + file-level coverage -> deduplicated test IDs -> $k^*$ LPT.
- **Safety:** High (`~100%` for static imports), `< 10 ms` CPU.
- **False-Positive Source:** Eager `__init__.py` imports in Python (`83.27%` fanout in `NameRTS` `RESEARCH RESULT`).
- **Role:** Mandatory Phase 2 comparator (`EXP-01`/`EXP-02`) and Tier-4 fallback.
