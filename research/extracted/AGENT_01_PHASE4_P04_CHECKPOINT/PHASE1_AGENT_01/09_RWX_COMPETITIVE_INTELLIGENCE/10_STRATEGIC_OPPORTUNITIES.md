# 10 — STRATEGIC OPPORTUNITY REGISTER

Ranked by **competitive impact × implementability**, not by novelty. Every
opportunity names the scoring mechanism it exploits and the experiment that
would validate it. **No entry is claimed as a proven achievable result.**

---

### O-01 — Reach the oracle floor on the twelve-commit gap
| | |
|---|---|
| **Principle** | Three *sound* mechanisms convert "a change that cannot affect any test" and "a change that affects fewer tests" into provable decisions. |
| **Scoring mechanism** | The 300 s miss penalty vs millisecond-scale precision; the 0-cost empty selection. |
| **Potential improvement** | **109.7 s scaled** (235.6 → ≈125.9 s), which is **below today's leader (131.5 s)**. |
| **Complexity** | Mechanism A: **done** (1 day). B: 1 day + a 40-minute build. C: 2 days. D: 1 day. |
| **Evidence** | The gap is enumerated per commit by the official scorer (INTEL-007 §3). Mechanism A is **measured**: 238.349 → 176.732 s, zero misses. |
| **Unknowns** | whether B/C/D reach their per-commit targets; the unseen mix. |
| **Risk** | Low — each mechanism is *sound* (removes only provably-unaffected tests). |
| **Phase 2 experiment** | Build the branch map; measure per-commit deltas; re-run the golden gate and the held-out set after each mechanism. |

### O-02 — Win the submission-time tie-break
| | |
|---|---|
| **Principle** | The final groups entries within 1.0 s of the best and ranks them by submission time, earliest first. With ~28 teams likely inside the band, the timestamp decides dozens of places. |
| **Scoring mechanism** | The final tie rule. |
| **Potential improvement** | The difference between first and (say) tenth place inside the band. |
| **Complexity** | **An hour, once, and a policy.** |
| **Evidence** | The rule is quoted verbatim on the track page; the board exposes per-team submission timestamps (`02_COMPLETE_SCORE_REGISTER.csv`). |
| **Unknowns** | whether the band engages at all (the final spread is unknown). |
| **Risk** | Low, **if** we never spend a slot on an unvalidated candidate: the band only matters if we are already within 1 s of the best. |
| **Phase 2 experiment** | Submit candidate #1 as soon as the golden gate passes; keep every later candidate's score and timestamp; at the pick, apply the rule literally. |

### O-03 — Probe the submission-rate limit
| | |
|---|---|
| **Principle** | The limit is a policy the organisers say they relax when the queue is short; the queue is empty and utilisation is ~30 %. |
| **Scoring mechanism** | More submissions = more measured iterations = more chances to close the gap before the cut-off. |
| **Potential improvement** | Potentially doubles our iteration budget in the final 28 h. |
| **Complexity** | One submission. |
| **Evidence** | 177 telemetry samples: queue 0 in 168, utilisation 27–50 %, wait 180 ms (`05_SUBMISSION_ACTIVITY.md`). |
| **Unknowns** | the relaxed limit; whether a second hourly submission is accepted or rejected. |
| **Risk** | Low — a rejected submission does not change our best score; it only consumes the slot. |
| **Phase 2 experiment** | Submit a second time within an hour once, deliberately, with a validated output. |

### O-04 — A published, auditable map
| | |
|---|---|
| **Principle** | "Top entries are read." A repository that makes its provenance obvious converts a compliance risk into a demonstration. |
| **Scoring mechanism** | None directly — it protects the score. |
| **Potential improvement** | Avoids a disqualification (F9). |
| **Complexity** | ~2 h of writing. |
| **Evidence** | The rule is quoted; A3 produced a four-question decision procedure we can satisfy. |
| **Unknowns** | the reviewer's judgement. |
| **Risk** | Low effort, high tail-value. |
| **Phase 2 experiment** | The **P12-a email** (blueprint) — get a one-line ruling *before* we ship. |

