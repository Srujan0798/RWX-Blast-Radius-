# Architecture D — Hybrid Coverage + Static Graph

- **Combination Order (`ARCHITECTURE HYPOTHESIS`):**
  1. **Import-Time Separation:** Record `eb11aec` module-import coverage separately from per-test execution coverage (`coverage.py --context=test_id`).
  2. **Direct Hit:** Any test whose *test-body* coverage touches a modified line/function is selected (Tier 1).
  3. **Static Propagation:** Any test reachable via NameRTS symbol propagation (excluding import-time noise) is added (Tier 2).
- **Why Better Together:** Coverage catches dynamic dispatch (`getattr`, callbacks) that static AST misses; NameRTS avoids re-running tests on untouched branches inside a shared file and catches newly added/unexecuted branches when paired with import/symbol edges.
