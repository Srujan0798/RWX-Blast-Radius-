# Research Area A — RTS Foundations (`BIB-02`, `BIB-03`, `BIB-04`)

- **Minimization vs Selection vs Prioritization ([Yoo & Harman, 2012](https://doi.org/10.1002/stvr.430)):**
  - *Minimization* permanently drops redundant tests; *Selection (RTS)* picks commit-relevant tests per change; *Prioritization (TCP)* reorders all tests.
- **Safety & Inclusiveness ([Rothermel & Harrold, 1997](https://doi.org/10.1145/248233.248262)):** An RTS technique is **safe** iff it selects every test in $T$ that can reveal a fault in $P'$ (100% inclusiveness of fault-revealing tests).
- **RWX Mapping:** RWX scores `busiest_worker + 2*|W| + 300*M_c + cpu_s`. Thus **Safe RTS** (maximizing precision subject to `M_c = 0`) + **Parallel Scheduling** directly optimizes the metric, whereas pure TCP does not.
