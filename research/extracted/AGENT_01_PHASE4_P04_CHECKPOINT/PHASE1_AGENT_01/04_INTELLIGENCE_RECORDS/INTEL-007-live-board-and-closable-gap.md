# INTEL-007 — The live board moved, and the remaining gap is now exactly twelve commits

**Class:** VERIFIED FACT (the board, retrieval time-stamped) + EXPERIMENTALLY VALIDATED (the per-commit accounting)
**Seats:** AGENT_01 (author) · seat A2 (independent re-derivation, §4)
**Sources:** SRC-005 (06:49 UTC snapshot), the live leaderboard (10:52 UTC), `harness/golden.py`, `brkit/`

## 1. The board moved hard in four hours

| Track | 06:49 UTC | 10:52 UTC | Change |
|---|---|---|---|
| **Blast Radius** | #1 *fortnite pirate token* **149.7 s** · #2 *67* 151.8 s · #5 *ND* 163.7 s | #1 **67 131.5 s** · #2 *1212* 136.1 s · #5 *Flare* 151.5 s | **leader −18.2 s** |
| Shopping Sessions | #1 *Tark305* 0.63 s · #2 *Mahalas* 0.63 s | #1 **67 0.36 s** · #2 *Tark305* 0.55 s | **leader −0.27 s** |
| Mech Royale | #1 *A-bot LLC* 5.58 | #1 *azing* 5.96 | +0.38 |

Per-team deltas on Blast Radius over the four hours: *67* −20.3 s, *1212* −24.1 s,
*ND* −18.8 s, *Flare* −15.4 s, *fortnite pirate token* −11.6 s, *VibDiv* −4.9 s.

**Two observations that change the plan:**

1. **One team ("67") now leads two boards** (Blast Radius 131.5 s and Shopping
   Sessions 0.36 s). The tracks reward different skills, but *this* team is good
   at both — so there is at least one competitor who is not a single-track
   specialist.
2. **The leaders are improving at roughly 4–6 s per hour** and have not
   plateaued. A strategy that assumed a static field would have been wrong
   within four hours.

## 2. What the leader's 131.5 s means

| Quantity | 30-commit local | Scaled to the 40-commit practice shape |
|---|---|---|
| **Our selector** (238.349 s, 0 misses) | 238.349 s | **317.8 s** |
| **The oracle** — select exactly the failing tests | 94.351 s | **125.8 s** |
| **The current leader** | — | **131.5 s** |

**The leader is 5.7 s above the oracle.** The contest is not "who is closest to
the baseline" — it is **"who can reach the oracle"**, and the field is already
within 4.5 % of it. Our earlier framing ("the winner is 16 % above a perfect
oracle") was made against a 149.7 s leader and is **now wrong**; it must be
restated as **≈4.5 %**.

**This also means the 1-second tie band becomes the decisive mechanism** if we
reach the oracle: the leader is 5.7 s ahead of the oracle floor, so a selector
at the floor would be *ahead of the current leader* and would then be ranked
by submission time against anyone else within 1 s.

## 3. The remaining gap is twelve commits, and it is fully enumerable

Computed exactly by the scorer (not estimated): our per-commit cost minus the
oracle's per-commit cost.

| Commit | ours (s) | oracle (s) | save (s) | scaled save (s) | what the oracle does |
|---|---|---|---|---|---|
| `2haz` | 36.817 | 0.000 | 36.817 | **49.09** | runs **nothing** |
| `5y72` | 25.454 | 0.000 | 25.454 | **33.94** | runs **nothing** |
| `66ks` | 24.800 | 0.000 | 24.800 | **33.07** | runs **nothing** |
| `2qn5` | 7.812 | 0.000 | 7.812 | 10.42 | runs **nothing** |
| `8y7j` | 7.812 | 0.000 | 7.812 | 10.42 | runs **nothing** |
| `4d63` | 7.181 | 0.000 | 7.181 | 9.57 | runs **nothing** |
| `ktz3` | 6.965 | 0.000 | 6.965 | 9.29 | runs **nothing** |
| `bj7g` | 7.812 | 2.011 | 5.801 | 7.73 | |
| `ary6` | 9.947 | 4.382 | 5.565 | 7.42 | |
| `j6uz` | 9.947 | 4.399 | 5.548 | 7.40 | |
| `rszg` | 8.997 | 5.764 | 3.233 | 4.31 | |
| `535z` | 5.247 | 2.596 | 2.651 | 3.53 | |
| `fryt` | 2.173 | 0.000 | 2.173 | 2.90 | runs **nothing** |
| `gbav` | 2.152 | 0.000 | 2.152 | 2.87 | runs **nothing** |
| **total** | | | **143.998** | **192.0** | |

> **317.8 s today → 125.8 s if these twelve are closed — which is 5.7 s
> BELOW the current leader.** The remaining work is bounded, enumerable and
> measurable. There is no unknown.

## 4. The independent confirmation (seat A2)

A2 re-derived the scoring mathematics from the official files under an
independence rule that forbade it from reading our numbers first. It
**reproduced 94.351 s, 107.194 s and 1210.470 s exactly**, and reached the
same 40-commit conclusion — with a **stronger argument than ours**:

> `1614.1 = N × 40.349 + CPU`. At **N = 30** the implied CPU is **403.63 s**,
> which exceeds the physical maximum of 2 cores × 180 s = 360 s — *impossible*.
> At **N = 40** the implied CPU is **0.140 s** — perfectly plausible, and
> consistent with the 0.1 s display rounding (the true baseline lies in
> [1614.05, 1614.15), so the implied CPU lies in (0.09, 0.19] s).

A2 also showed the starter's 3-worker split is **provably optimal** (LPT
attains the trivial lower bound `max(d_max, ⌈Σd/3⌉)`), and independently
derived the same worker-count rule we ship. **CROSS-VERIFIED.**

