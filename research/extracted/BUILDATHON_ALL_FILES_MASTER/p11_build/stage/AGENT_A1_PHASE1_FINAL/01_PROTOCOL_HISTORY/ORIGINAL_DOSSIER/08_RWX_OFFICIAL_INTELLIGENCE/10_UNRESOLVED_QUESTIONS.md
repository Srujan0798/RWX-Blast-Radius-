# 10 — UNRESOLVED QUESTIONS AND TECHNICAL QUESTIONS FOR PHASE 2

P02 v2.0 FILE 10 | AGENT A1 | 2026-11-21 | Nothing silently resolved; no invented answers.

## A. Unresolved by design (hidden by the challenge — do not infer)

U-01: Identity of practice/final commits and their failing sets (answers never mounted;
      final explicitly includes change kinds absent from practice). [S002 L52; kit README]
U-02: Final change-kind distribution and exact commit count ("about 1.5x"). [S002 L32]
U-03: Whether final patches include exotic diff shapes (renames, deletes, mode changes).
U-04: The scorer fleet's hardware identity (middle-of-3 and idle-machine re-scores absorb
      variance; margins must still assume slower hosts). [S002 L52]

## B. Empirically resolvable in Phase 2 (cheap experiments, ordered by value)

E-01: Baseline decomposition (C-01): submit the starter once; compare board total vs
      local simulated 1210.5 s -> isolates the CPU-charging component exactly.
E-02: CPU-cost measurement: ship one cheap selector vs one with a deliberate 5 CPU-second
      sleep-loop; the board delta calibrates the CPU line-item precisely (1 submission).
E-03: Whether the 1/hour limit rises in practice (watch status page S016 + queue).
E-04: Map-vs-feedback noise: does the reported miss COUNT exactly match locally
      computed misses on the sample set (validates our local scorer understanding)?
E-05: Coverage-map completeness: instrument the pinned suite at build time; measure what
      fraction of (patch-file -> test) incidence the import/fixture maps miss vs
      line-coverage maps (P09 experiment, informs P07 design).

## C. Design questions Phase 2/3 must answer (technical agenda, in priority order)

Q-01: Selection policy: what risk threshold per (test, patch) pair maximizes expected
      score given the 300 s asymmetry? (Needs E-05 data + P07 modeling.)
Q-02: Which evidence is worth its CPU microseconds at run time: import-graph reachability
      vs line-coverage intersection vs AST symbol resolution — or a staged combination?
Q-03: Worker count as a function of predicted load: closed-form w* = sqrt(L/2s) from the
      cost model — but predicted L is uncertain; how much packing error is tolerable
      before 2 s/worker overhead dominates? (02 has the arithmetic.)
Q-04: No-op detection: what structural evidence justifies "workers": []? (Import-closure
      disjointness? Coverage disjointness? Both? What false-negative rate is affordable
      given 12/30 sample prevalence and unseen-kind risk?)
Q-05: Deterministic runtime engineering: single-process selector vs forked workers; map
      format (compact binary vs JSON); cold-start CPU budget.
Q-06: Build-time pipeline design within 10 minutes: instrumentation run, map generation,
      compression, self-verification (all uncharged but wall-clock-bounded).
Q-07: Audit hardening: what does the derivation-chain documentation package look like
      (generator scripts, provenance headers, repo grep-clean proof)? (06 Section 6.)
Q-08: Submission strategy: how many of the ~30 remaining hours go to local validation vs
      board feedback? (1/hour cap; rejections burn slots; earliness owns ties.)

## D. Open compliance gray zones (from 06; carried here for visibility)

G-1: Answer-derived tuning of product constants — conservative rule adopted; P10 red-team.
G-2: Live-computed structural categories vs the "kind of edit" ban — conservative reading
     adopted (live computation permitted; precomputed kind tables banned); P10 red-team.
G-3: Pinned-commit-derived caches in the image — reading: explicitly permitted; documented.

## E. Rejected claims (with evidence)

REJ-01: "Running everything split across 8 workers is a safe fallback for the final."
        Arithmetic: 103.047/8 + 16 = 28.9 s per commit -> ~870 simulated s over ~30
        commits — far above the 149.7 s frontier; a fallback, never a contender.
REJ-02: "Eight workers are always optimal." Cost model: w* = sqrt(L/2000); for L = 8 s,
        w=2 beats w=8 by ~9 s per commit. (02 Section: consequences.)
REJ-03: "Selecting fewer tests is always better." The miss asymmetry (300 s) inverts the
        objective for any test with non-trivial failure probability: expected cost of
        omitting t = P(t fails | patch) x 300 s vs saved d(t). Selection is the whole game.
