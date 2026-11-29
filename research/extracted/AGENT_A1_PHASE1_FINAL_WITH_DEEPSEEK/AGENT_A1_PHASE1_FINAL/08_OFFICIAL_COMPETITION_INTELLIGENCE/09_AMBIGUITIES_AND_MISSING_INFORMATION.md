# Ambiguities, conflicts and missing official assets

## 1. Access status

| Asset | Status | Evidence / impact |
|---|---|---|
| Event homepage | Readable, inspected | Event and submission rules available |
| RWX track page | Readable, inspected | Task, runtime, score, fairness and final available |
| RWX `SCORING.md` | Readable, inspected end-to-end (51 lines) | Exact JSON validation and scoring arithmetic available |
| RWX `blast-radius-sample.tar.gz` | Linked; binary fetch rejected by web tool; container download attempt failed | Actual README, sample files, local scorer implementation and starter selector not inspected |
| Shopping track page | Readable, inspected | Task, run limits, baseline, practice/final and starter links available |
| Shopping `rules.md` | Readable, inspected end-to-end (109 lines) | Full data semantics, schemas, generator characteristics and score/runtime rules available |
| Shopping PySpark/DuckDB/Polars starter ZIPs | Linked; binary ZIP downloads rejected | README, Dockerfile, library versions, test scripts and code not inspected |
| Shopping `dev-answer.zip` | Linked; binary ZIP not inspected | Expected CSV content itself not opened |
| Shopping `generator.zip` | Linked; binary ZIP not inspected | Rust generator implementation and CLI internals not inspected; textual generator description is in rules.md |
| Mech track page | Readable, inspected | Game overview, limits, score, practice/final available |
| Mech `protocol.md` | Readable, inspected end-to-end (393 lines) | Protocol, messages, action/observation meaning, game rules and map schema described |
| Mech `mechfight-kit.tar.gz` | Linked; binary TAR.GZ fetch rejected | Starter README, `check/check.py`, Dockerfiles, wrappers, map assets not inspected directly |
| Mech `mechfight.schema.json` | Said to be included in kit; no standalone accessible text link | Exact machine schema not independently inspected; protocol text still provides described message contract |
| Official status page | Linked from homepage; direct open failed in current retrieval | Scoring-fleet operational data not inspected; P03 should retry |

## 2. Ambiguities / clarification register

### A-001 — School email verification

- **Official text:** “Register with your school email.”
- **Unknown:** what verification workflow applies, accepted domains, manual alternative when a student has no institutional email.
- **Impact:** possible registration barrier.
- **Action:** check registration interface or ask `hi@joinbuilders.org` if applicable.

### A-002 — Payout details

- **Official text:** $5,000 per track winner; winners can be paid online regardless of physical attendance.
- **Unknown:** payment rails, timing, tax/withholding, identity paperwork, international transfer support/fees.
- **Impact:** affects prize receipt after winning, not technical participation.
- **Action:** seek organizer confirmation; do not assume a specific payment platform.

### A-003 — MIT scope for pre-existing code

- **Official text:** anything built in the hackathon must be released MIT; prior code and open-source libs can be used and should be named in README.
- **Unknown:** boundary for separately licensed pre-existing private modules and dependency-license conflicts.
- **Impact:** possible release/IP conflict.
- **Action:** preserve provenance, audit licenses and request organizer clarification before including non-MIT proprietary material.

### A-004 — RWX archive contents

- **Official text:** starter archive includes working selector, 30 sample commits with failing tests and local scorer.
- **Unknown:** README instructions, exact file layout, local scorer code and behavior beyond SCORING.md.
- **Impact:** local evaluation commands and sample harness still need inspection.
- **Action:** download/extract archive in local Phase 2; compare embedded scoring document against public `SCORING.md`.

### A-005 — Shopping starter and generator code

- **Official text:** PySpark, DuckDB and Polars starter bundles; 36 fixtures; generator, expected answers and 1M dev check.
- **Unknown:** starter README command details, specific engine versions, test implementation and Rust generator behavior beyond textual rules.
- **Impact:** build/dependency setup and local check workflow cannot be fully validated here.
- **Action:** inspect the chosen starter and generator locally before relying on commands or defaults; rules.md prevails over starter conflicts.

### A-006 — Mech schema/checker implementation

- **Official text:** draft-07 JSON Schema and `check/check.py` are in the starter kit; protocol document explains checker behavior.
- **Unknown:** exact machine schema fields/ranges and executable implementation details.
- **Impact:** action-message contract should be validated from schema and actual checker in Phase 2.
- **Action:** open kit, inspect schema, run conformance checker under exact Docker flags.

### A-007 — Status page access

- **Official reference:** homepage links a status page for queue/scoring fleet.
- **Unknown:** operational status could not be retrieved through current browser call.
- **Impact:** no current queue/scorer health confirmation.
- **Action:** retry direct in browser or signed-in event page in P03/Phase 2.

### A-008 — Live leaderboard semantics

- **Official pages:** leaderboard snapshots show displayed team counts and rows, while homepage explains separate track boards and that only final decides the prize.
- **Unknown:** exact ordering semantics of each rendered row in this extracted snapshot should be confirmed from live expanded boards before treating row order as rank.
- **Impact:** P02 does not interpret top scores or rankings.
- **Action:** P03 must capture live leaderboard timestamp, rank, score, metric direction, board sorting and baseline independently.

## 3. Conflict analysis

No material conflict was found between the readable event homepage and track pages on the submission cutoff: homepage says 11 AM ET; pages say 11 AM EST. November 22, 2026 is under standard time in the US Eastern time zone, so these denote the same time. The homepage's 12 PM ET entry is explicitly the closing ceremony, not submissions close.

Shopping `rules.md` explicitly controls when it disagrees with a starter. No starter-vs-rules comparison was possible because the binary packages were not inspected.

## 4. Claims intentionally not made

- No starter archive or README is claimed to have been inspected.
- No machine-readable Mech JSON Schema is claimed to have been read.
- No local benchmark was executed.
- No current leaderboard ranking or winning probability is inferred from these pages.
- No official payout mechanism is asserted beyond “paid online”.
