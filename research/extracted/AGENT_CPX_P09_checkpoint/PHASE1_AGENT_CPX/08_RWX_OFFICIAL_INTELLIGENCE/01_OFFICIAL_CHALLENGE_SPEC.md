# 01 — Official Challenge Specification (requirement catalogue)

Every row is a requirement found in an official source, given an ID so later protocols can trace it (`09_REQUIREMENTS_TRACEABILITY.md`).
Sources: S-002 track page (https://www.joinbuilders.org/buildathon/tracks/blast-radius, uncached, about 10:02 UTC on 2026-11-21); S-003 SCORING.md (https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md?inline=1); S-004 kit README (inside https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/blast-radius-sample.tar.gz, snapshot `01_OFFICIAL_SOURCES/snapshots/blast-radius_kit_README.md`); S-001 homepage.
Class: **VERIFIED FACT** where the wording is quoted or closely paraphrased. **CROSS-VERIFIED** where two official documents state it independently.

## Problem statement
"Given a code change, pick the tests that can catch it. Run less and you win; miss a failure and it costs you." Batch of changes to sqlglot (Python SQL parser) at commit `eb11aec4be8cb2122afe713a4816662c3f0fb2fa`. For each change, "say which of its tests to run and how to split them across up to 8 workers." "Most changes break at least one test. Some break nothing at all, and the right answer for those is to run nothing." (S-002)

## Requirements

| ID | Requirement | Source | Class |
| --- | --- | --- | --- |
| RQ-01 | Input `/data/commits/<id>.patch`: one unified diff against the pinned commit; id = file name without `.patch` | S-003, S-002, S-004 | CROSS-VERIFIED |
| RQ-02 | Each patch stands alone: "none builds on another" | S-004, S-002 | CROSS-VERIFIED |
| RQ-03 | Input `/data/tests.json`: `{"tests":[{number,id,file,seconds}], "skipped":[ids]}`; numbers 0…N−1 with no gaps, in listed order; 3-decimal seconds | S-003 | VERIFIED FACT |
| RQ-04 | Skipped tests "cannot fail and have no number" | S-003 | VERIFIED FACT |
| RQ-05 | Output: one JSON line per commit on stdout, `{"commit": id, "workers": [[…],…]}` | S-003, S-002, S-004 | CROSS-VERIFIED |
| RQ-06 | At most 8 workers after empty ones are dropped; no repeated test; only numbers from tests.json | S-003, S-002 | CROSS-VERIFIED |
| RQ-07 | The 8 validation rules in fixed order, plus `missing_commit` and `not_utf8` | S-003 | VERIFIED FACT |
| RQ-08 | Logs to stderr; any non-answer stdout line or > 2 MB stdout rejects the run | S-002, S-004 | CROSS-VERIFIED |
| RQ-09 | Cost = busiest worker's recorded ms + 2 s per worker; 0 if no workers | S-003, S-002 | CROSS-VERIFIED |
| RQ-10 | Miss = any failing test left out → +300 s; the commit's own cost still counts | S-003 | VERIFIED FACT |
| RQ-11 | Total = simulated + container CPU (all processes, user+sys, µs); the build is not charged | S-003 | VERIFIED FACT |
| RQ-12 | 3 runs, all valid; score = middle total rounded to 0.1 s, halves up | S-003 | VERIFIED FACT |
| RQ-13 | "Fails" = pytest failure, error or timeout, or the file cannot be imported | S-002, S-004 | CROSS-VERIFIED |
| RQ-14 | A test with subtests is one test; one failing subtest fails it | S-002, S-004 | CROSS-VERIFIED |
| RQ-15 | A comment-only change "is not promised to be harmless" | S-002, S-004 | CROSS-VERIFIED |
| RQ-16 | Labels made with `SKIP_INTEGRATION=0`, so executor tests can fail | S-004 | VERIFIED FACT |
| RQ-17 | Labelled environment = `requirements.lock` on the Dockerfile's base image, sqlglot checkout on PYTHONPATH | S-004 | VERIFIED FACT |
| RQ-18 | Submission = public GitHub repo, `Dockerfile` at top, plus a commit hash entered on the track page | S-002, S-004 | CROSS-VERIFIED |
| RQ-19 | Build: network, 4 cores, 8 GB, 10 min; may clone and install sqlglot and run its tests for coverage or import maps | S-002, S-004 | CROSS-VERIFIED |
| RQ-20 | Build downloads only from PyPI, npm, Docker Hub, GitHub releases at a fixed tag, sqlglot at eb11aec; nothing from a team-controlled address | S-002, S-004 | CROSS-VERIFIED |
| RQ-21 | Repository ≤ 20 MB; submodules and LFS not fetched | S-002, S-004 | CROSS-VERIFIED |
| RQ-22 | Run: no network, 2 cores, 4 GB, 3 min per batch (4.5 min in the final, ~1.5× commits) | S-002, S-004 | CROSS-VERIFIED |
| RQ-23 | Run as `nobody`, `HOME=/tmp`, read-only disk, empty 64 MB `/tmp`, ≤ 256 processes | S-002, S-004 | CROSS-VERIFIED |
| RQ-24 | Files the program needs must be readable by `nobody` | S-004 | VERIFIED FACT |
| RQ-25 | Prohibited: "No answers worked out ahead of time and looked up by patch: no table from a patch, or from a kind of edit, to the tests it breaks." Allowed: "Maps built from the pinned commit (coverage, imports, fixtures)". "Top entries are read." | S-002, S-004 | CROSS-VERIFIED |
| RQ-26 | One team per person; own repository; no code sharing; same repo, commit or archive as another team → the later one is disqualified; top entries compared and teams may be asked to explain | S-002, S-004 | CROSS-VERIFIED |
| RQ-27 | Keep the repo public with every submitted commit until results are published; an unfetchable entry scores nothing | S-002 | VERIFIED FACT |
| RQ-28 | Submit once an hour "to start" (the limit may be raised) | S-002 | VERIFIED FACT |
| RQ-29 | A broken rule, crash, timeout, memory overrun or failed build rejects with the reason and never changes the best score | S-002 | VERIFIED FACT |
| RQ-30 | Final: chosen commit (best unless another is picked) scored on unseen commits "including kinds of change not in practice" | S-002 | VERIFIED FACT |
| RQ-31 | Final: at least the top 5 are rescored, 5 runs each, one at a time on one idle machine; that middle replaces the first score | S-002 | VERIFIED FACT |
| RQ-32 | Final ties: a score at most 1 s behind the best counts as equal; that group ranks earliest-submitted first; the rest group the same way from the next best | S-002 | VERIFIED FACT |
| RQ-33 | Only the final counts; the practice board carries no prize | S-002, S-004 | CROSS-VERIFIED |
| RQ-34 | Mislabeled commits are corrected for every team if found before results | S-002 | VERIFIED FACT |
| RQ-35 | Cutoff Sun 22 Nov 2026 16:00 UTC (21:30 IST) | S-002, S-001 | CROSS-VERIFIED |
| RQ-36 | MIT license; name reused code in the README; current students; teams ≤ 2 | S-001 | VERIFIED FACT (programme-wide, recorded in P01 IR-002) |
| RQ-37 | Scorer is linux/amd64; on Apple Silicon use `--platform linux/amd64` | S-004 | VERIFIED FACT |
| RQ-38 | "Any language, any libraries, and any amount of AI are allowed." | S-002 | VERIFIED FACT |
| RQ-39 | Baseline 1614.1 s (starter: run every test, split across 3 workers); prize $5,000 | S-002 | VERIFIED FACT |

## Discrepancies between official documents
None material found. The track page adds RQ-27, RQ-29, RQ-31, RQ-32 and RQ-34, which the kit README does not state. The kit README adds RQ-16, RQ-17, RQ-24 and RQ-37, which the track page does not state. They do not conflict.
