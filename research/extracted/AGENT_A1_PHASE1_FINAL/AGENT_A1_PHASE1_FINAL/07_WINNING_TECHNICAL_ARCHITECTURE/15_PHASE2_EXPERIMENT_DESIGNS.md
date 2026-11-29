# Phase 2 Minimal Experiment Designs (Not Yet Executed)

| Exp ID | Hypothesis | Input | Method & Control | Success Criterion (Pass/Fail) |
| --- | --- | --- | --- | --- |
| **EXP-01** | Starter baseline reproduces `1614.1 s` | `blast-radius-sample.tar.gz` | Run `make sample` on `linux/amd64` | Pass: exact `1614.1 s`, `0` misses |
| **EXP-02** | Arch A (Import+Coverage Floor) beats baseline safely | 30 sample commits | Compare vs `1614.1 s` starter | Pass: `0` misses, `< 250 s` |
| **EXP-03** | Arch D/C (Test-Body Cov + NameRTS) cuts false positives | 30 sample commits | Ablate vs EXP-02 | Pass: `0` misses, `< 160 s` |
| **EXP-04** | Arch F ($k^*$ LPT+1-swap) beats fixed `k=3` and `k=8` | Selected sets from EXP-03 | Compare `k*` vs fixed `k=3, 8` | Pass: lower total score, `< 1 ms/commit` |
| **EXP-05** | Arch E (Tier 3/4 guards) holds `0` misses on unseen traps | 30+ synthetic adversarial patches | Run Arch G with vs without Tier 3/4 | Pass: `0` misses across all synthetic traps |
