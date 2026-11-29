# Novel Combinations & Simplifications Evaluated

1. **Import-Time vs Test-Body Coverage Split + NameRTS (`ADAPTED`):** Removes eager-import noise from `coverage.py` while keeping NameRTS reachability—genuinely non-redundant (`ARCHITECTURE HYPOTHESIS`).
2. **NameRTS + Meta PTS Probability Filtering (`REJECTED`):** Adding ML failure probabilities risks `+300 s` misses with minimal gain over build-time NameRTS probes.
3. **Simplification Check:** If `sqlglot` `coverage.py` per-test maps already isolate dialect tests cleanly, drop complex `sure-attr` class-hierarchy pruning first before risking miss bugs.
