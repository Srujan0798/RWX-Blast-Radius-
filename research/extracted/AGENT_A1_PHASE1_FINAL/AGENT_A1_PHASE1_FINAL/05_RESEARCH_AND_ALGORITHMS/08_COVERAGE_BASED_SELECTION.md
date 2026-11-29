# Research Area F — Coverage-Based Test Selection

- **Granularity:** Line/function coverage per individual test ID (`coverage.py` with `dynamic_context = test_function`) beats file-level coverage because `sqlglot` dialect files and test files are large.
- **Eager-Import Pitfall:** Module-level lines executed at import time appear covered by *every* test. **Solution:** Separate **import-time coverage** from **test-body coverage** (or combine coverage with NameRTS reachability) so global setup lines don't force full-suite runs unless actually modified.
