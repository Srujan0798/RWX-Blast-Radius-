# Adversarial Attack D — Coverage & Dependency Reliability

## What Baseline Coverage Proves vs. Does Not Prove
- **Proves:** Test $t$ executed line $L$ during the baseline `eb11aec` run (**Execution Evidence**).
- **Does NOT Prove:**
  1. **Unreached Branches:** If a patch modifies a line in an `if` branch that returned `False` on `eb11aec`, baseline coverage on that line is `0` (`HIGH-CONFIDENCE RISK`!).
  2. **New Lines:** Added lines (`+`) have no `eb11aec` coverage entry—only surrounding/enclosing function lines do (`HIGH-CONFIDENCE RISK`).
  3. **Semantic Dependence / Failure Causation:** A test importing `sqlglot` executes module-level definitions at collection time without depending on every function (`EkstaP` false-positive trap).
  4. **Fixture Indirection:** A `conftest.py` fixture may run before/after test bodies.
- **Required Fix:** Map added lines (`+`) to their **enclosing function/class span** in `eb11aec` and union coverage across the entire enclosing function/method, not just exact changed line numbers!
