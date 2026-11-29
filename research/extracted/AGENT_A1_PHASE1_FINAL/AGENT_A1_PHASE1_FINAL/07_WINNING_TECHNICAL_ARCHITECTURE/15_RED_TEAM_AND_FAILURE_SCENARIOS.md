# Red-Team & Failure Scenarios

1. **Failure Mode 1 — Comment-Only Edit in Unflagged Test:** A test reads source/comments via a helper not matching `inspect`/`__doc__`. *Mitigation:* Scan full test AST for `Path`/`open`/`read_text`/`getsource` and conservatively mark those target files.
2. **Failure Mode 2 — Build-Time `coverage.py` Exceeds 10 Min:** *Mitigation:* Precompute locally on `eb11aec`, compress `< 5 MB`, commit to repo.
3. **Failure Mode 3 — Over-Complex Map Desync:** *Mitigation:* If `EXP-03` fails `0` misses or lags `Hybrid 1`, ship `Hybrid 1` (`8.55/10`).
