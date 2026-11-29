"""Append the P09 rows to the cumulative ledgers (idempotent; earlier rows untouched)."""
import csv, hashlib, io, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
F = "15_RWX_EXPERIMENTAL_VALIDATION"
END = os.environ.get("P09_END", "14:0x")


def sha(rel):
    return hashlib.sha256(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()[:16]


def ev(sid, title, rel, t, note):
    return [sid, title, F + "/" + rel, "own experiment", "json", t, sha(F + "/" + rel), "VERIFIED",
            "Added in P09. " + note]


rows = [
    ["S-196", "Blast Radius kit score.py (read as data, not executed)", "/tmp/br/kit/score.py", "official kit", "python source",
     "2026-11-21T~13:49Z", "e38e583c82831021", "OFFICIAL",
     "Added in P09. Official scorer; supports --batch; duration floor(x*1000+0.5); integer literals > 4300 digits parse as float -> wrong_shape. Static read only (UE-16)."],
    ["S-197", "Blast Radius kit sample answers.json + tests.json (read as data)", "/tmp/br/kit/sample/answers.json; /tmp/br/kit/sample/tests.json", "official kit", "json",
     "2026-11-21T~13:48Z", "f0e9ff818596dbce (answers); 21257a93c58f4b06 (tests)", "OFFICIAL",
     "Added in P09. 30 commits; 1,620 numbered tests + 1 skipped; kinds code 16 / fixture 8 / multi 3 / comment 3. Used only for aggregate smoke metrics, never as a lookup."],
    ev("S-198", "E-P9-1 baseline reproduction (own re-implementation)", "evidence/E-P9-1_baseline_reproduction.json", "2026-11-21T13:48:39Z",
       "Starter LPT k=3: 40,349 ms/commit, S30 1,210.470 s, 0 misses; run-all k-sweep 36,817 ms (k=4); oracle 94.351 s; script tools/e_p9_1_baseline_reproduction.py."),
    ev("S-199", "E-P9-2 scorer conformance corpus", "evidence/E-P9-2_scorer_conformance.json", "2026-11-21T13:49:18Z",
       "41 cases, 0 mismatches ref_scorer vs SCORING.md text (1 ambiguous); 0 rounding differences over 1,620 durations; score.py diff PLANNED."),
    ev("S-200", "E-P9-3 scheduling benchmark", "evidence/E-P9-3_scheduling_benchmark.json", "2026-11-21T13:49:48Z",
       "Seed 20261121; 1,230 sets; LPT k-sweep gap to lower bound 0 on all; = brute force on 114 small sets; fixed k=8 never best."),
    ev("S-201", "E-P9-4 hash seed isolation probe", "evidence/E-P9-4_hashseed_isolation.json", "2026-11-21T13:56:32Z",
       "Sandbox Python 3.14.8: -I ignores PYTHONHASHSEED; str-set order varied 5/5 runs, int-set order 1/5; re-run on 3.13 image = DT-02."),
]

reg = os.path.join(ROOT, "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv")
text = open(reg, newline="").read()
if "\r\nS-196," not in text:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    for r in rows:
        assert len(r) == 9, r[0]
        w.writerow(r)
    if not text.endswith("\r\n"):
        text += "\r\n"
    open(reg, "w", newline="").write(text + buf.getvalue())


def append(rel, marker, block, sep="\n\n"):
    p = os.path.join(ROOT, rel)
    t = open(p).read()
    if marker not in t:
        open(p, "w").write(t.rstrip("\n") + sep + block.strip("\n") + "\n")


append("05_DECISION_LEDGER/DECISIONS.md", "### P09 additions", """
### P09 additions (2026-11-21 ~14:05 UTC; D-01..D-64 unchanged; rules in 15/15)

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-65 | Erratum: P08 19 reused X-10 for "total score vs starter"; that experiment is X-16. P07 X-10 stays "end-to-end determinism and limits" (P07/P08 text preserved) | keep the duplicate | 13/15 vs 14/19 | unambiguous IDs in the ledger | — |
| D-66 | The product never emits empty workers; recorded as hygiene, not an official rule (the scorer drops empties) | treat as a rule | SCORING.md | brief claim corrected | — |
| D-67 | No differential probing of the practice board to infer hidden labels | probe submissions | README rules (spirit of the no-lookup rule) | compliance + no information leak into rules | organisers explicitly allow it |
| D-68 | Architectures ranked by misses on held-out first, then official total; precision/recall diagnostic only | F1, recall | SCORING.md (300 s per miss) | the official score is the objective | — |
| D-69 | A rule narrows below L1 only with M = 0 on n >= 30 held mutants in its stratum and every UA covered; otherwise widen to L1 | ship unvalidated rules | 15/04 | rule-of-three bound | labelling throughput allows larger n |
| D-70 | Keep a component only if removing it raises M, or M does not rise and delta total < -eps (eps = max(1 s / 60 commits, 2 sigma)); ties to the simpler system | keep everything | 15/06 | no unmeasured complexity | — |
| D-71 | Output order from explicit sorting only; no str-keyed set/dict iteration decides order or ties | rely on PYTHONHASHSEED | E-P9-4 | -I ignores the seed | — |
| D-72 | An empty or hunk-less patch is L3 (RUN_ALL) | `[]` via a literal T1 reading | 15/11 AD-02 | nothing official promises it is harmless | official clarification |
| D-73 | P09 acceptance gates are named AG1-AG7; P08 G1-G3 milestones keep their names | reuse G1-G7 | 14/19 vs 15/12 | avoid ID collision | — |
| D-74 | XC-lite stays OFF by default: the X-01 target of >= 448 broken commits is likely unreachable in the window (labelling ~103 s per mutant) | plan to enable it | 15/13 labelling budget; E-P5-4 | evidence cannot be produced in time | LB-01 throughput much higher than estimated |
| D-75 | UE-06 erratum: sqlglot @ eb11aec has 0 lru_cache/@cache uses, so the decorator default detects nothing; X-07 shuffled coverage is the detector (P08 text preserved) | keep the default | rg on /tmp/br/sq | the default was empty | — |
""")

append("06_RISK_REGISTER/RISKS.md", "### P09 additions", """
### P09 additions (2026-11-21 ~14:05 UTC; earlier rows unchanged; detail in 15/13, 15/16)

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-63 | ref_scorer differs from score.py on some input | Low | wrong local scores; undetected rejects | AG2.6 diff on the E-P9-2 corpus + all outputs; 4,301-digit case fixed | A7 |
| R-64 | SYN mutants unrepresentative of the hidden final commits | Medium | misses not seen in validation | 16 GC strata + DY catalogue; UA rows widen to L1; S30 kinds covered | A6 |
| R-65 | labelling cost (~103 s per full suite, sandbox) limits held-out n; temptation to label with a partial suite (circular) | High | weak bounds (n ~100-200 -> <= 1.5-3%) | LB-01 throughput first; full-suite labels only; report bounds | A6 |
| R-66 | held-out leakage (rules tuned on held data) | Medium | overstated safety | different seed and weights; use each held batch once; DEV/HELD tags (ER-5) | A2 |
| R-67 | no native x86 host for CPU measurements | Medium | CPU unknown until the board | GitHub Actions x64 runner; board median as a coarse check | A7 |
| R-68 | underpowered strata force L1 widening broadly | Medium | higher simulated cost, not misses | prioritise strata with many sites; accept the cost | A4 |
| R-69 | /data/tests.json missing or malformed (UE-17) | Very low | no valid selection possible | defensive exit + stderr; decide before AG2 | A7 |
""")

append("04_INTELLIGENCE_RECORDS/INDEX.md", "IR-064", """
| IR-064 | RWX experimental validation (folder 15, files 00-16 + tools + evidence E-P9-1..4 + scorer corpus) | OFFICIAL (kit read as data) / VERIFIED (own-code probes) / PLANNED (all Phase 2 experiments) | 2026-11-21 | P09 |
""", sep="\n")

append("07_PROTOCOL_LOG/EXECUTION_HISTORY.md", "## P09 —", """
## P09 — RWX Proof-of-Work, Benchmark Engineering & Experimental Validation (2026-11-21)

| Time (UTC) | Protocol | Action | Result |
| --- | --- | --- | --- |
| 13:47:14 | P09 | read the P09 instruction | scope: folder 15, files 00-16; experiments designed, not claimed |
| ~13:47-13:48 | P09 | re-read SCORING.md, kit README, score.py and selector.py as data (not executed) | S-196, S-197 |
| 13:48:39 | P09 | E-P9-1 baseline re-implementation | evidence/E-P9-1 (S-198) |
| 13:49:18 | P09 | E-P9-2 scorer conformance corpus (41 cases) | evidence/E-P9-2 + scorer_corpus (S-199) |
| 13:49:48 | P09 | E-P9-3 scheduling benchmark (1,230 sets) | evidence/E-P9-3 (S-200) |
| ~13:50-13:55 | P09 | wrote 01-08; checked sqlglot for lru_cache/@cache (0 uses) | D-75 |
| 13:56:32 | P09 | E-P9-4 hash seed isolation probe | evidence/E-P9-4 (S-201) |
| ~13:56-14:02 | P09 | wrote 09-16 and 00; re-read the P09 brief stage lists to check coverage | — |
| """ + END + """ | P09 | appended S-196..S-201, D-65..D-75, R-63..R-69, IR-064 via tools/append_ledgers_p09.py (idempotent) | P09 complete |

Problems hit and fixed:
- P08 19 reused the ID X-10; the new experiment is X-16 (D-65).
- UE-06's decorator default detects nothing at eb11aec (D-75).
- Brief corrections: 1,614.1 s is the practice baseline, not the 30 samples; "no empty workers" is not an official rule (D-66).
- The first 07 draft failed on an f-string brace; rewritten with a template. Its first k=3 excess range (0.36-2.8 s) was corrected to 0.36-3.46 s after recomputing from E-P9-3.
- 06 D-70 first stated "all three hold" for a two-part rule; rewritten as an either/or.
- 08 had a garbled dependency-footprint row; rewritten.
- 09 rule mapping first misassigned R7/R8 for config, new-file and rename categories; corrected against P08 09 §4. GC-14..16 (inheritance, refactoring, unsupported syntax) were added after re-reading the brief.
- The P09 gate names collided with the P08 milestones G1-G3; renamed AG1-AG7 (D-73).
- The labelling arithmetic showed n = 448 is not reachable in the window; recorded (R-65, D-74).

Boundary compliance:
- No product was built; no starter project was modified.
- The kit was read as data only; neither `make sample` nor score.py was executed (UE-16).
- No patch->test or edit-kind->test table was created; sample answers were used only for aggregate bounds.
- All Phase 2 experiments are PLANNED; ledger rows with placeholders are marked ILLUSTRATIVE.
- The leaderboard was not re-read in P09 (last reading 12:53:21Z, E-P7-0).

## P09 acceptance checklist
- [x] Baseline reproduction specified (15/01, E-P9-1)
- [x] Official scoring represented accurately (15/03, 15/07, E-P9-2)
- [x] Input/output correctness covered (15/02)
- [x] Test-selection safety covered (15/03, 15/04)
- [x] Worker scheduling evaluated independently (15/07, E-P9-3)
- [x] CPU and memory profiling planned (15/08)
- [x] Architectures comparable fairly (15/05, 15/06)
- [x] Ablations defined (15/06)
- [x] Generalization testing defined (15/09)
- [x] Adversarial failure cases documented (15/11)
- [x] Final acceptance gates measurable (15/12)
- [x] Methodology executable locally in Phase 2, except authoritative x86 CPU timing (15/16 §3, R-67)
""")
print("rows", len(rows))
