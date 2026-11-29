# SOURCE VALIDATION — how each class of source was checked

## Rule applied

The track pages are **the authority**. Summaries, blog posts and the protocol
charter's own restatements are *secondary*: where they disagree with the
organisers' files, the organisers win. Where the organisers' files are silent,
the disagreement is recorded as an open question, not resolved by guessing.

## Evidence that the official sources were read, not summarised

| Check | Method | Result |
|---|---|---|
| The three track pages | downloaded with `curl` at 06:12 UTC; text extracted from the rendered HTML | full problem statements, limits, tie rules, final formats, leaderboard snapshots |
| The scoring arithmetic | re-implemented from `SCORING.md` and compared against the organisers' own `score.py` on four independent selections | agreement to **0.001 s** on all four (baseline, oracle, file-level oracle, import-graph) |
| The test list | `pytest --collect-only` on sqlglot @ `eb11aec` compared against `tests.json` | **1621 node IDs in byte-identical order**; the organiser's set is those minus the one skipped test |
| The test outcomes | full coverage build reports `1620 passed, 1 skipped, 25440 subtests passed` | matches the organiser's 1620 numbered tests exactly |
| The "40 practice commits" claim | derived, not disclosed: 1614.1 ÷ 40.349 = **40.003** | see INTEL-002 |

## Where a secondary source contradicted the primary

- A web-search snapshot reported **77 / 67 / 75 teams** for the three boards;
  the live pages report **162 / 163 / 168**. The live pages win; the search
  snapshot is stale. Both retrieval times are recorded, and the difference is
  called out wherever team counts are used.
- The starter README for Track B warns that DuckDB's CSV reader "differs from
  `rules.md`". Our own workstream then **measured** the difference: with
  `ignore_errors=true` the sniffer falls back to the no-quote dialect and
  **≈85 % of rows (847 k of 1.07 M) are silently corrupted with no error
  raised**, and the surviving row set depends on the *file list* rather than
  on the file. `rules.md` wins, as the track page itself says.

## Sources deliberately NOT used as authority

| Source | Why excluded |
|---|---|
| The organiser's leaderboard for *final* results | Only practice exists at P01; "only the final counts" |
| Any blog claiming a score for this event | No verifiable run |
| The `search` snapshot of the leaderboard | Stale (above) |
| Model-generated claims about competitor repos | Replaced by direct GitHub API fetches — see the Skills record |

## Open questions carried forward

1. **Is the Track B board number at 1 M or 20 M scale?** The rules describe the
   metric as a hidden ~20 M-event run, but our own measurement says 0.63 s at
   20 M would require **2.9 GB/s end-to-end**, which DuckDB's CSV reader alone
   cannot reach. **INFERRED** answer: the published number is at the small end
   of the scale. **Not stated by the organisers.** Flagged for P03.
2. **Does the organiser's environment differ from ours anywhere?** Our
   collection and our pass/skip counts match exactly. The *process pool* is the
   one known behavioural difference and it is handled explicitly — INTEL-003.