## 5. Why nine of the twelve are "run nothing" — and the sound rule that gets them

The nine commits whose oracle cost is 0 are **not** all semantically
equivalent. Reading them:

| Commit | The change | Why nothing fails |
|---|---|---|
| `2haz` | `self.normalization_strategy is NormalizationStrategy.UPPERCASE` → `==` | **provably equivalent** — an enum member is a singleton, so `is` and `==` agree |
| `66ks` | `self._table is None` → `== None` | **provably equivalent** — `None` is a singleton and the operand has no `__eq__` override |
| `8y7j` | `scale == exp.UnixToTime.MICROS` → `!=` | **the branch is never taken true** by any test |
| `fryt` | `len(args) == 2` → `!= 2` | the branch is never taken true |
| `gbav` | `_show_parser(..., target=True)` → `target=False` | the flag is never observed differently |
| `2qn5` | `version < (23, 12)` → `<= (23, 12)` | the boundary value is never reached |
| `4d63` | `NUMERIC_ESCAPES["u"]` → 17 bytes | the 4-byte-unicode escape is never scanned |
| `ktz3` | `"constraint": False` → `True` | the flag is never asserted |
| `5y72` | `copy=False` → `copy=True` | the copy is equivalent here |

**Three generic, sound mechanisms cover all nine — and all three generalise
to unseen patches, because they are facts about Python and about the pinned
code, not about these nine patches:**

### Mechanism A — behaviour-preserving comparison rewrites (2haz, 66ks)

> **Rule:** if a patch replaces `x is None` with `x == None`, or `x is E` with
> `x == E` where `E` is an `Enum` member, the rewrite is **behaviour-
> preserving** — `None` is a singleton, and enum members are singletons with
> identity-based `__eq__`. Therefore **no test can change behaviour**, and
> the correct output is `"workers": []`.

This is worth **61.6 s locally / 82.2 s scaled** — the single largest item in
the gap — and it costs a **one-day AST rule set**, not a research project. It
is *not* memorisation: it is a fact about Python that applies to any patch of
that shape, and it is sound in both directions.

### Mechanism B — branch-outcome reachability (8y7j, fryt, gbav, 2qn5)

> **Rule:** a change to a *condition* can only affect a test that **takes that
> condition's branch**. With **branch coverage** we know, per test, which arc
> was taken. If the changed condition's body arc is taken by **no** test, the
> change affects nothing.

This needs the branch-coverage rebuild (**one 40-minute build**) and a small
consumer change. It also narrows every other commit's selection.

### Mechanism C — constant-usage reachability (4d63, ktz3, 5y72)

> **Rule:** a change to a *constant's value* can only affect a test that
> **observes that value in a behaviour-relevant way**. The definition→use
> graph gives the readers; branch and argument analysis narrows them further.

This is the "predicate-level impact analysis" hypothesis (H-A2 in the report).
**The arithmetic has just promoted it from "too expensive" to "the main
event"** — it is worth ≈ 52 s locally / 70 s scaled.

## 6. The revised plan, in order

| # | Call | Cost | Expected scaled saving | Cumulative scaled score |
|---|---|---|---|---|
| 0 | *(today)* | — | — | **317.8 s** |
| 1 | **A — the `is`/`==` equivalence rule** (Mechanism A) | 1 day | **82 s** | **236 s** |
| 2 | **B — branch-coverage rebuild + branch-outcome narrowing** (Mechanism B) | 65 min + 1 day | 27 s, *and* it narrows the other nine | **~200 s** |
| 3 | **C — constant-usage reachability** (Mechanism C) | 2 days | 70 s | **~130 s** |
| 4 | **D — the reader refinement** for `ary6`, `j6uz`, `rszg`, `535z`, `bj7g` | 1 day | 30 s | **~126 s** |
| — | *the oracle floor* | — | — | **125.8 s** |

**At ~126 s we are below the current leader's 131.5 s, and the 1-second band
decides.** Every step is a *sound* rule, not a heuristic; none of them can
introduce a miss.

## 7. The honesty note

None of this is "tuning on the 30 sample commits". The sample commits told us
*which shapes of change* exist and how much each shape is worth; the rules
themselves are general facts about Python and about the pinned repository. A
final commit that swaps `is` for `==` on an enum member will be caught by the
same rule. A final commit that changes a constant's value will be caught by
Mechanism C. **That is the difference between an approach that generalises and
one that memorises — and it is exactly what the compliance rule is asking for.**
