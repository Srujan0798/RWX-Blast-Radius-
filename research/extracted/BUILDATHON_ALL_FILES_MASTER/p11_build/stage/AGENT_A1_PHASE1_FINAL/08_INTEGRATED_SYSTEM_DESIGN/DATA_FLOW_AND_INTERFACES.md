# DATA FLOW AND COMPONENT INTERFACES

Implementation-ready contracts for the corrected INTEGRAL architecture. Formats: pure Python
dicts/ints and compact JSON/SQLite-like stores — deterministic and CPU-cheap. Original module
names (M1–M10, A1–A8, DS-1) preserved in the original dossier's 14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/.

## I1. Metadata store (produced by A; consumed by F/G/I/J/L)

```
meta/ (plain files in the image; readable by 'nobody'; keyed by TEST-ID STRING — COR-06)
  tests.json-derived:  number ↔ id ↔ file ↔ seconds_ms (joined LIVE at load)
  L1 coverage-hash:    file/def → [test IDs]           # from permitted build-time runs
  L1b refinement:      def → [test IDs] + checksums    # earn-in precision
  L2 name elements:    name_elem → [test IDs]          # module tier default
  L2b imports:         module → importers (reverse closure)
  L1f fixtures:        conftest/fixture → [test IDs]
  R-rules:             module-path strings, parent-package chains
  durations:           test ID → ms (ALWAYS read live from tests.json at runtime)
  skipped:             set of IDs (never selectable)
```

Budget: repo ≤ 20 MB hard (working target ≤ ~12 MB); plain-file formats; completeness
assertion at build (COR-07); runtime opens read-only (disk is read-only; writes only to /tmp).

## I2. Runtime internal pipeline (per commit)

| Stage | Input | Output | Owner | Hardening |
| --- | --- | --- | --- | --- |
| enumerate | `/data/commits` DIRECTORY | commit-id list (authoritative) | M | COR-05: every file gets a line |
| parse | `<id>.patch` | ChangedFile records | B | parse-fail → safe plan |
| analyze | changed .py contents | symbols + changed-line map | C/D | stdlib ast only |
| classify | change records | characteristics (policy-scoped) | D | no kind→tests tables |
| select | changed symbols + layers | plan via WALL union → expansion | I/J | one-way escalation; AEGIS gate default-OFF |
| schedule | plan + LIVE durations | k* and workers lists | K/L | exact W≤2; bounded search W≥3 |
| emit/validate | workers | stdout lines | M | nine rejection codes guarded; ≤2 MB; numbers validated live |

## I3. Output (stdout) — exact official contract [V]

One JSON object per commit `{"commit": "<id>", "workers": [[ints...]]}`; UTF-8; ≤ 2 MB total;
whole numbers only; no duplicates; numbers ∈ live tests.json; ≤8 non-empty workers; every
enumerated commit exactly one line. Rejection codes: not_utf8/not_json/wrong_shape/
unknown_commit/repeated_commit/unknown_test/repeated_test/too_many_workers/missing_commit.

## I4. Error contract (J/M)

Any exception or trigger → deterministic escalation for that commit; the emitter always
produces a legal plan per enumerated commit; internal failures never surface as stdout noise.

## I5. Telemetry (stderr only)

Per run: commit id, level/rung, plan cost class, |S|, selected seconds, k*, makespan, replica
score. Human-off unless debug flag; keep CPU cost negligible.

## I6. Configuration

Frozen constants compiled at build (tier toggles, gate thresholds, rung prices). No runtime
config files beyond /data inputs; no environment variables required; HOME=/tmp.
