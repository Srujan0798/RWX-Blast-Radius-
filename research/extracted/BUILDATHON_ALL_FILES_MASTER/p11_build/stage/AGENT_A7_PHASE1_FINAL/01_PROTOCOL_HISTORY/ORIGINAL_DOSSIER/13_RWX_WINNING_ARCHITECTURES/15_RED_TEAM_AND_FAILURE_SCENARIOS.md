# 15 — RED TEAM AND FAILURE SCENARIOS

P07 FILE 15 | AGENT A1 | 2026-11-21 | Protocol refined §19 ("red-team assessment identifies ways the
preferred architecture could fail") + first list §16/§7 (generalization risks, fallback behaviour).
Every scenario states the loss mechanism and the designed countermeasure. Where no countermeasure
exists, it is said plainly.

---

## 1. Failure scenario register (R = red-team scenario)

| # | Scenario | Loss mechanism | Countermeasure | Residual |
| --- | --- | --- | --- | --- |
| R1 | Comment-only patch changes `__doc__`/doctest-relevant text | layers see "no bytecode change" for pure `#` comments; behavior CAN change (official warning) | docstrings DO change bytecode → L2 fires; pure `#` → L1 file-hash fires → file-level response; empty never assumed from patch appearance | a comment-only edit with zero coverage on that file → gate decides; calibrated, not certain |
| R2 | Patch breaks a test file's import chain | ALL tests in that file fail at once → any partial selection of it = miss | import-failure insurance rule (07 §4): ast.parse changed files + structural delta → whole importing test files | import breakage caused by a file we did not re-parse (e.g., stale .pyc semantics) — no case identified; monitor |
| R3 | Registry string rename ("Select" → mapping key) | dispatch by string invisible to AST Name analysis | string-literal edges (05 §4); T3 inclusion | novel string-building (f"Se"+"lect") — not statically visible; L3 trigger audit lists such sites at build |
| R4 | Uncovered-branch behavior change (exception path added) | coverage record blind → L1 empty; graph may miss if no name flow | L2b import backstop + L2 reachability + trigger registry; T2 catches module-level coverage | behavior change with no static trace at all — only the gate's conservatism helps; documented residual |
| R5 | Monster test #1490 (28.817 s) implicated by an unseen parser change | any selector that excludes it misses (300 s); any selector that includes it pays ≥ 28.8 s floor | coverage map naturally includes it for parser changes (it exercises parser limits); inclusion cost ≤ 30 s vs 300 s miss — clear trade | none: the trade is priced by arithmetic, not guesswork |
| R6 | Patch adds a NEW module imported by existing code | no baseline coverage/checksums for new file | new-file rule: classify as source, L2b importers of its importers; orphan rule expands | new module with zero importers and zero tests → gate territory |
| R7 | conftest.py / fixture definition change | global fixture semantics shift | L1f fixture closure; conftest changes route to dependent files; risky patterns → full suite | pytest plugin semantics beyond recorded fixtures — partial |
| R8 | Config change (setup.py, pyproject, requirements) | packaging/imports change globally | R-rule: FULL SUITE, unconditional | none needed |
| R9 | Sample-batch mix differs from final (unseen kinds, R-008/R-032) | calibrated thresholds (θ0) outside support | final-build recalibration (E-10), conservative θ, disable-on-thin-evidence; corpus stratification (H-09) | genuinely novel kind — accepted residual, covered by layered supersets |
| R10 | Our process crashes mid-batch | partial stdout → missing_commit → ALL 3 runs invalid → catastrophic | fail-safe emitter (13 §4): exception → full-suite plans for remaining commits; E-19 validates | a hang (not crash) → wall-clock breach; mitigated by no-subprocess design + simple pipeline |
| R11 | Flaky test or SKIP_INTEGRATION ambiguity | middle-of-3 needs all runs valid; our output is static (no test execution) → our runs are deterministic | determinism by construction (13 §3); no wall-clock logic | scorer-side flakiness is out of our control; nothing to do |
| R12 | Artifact deserialization bug at runtime | wrong map → wrong selection → miss | magic header + version + row-count checksums; integrity failure → full-suite defensive mode (09 §7) | none identified |
| R13 | stdout > 2 MB | run rejected | worst case ≈ 0.5 MB (60 × full-suite line ≈ 8 KB each) — structural margin; asserted in E-19 | none |
| R14 | Duplicate/unknown/skipped test number emitted | repeated_test/unknown_test rejection | bitset construction + number-range assertion | none |
| R15 | Tie-band loss by seconds | equal-score rivals ranked by earliness | D-016 ladder: early defensible submission; CPU thrift; deterministic rounding (halves-up rule understood) | frontier mobility (R-014) — strategic, not technical |

## 2. How the preferred architecture (INTEGRAL) could lose — the five honest paths

1. **A single unpriced miss**: any dynamic-language behavior invisible to ALL layers on an unseen kind
   (R4/R9). This is the only path that turns a 150 s-class submission into a 450 s-class one instantly.
2. **CPU hubris**: an artifact or step that measures fine in dev but breathes differently on the amd64
   scorer box → 20 s cap breached → the margin we fought for leaks away (E-16/E-19 are the guards).
3. **Complexity bugs**: the name graph is the most bug-prone component; a silent Def/Use omission is a
   production miss, not a test failure — the E-14 corpus is the binding backstop, and if it cannot be
   made clean in time, BULWARK-without-L2 still beats a broken L2.
4. **Over-selection creep**: one miscalibrated layer (fixture map, trigger over-fire) quietly adds
   heavy-file selections to many commits — visible only via E-13/E-18 efficiency ratios.
5. **Compliance surprise**: a strict audit reading of non-enumerated artifacts (12 §3) — mitigated by
   documentation and the documented SENTINEL fallback posture.

## 3. Fallback ladder (failure of a component → configuration that survives)

```
L2 broken/unsafe      → BULWARK minus L2 (L1+L1b+L2b+L3+gate+PIVOT)
L1b unsound           → file-level BULWARK
gate uncalibratable   → defensive floor (no empty plans)
any artifact corrupt  → full-suite defensive mode (valid output guaranteed)
everything on fire    → SENTINEL + PIVOT (pre-built, hours to deploy, audit-trivial)
```

## 4. Adversarial self-check against the rules (P10 will re-run this)

- Is any artifact a function of sample answers? No — audit table 12 §2.
- Is any rule a function of "kind of edit → tests"? No — policy-vs-table ruling D-039.
- Is anything claimed EXPERIMENTALLY VALIDATED before E-11..E-20 ran? No — labels enforced.
- Does any layer depend on runtime network/processes/state? No.
- Could the product be rebuilt from public sources after the final rebuild? Yes (D-028 posture).