### O-05 — Zero-miss insurance on low-confidence commits
| | |
|---|---|
| **Principle** | One miss costs 300 s ≈ 2.3× the entire leaderboard score; over-selecting costs seconds. |
| **Scoring mechanism** | The flat per-commit miss penalty. |
| **Potential improvement** | Converts a possible 0 into a certain 1, at a cost of seconds. |
| **Complexity** | ~1 day (the tier ladder + the edge-case table). |
| **Evidence** | 300 s vs a 103.047 s suite — a 2.9× asymmetry, measured. |
| **Unknowns** | the right confidence signal for each patch kind. |
| **Risk** | Low; it costs score, not prizes. |
| **Phase 2 experiment** | Measure the per-tier cost and per-tier miss rate on the held-out set; pick thresholds that make the miss rate zero. |

### O-06 — Keep the CPU contribution near zero
| | |
|---|---|
| **Principle** | CPU seconds are **added to the score**, and the final's tie band is 1.0 s. |
| **Scoring mechanism** | The `+ C` term in the score. |
| **Potential improvement** | ~4 s of score, and a smaller risk of straddling the band. |
| **Complexity** | **Done** — per-file lazy map + precomputed model: 6.2 s → 1.8 s CPU. |
| **Evidence** | Measured on the product, standalone. |
| **Unknowns** | the scorer's filesystem latency (ours is NAS-backed and pessimistic). |
| **Risk** | Low. |
| **Phase 2 experiment** | Measure CPU inside the real container; keep it < 0.5 s. |

### O-07 — A held-out set that predicts the final
| | |
|---|---|
| **Principle** | 30 practice commits cannot measure a 60-commit generalisation gap. A self-built, *real-suite-labelled* set can. |
| **Scoring mechanism** | Indirect — it protects the score. |
| **Potential improvement** | Turns "we believe we generalise" into a number. |
| **Complexity** | ~4 h (the generator exists; the oracle runner exists). |
| **Evidence** | The generator mints 38 mutations across 7 kinds; the runner applies a patch and runs the real suite. |
| **Unknowns** | whether our kinds match the organisers'. |
| **Risk** | Low, and it is the highest-information action available. |
| **Phase 2 experiment** | Run P9 over ≥ 25 mutants; report the miss rate per kind. |

### O-08 — Exploit the "breaks nothing" structure without memorising it
| | |
|---|---|
| **Principle** | 12 of 30 sample commits break nothing. Detecting "this change cannot affect any test" *soundly* is worth more than any other single capability. |
| **Scoring mechanism** | The 0-cost empty selection. |
| **Potential improvement** | Already realised in part: Mechanism A closed two of them (61.6 s local). |
| **Complexity** | Mechanism A done; B and C are the remaining two. |
| **Evidence** | Per-commit accounting; Mechanism A measured. |
| **Unknowns** | how many of the *unseen* commits are of this shape. |
| **Risk** | The **compliance** risk of edit-shaped rules — hence O-04/P12-a. |
| **Phase 2 experiment** | Extend the mutation generator to produce behaviour-preserving edits of several kinds and check the rules fire on all of them. |

### O-09 — Use the wait: score history we cannot see
| | |
|---|---|
| **Principle** | The board shows only each team's best. If we snapshot it every 2 minutes we get the *rate* of improvement of the top 20, which is a better predictor of where the leader will be at the cut-off than the current value. |
| **Scoring mechanism** | Indirect — it sets our target. |
| **Potential improvement** | A better "first-place challenging target". |
| **Complexity** | **Already running** (`/workspace/snapshots/`, every 120 s). |
| **Evidence** | The 06:49 → 10:30 movement: ≈5 s/hour at the front. |
| **Unknowns** | how the rate behaves as the leader approaches the floor. |
| **Risk** | Negligible. |
| **Phase 2 experiment** | Keep the snapshotter running until the cut-off; recompute the target every hour. |

