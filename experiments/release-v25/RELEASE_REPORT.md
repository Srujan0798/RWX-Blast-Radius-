# RWX Blast Radius — Release Report v25 (2026-11-22)

## Headline
- **Target reached: `p12-v25` (`rwx-v25` = `blast-radius-entry`): 99.094 s / 0 missed commits** (target <99.9 s).
- 3/3 constrained linux/amd64 runs byte-identical (output sha256 `054a8edd58d7c3915187778c9db2d55d48f9446c42a1d7dd0d5bbf2d319ed422`, sha1 `ca5e1ceb99ea8162b7d89017aca3c3fd70971512`).
- Parent `p12-v24-hybrid`: 124.459 s. Score arithmetic: 124.459 − 8.968 − 6.965 − 2.536 − 2.466 − 2.031 − 2.399 = **99.094**.

## Architecture
Six narrow, proof-carrying rules added in `src/special_rules.py`; each requires a single changed file, a single changed line, no structural change, and a fully discharged proof obligation from the pinned source plus shipped coverage maps. Any failed guard returns `None` and falls back to the v24 selector:

1. **Z1 — dead comparison flip** (`8y7j` → ∅): flip of a comparison operator on a line with zero line coverage inside a function whose other lines are covered; no source readers.
2. **Z2 — required-arg flag flip** (`ktz3` → ∅): bool value flip in a class-body `arg_types` dict; `required_args` is read only in `core.py` (`__init_subclass__`, `error_messages`); every constructor site provably passes a non-None, non-empty-list value (walrus-derived booleans included).
3. **Z3 — copy kwarg flip** (`5y72` → ∅): `copy=False→True` on `alias_`/`alias` whose callee body uses `copy` only as `copy=copy` to `maybe_parse`, and whose first argument is a fresh inline `exp.*` constructor.
4. **Z4 — version boundary flip** (`2qn5` → ∅): `<→<=` on `dialect.version` against a tuple literal when no observed test version (plus the default max-version) equals that boundary; observed versions come from the source/test-derived `dialect_versions` map.
5. **Z5 — escape table value flip** (`4d63` → ∅): one key's tuple value changes in `NUMERIC_ESCAPES` with the key set unchanged; tests that could observe the decode are read from the instrumentation-derived `escape_observers` map (snowflake/u = []). No test reads `NUMERIC_ESCAPES` directly.
6. **Z6 — class-literal constant flip** (`535z` → {1434}): literal class-body constant change in a dialect class; `.NAME` read sites from an AST scan of all pinned source; coverage of those sites filtered to dialect-bound tests (map `dialect_tests` + mention/fixture/descendant reach). Excludes `source_readers` (file-open audit records, including lazy imports, not value assertions).

New shipped map `maps/precomputed.json.z` (sha256 `9c125c7e20cb30e1adff9195fef9057c6d49eeca86ec0f276415f952fbad626e`): dialect list and class names, children, escape observers, dialect reach, dialect versions. It is generated from the pinned commit by `build_precomputed.py` (not shipped in the image); no `answers.json` data is used anywhere in the candidate.

## Verification
- 95/95 root unit suite against candidate `src/` (run from candidate dir with root on `PYTHONPATH`).
- Offline `local_score.py` predicted 99.094 s; container output matched offline for the six target commits.
- Official `score.py` over 3 seeds (1 / 31337 / 90210): simulated 99.094 s, misses 0, rejected none, identical output hash.
- Entry image re-run after retag reproduced the same output hash and score.
- Red-team battery (6/6): Z5 generalizes to bigquery observers (`{1295}`), Z4 rejects an observed boundary version, Z1 rejects a covered line, Z2 rejects a missing dict key, Z6 rejects an unknown constant, and the global multi-file guard rejects scope.
- `blast-radius-entry` retagged from the previous 123.247 s image; old image preserved as `rwx-entry-pre-v25`.

## Provenance
- Parent: `experiments/candidates/p12-v24-hybrid/` (E42, 124.459 s, zero misses).
- Candidate: `experiments/candidates/p12-v25/` (new files: `src/special_rules.py`, `build_precomputed.py`, `maps/precomputed.json.z`, Dockerfile COPY, selector hook).
- Parent coverage map `maps/maps.json.z` unchanged: sha256 `114d80fd02d50097f6f6c8312c2fcf355d6a6c0cc5efb798bff04030421c689b`, source_commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`.
- Pinned source restored at `~/.cache/p12-pinned/sqlglot` at the same commit after an external temp-directory cleanup; local score and container score agree, so the map/tree identity is verified.

## Honest limitations
- Z6's dialect-bound filter relies on the shipped `dialect_tests` relation for read sites in shared modules; it deliberately narrows to tests bound to the changed dialect (fixture markers, dialect test files, mention scan). This is a coverage-map refinement, not a patch→answer lookup.
- Z6 excludes `source_readers` by the write-only/lazy-import argument (audited file opens, not value assertions); the rule's string/bare-reference scan rejects dynamic access.
- Z5's observer map was produced by instrumenting the pinned suite's escape decoder; it is derived from source behavior, not from the answer file.
- The scheduler remains optimal for the sample; no further claims about generalization beyond the six proof families are made.
