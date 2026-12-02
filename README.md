# RWX Blast Radius — ātman

> Given a code change to [sqlglot](https://github.com/tobymao/sqlglot), decide which tests can catch it and how to split them across up to 8 workers. Run less and you win; miss a failure and it costs you 300 simulated seconds.

**Status: complete · archived 29 Nov 2026 · public repository · full history intact · nothing left running**

| | |
|---|---|
| Official sample (30 commits) | **99.094 s simulated · 0 missed commits** |
| Oracle floor on the same sample | 94.351 s (4.7 % above the theoretical optimum) |
| Unit tests | 95 / 95 passing |
| Determinism | byte-identical output across seeds 1 / 31337 / 90210 |
| Output hash (30 lines) | `054a8edd58d7c3915187778c9db2d55d48f9446c42a1d7dd0d5bbf2d319ed422` |
| Official board | 442 teams · final results published 22 Nov 2026 · [full board](docs/BOARD_RESULTS.md) |

The number above was **re-measured from this repository on 29 Nov 2026** with the official
scorer (`make sample`), not copied from an old report: the rebuilt image scored
`Simulated: 99.094 s / Misses: 0` and emitted the same output hash recorded on 22 Nov 2026.

---

## 1. The problem

The scorer hands the container a batch of unified diffs against sqlglot pinned at
`eb11aec4be8cb2122afe713a4816662c3f0fb2fa`. For each patch the program prints one JSON line:

```json
{"commit": "k7q2", "workers": [[12, 845, 901], [3, 77]]}
```

Each inner list is one worker's test numbers; `"workers": []` runs nothing, which is the right
answer for a change that breaks nothing. A commit costs the recorded seconds of its busiest
worker plus 2 s per worker; a commit where a failing test was left out costs 300 s more; the
program's own CPU seconds are added. The exact rules are in [SCORING.md](SCORING.md).

## 2. How it works

The engine never executes sqlglot's tests at decision time. It reasons from **pinned-source
evidence** — maps built once from the pinned commit, shipped as plain files — and only widens
to the full suite when a proof cannot be discharged.

**The evidence base** (`maps/`, built by `build/`):

| Map | What it holds |
|---|---|
| `maps/maps.json.z` | per-test coverage of 635 files / 79,190 covered lines, AST spans, reverse imports, fixture traces, source readers, dialect links |
| `maps/type_index.json.z` | type-index relations used by the equivalence prover |
| `maps/precomputed.json.z` | dialect reach + versions, class names, escape observers, class-literal read sites |
| `maps/source_relations.json.z` | source-to-source relations for the call graph |

**The decision ladder** (`src/`), narrowest first:

1. **AST-identical edits** → select nothing (or only source readers, when a test really does
   read the file's text).
2. **Proof rules Z1–Z6** (`src/special_rules.py`) → select nothing, or one proven test, when
   the pinned source discharges the obligation: dead comparison flip, required-arg flag flip,
   copy-kwarg flip, version-boundary flip, escape-table value flip, class-literal constant flip.
   Each rule requires a single changed file, a single changed line, no structural change, and a
   fully discharged proof; any failed guard returns `None` and falls back.
3. **Statement scope** → only the enclosing statement's coverage for condition flips.
4. **Call-graph reachability** → the changed function plus its transitive callers for optimizer
   body edits.
5. **Dialect-only expansion** → only the changed dialect's test module for structural
   parser/generator/dialect changes.
6. **Fixture exactness** → only the tests that consume the changed fixture.
7. **Conservative fallback** → the full suite for anything unknown, unparseable, structurally
   odd, or otherwise unproven.

**Scheduling** (`src/worker_scheduler.py`) is deterministic: it prices each candidate worker
count with the official cost model, picks the cheapest, and fills leftover slack with
zero-cost tests (free insurance that can only lower the risk of a miss).

Full description of the six proof rules, their guards and their honest limitations:
[`experiments/release-v25/RELEASE_REPORT.md`](experiments/release-v25/RELEASE_REPORT.md).

## 3. Verified lineage

Every row was scored with the official `score.py` under the scorer's own limits. Full records:
[`experiments/EXPERIMENT_LEDGER.csv`](experiments/EXPERIMENT_LEDGER.csv) and
[`experiments/BENCHMARK_LEDGER.csv`](experiments/BENCHMARK_LEDGER.csv).

| Step | Simulated | Misses | What changed |
|---|---:|---:|---|
| Conservative baseline | 763.670 s | 0 | run everything, price it honestly |
| v19 | 151.953 s | 0 | call-graph + dialect narrowing |
| v21c | 141.051 s | 0 | AST statement scope, AST-identical → zero tests |
| v22 | 132.377 s | 0 | identity↔equality equivalence prover |
| v24 hybrid | 124.459 s | 0 | union of both equivalence provers |
| **v25 (final, this repo)** | **99.094 s** | **0** | proof rules Z1–Z6 + `maps/precomputed.json.z` |
| _oracle floor_ | _94.351 s_ | _0_ | _exact failing-test selection, evaluator-only_ |

Rejected along the way, with evidence (never silently dropped): exact-line-only scope
(missed `rszg`), class-constant dialect scope (missed `6ze8`), AST-inert early return
(653.099 s), runtime test execution (51–250 s CPU per commit), symbol/name-aware impact
edges (254.865 s). See `experiments/MUTATION_VALIDATION_REPORT.md` and
`experiments/ORACLE_FLOOR.md`.

## 4. On the board

The final board was published on 22 Nov 2026 after the 16:00 UTC cutoff: **442 teams**, winner
`Aqua` at **298.3 s**, baseline to beat **1614.1 s** (316 teams beat it), median 788.8 s.
Full snapshot: [`docs/BOARD_RESULTS.md`](docs/BOARD_RESULTS.md).

This team's board entry, `Sussy's Team`, finished **409 / 442 at 2657.7 s**. That entry was
submitted at **15:23 UTC** — 37 minutes before the cutoff — while the final verified selector
in this repository (99.094 s) was finished at **15:51 UTC**, eight minutes before the cutoff.
The board therefore scores an earlier state of the engine, not the one archived here. No
official rank exists for the archived commit.

## 5. Reproduce it

```sh
git clone https://github.com/Srujan0798/RWX-Blast-Radius-.git
cd RWX-Blast-Radius-

python3 -m unittest discover -s tests -v   # 95 tests
make sample                                # build + run + score the official sample
```

`make sample` prints the simulated seconds and misses, which are exact for the sample set. The
board additionally adds the container's CPU seconds and takes the middle of three runs. The
program never sees `sample/answers.json`; only patches and `tests.json` are mounted.

Build-time notes: the image is `linux/amd64`, so on Apple Silicon use `--platform linux/amd64`
(the Makefile does). The Dockerfile clones sqlglot at the pinned commit, copies `src/` and
three map files, and precomputes AST metadata during the build.

## 6. Repository map

| Path | What it is |
|---|---|
| `src/` | the selector (the product) |
| `build/` | map generation and the candidate harness |
| `tests/` | 95 unit tests |
| `maps/` | pinned-source maps shipped in the image |
| `docs/` | official brief, protocols, board results, operator directives |
| `protocols/` | execution protocols and the continuation pack |
| `experiments/` | every candidate, ledger, mutation audit and report |
| `evaluation/` | official sample (commits, tests.json, answers.json) |
| `release/` | packaged submission artifact + staging copies |
| `research/` | supplied buildathon archives and their safe extractions |
| `provenance/` | SHA-256 provenance for the supplied archives |
| `BACKUP/` | full-tree inventory, SHA-256 manifest, restore guide |
| `HANDOFF.md`, `experiments/state/PROJECT_STATE.md` | the final project state |

## 7. Rules compliance

- **No answer lookup.** No patch-ID, patch-text, edit-kind or sample-outcome table exists in
  the product. Every rule is derived from the pinned source and its shipped maps, which the
  rules explicitly allow.
- **Evaluation data is never read by the product.** `evaluation/sample/answers.json` is
  evaluation-only; it is not copied into the image and not packaged.
- **Conservative on the unknown.** Parse failures, unknown files, structural changes and
  unprovable cases widen to the full suite. The engine fails safe, never quiet.
- **Public, intact, restorable.** The repository is public and every commit is preserved; the
  complete tree is also mirrored byte-for-byte in the release assets below.
- **Submission-size artifact.** The compliant submission artifact is
  `release/RWX_BLAST_RADIUS_FINAL.zip` (1.5 MB, well under the 20 MB repository limit),
  SHA-256 `28165a840163d263505f8e00c7927eccccd4fead262930c33a4e12ded3dac3dc`.

## 8. Archive and restore

Everything is on GitHub, including the parts git cannot store (12.4 GB total).

```sh
git clone https://github.com/Srujan0798/RWX-Blast-Radius-.git
gh release download backup-full-2026-11-29 --repo Srujan0798/RWX-Blast-Radius-
tar --zstd -xf RWX-Blast-Radius-FULL-BACKUP.tar.zst -C /path/to/restore/
shasum -a 256 -c BACKUP/SHA256SUMS.txt
```

- Release `backup-full-2026-11-29` → [`RWX-Blast-Radius-FULL-BACKUP.tar.zst`](https://github.com/Srujan0798/RWX-Blast-Radius-/releases/tag/backup-full-2026-11-29)
  (the whole tree, including the two 5 GB observation-evidence files and the 115 MB archive)
  and `SQLGLOT-WORKTREE-PACKS.tar.zst` (byte-exact upstream git metadata for the nine
  sqlglot mutation worktrees).
- `BACKUP/SHA256SUMS.txt` — a SHA-256 for all 11,887 files; `BACKUP/FILE-INVENTORY.txt` —
  every path with its size; `BACKUP/RESTORE.md` — step-by-step restore.
- Branch `archive/conservative-277516d` — the conservative selector variant (277516d).
- `docs/session/` — the full working transcript of the final session (every prompt, every
  thinking block, every tool call and result) and an index of all eight build sessions;
  the raw `opencode export` JSONs ship as the `RWX-SESSION-ARCHIVE.tar.gz` release asset
  and re-import with `opencode import <file>.json`.

Official documents: [challenge brief](docs/OFFICIAL_CHALLENGE_BRIEF.md) ·
[scoring rules](SCORING.md) · [official track](https://www.joinbuilders.org/buildathon/tracks/blast-radius) ·
[phase-one protocol](docs/L1-11_combined_phase-1.md) ·
[combined protocols](docs/L01-L08_COMBINED_PROTOCOLS.md) ·
[execution pack](protocols/00_START_HERE.md)

## 9. What this was

A nine-day, multi-agent build against one hard constraint — never miss a failing test — with
the score as the only honest metric. It started at 763.670 s, reached 99.094 s with zero
misses, and closed at a measured 4.7 % above the theoretical optimum on the official sample.
The repository keeps every rejected experiment with its evidence, because the negative results
are what make the positive ones trustworthy.