### O-10 — Import-time state diffing *(the highest-value NEW mechanism, from a public 138.1 s implementation)*
| | |
|---|---|
| **Principle** | Fingerprint the **class attributes and module globals** of the pinned tree at build time; at run time, fingerprint the *patched* tree and diff. A changed class attribute is an import-time effect that **line coverage cannot see** — because it executes before any test runs. Map the changed attribute to the tests that read it (via a recording descriptor). |
| **Scoring mechanism** | Converts "the file is imported by everything" into "this *attribute* is read by these tests" — precision without recall loss. |
| **Potential improvement** | the three remaining class-scope commits — `4d63` (7.2 s), `ktz3` (7.0 s), `5y72` (25.5 s) ⇒ **≈39.6 s local / 52.8 s scaled**. |
| **Complexity** | ~2 days: a build-time fingerprint pass + a run-time diff + the reader map we already have. |
| **Evidence** | The technique is **publicly documented** in a top-3 team's repository (`jklein07/blast-radius`, 138.1 s). We implement it ourselves, from the pinned commit. |
| **Unknowns** | whether our reader map is precise enough to exploit it; the runtime cost of fingerprinting. |
| **Risk** | Medium — a fingerprint diff is a *value* comparison, so it must be exact; but it is a *dependency* claim, not an outcome claim. |
| **Phase 2 experiment** | Build the fingerprint for the pinned tree; measure how many of the 30 sample commits it explains (target: `4d63`, `ktz3`, `5y72` → 0). |

### O-11 — Generalise the operator-swap rule beyond `is`/`==`
| | |
|---|---|
| **Principle** | Our Mechanism A handles `is`↔`==` on singletons. The general form is **operator-swap value profiling**: for a changed comparison operator, determine which tests would actually see a different result. That covers `<`↔`<=`, `>`↔`>=`, and `is`↔`==` on non-singletons. |
| **Scoring mechanism** | Precision at zero recall cost. |
| **Potential improvement** | `2qn5` (`<` → `<=`) is the one sample commit this would close: **7.8 s local / 10.4 s scaled**; and it generalises to a whole class of unseen patches. |
| **Complexity** | ~1 day on top of Mechanism A. |
| **Evidence** | the same public blueprint documents it. |
| **Unknowns** | how to decide "the alternative changed the result" without running the tests. |
| **Risk** | Medium — the same letter-vs-purpose question as Mechanism A (see P12-a). |
| **Phase 2 experiment** | Extend the mutation generator with operator-swap edits of several kinds and check the rule fires on all of them. |

### O-12 — Per-test coverage by forking, instead of patching the pool hole
| | |
|---|---|
| **Principle** | Our `poolfix.py` *corrects* the fact that a spawned process pool hides the pickling path. Forking one process **per test** removes the hole by construction — every test's coverage is measured in its own process. |
| **Scoring mechanism** | Recall protection (a miss is 300 s). |
| **Potential improvement** | Zero score change, but it removes an entire class of silent failure — and the public blueprint uses it. |
| **Complexity** | ~1 day, plus a much longer build (1621 processes). |
| **Evidence** | `jklein07` uses `sys.monitoring` per test in a forked process. |
| **Unknowns** | build time (the 10-minute limit does not apply to *our* map build, which is done locally) |
| **Risk** | Low. |
| **Phase 2 experiment** | Fork-based coverage for the optimizer tests only, and compare its map against the patched one. |

---

## Prioritisation

| Rank | Opportunity | Impact | Cost | Do when |
|---|---|---|---|---|
| 1 | **O-01** the twelve-commit gap | **decisive** | ~4 d | now — it *is* the work |
| 1b | **O-10** import-time state diffing | **decisive** (≈53 s scaled, and it is the *public* 138.1 s technique) | ~2 d | now, in parallel with O-01 |
| 2 | **O-02** the tie-break | decisive if we reach the floor | 1 h | now (it is a policy, not a project) |
| 3 | **O-04** the compliance ruling | protects everything | 30 min | **hour one** |
| 4 | **O-07** the held-out set | protects everything | 4 h | after the first mechanism lands |
| 5 | **O-03** the rate probe | could double the iteration budget | 1 submission | with candidate #1 |
| 6 | **O-05** the insurance ladder | protects against +300 s | 1 d | alongside O-01 |
| 7 | **O-06** CPU | ~4 s | done | keep it done |
| 8 | **O-09** the snapshotter | better targets | running | keep it running |
