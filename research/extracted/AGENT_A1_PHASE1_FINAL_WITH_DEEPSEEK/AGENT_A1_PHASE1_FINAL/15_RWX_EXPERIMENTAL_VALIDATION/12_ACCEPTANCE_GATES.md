# Phase 2 Acceptance Gates

Every gate is a release gate. A later gate cannot excuse an earlier failure.

## Gate 1 — Environment and reproducibility

**Pass:** clean extraction, pinned source/dependencies, Docker build within 10 minutes at 4 CPU/8 GB, correct runtime caps, deterministic metadata provenance, no forbidden network source.  
**Fail:** build not reproducible, wrong pinned sqlglot commit, dependency source not allowed, image cannot run as `nobody`, or runtime requires network.

## Gate 2 — Input/output contract

**Pass:** all sample commits have exactly one line; UTF-8 standard JSON; exactly `commit` and `workers`; valid IDs; no duplicates; at most 8 non-empty workers; stdout ≤2 MB; diagnostics only stderr.  
**Fail:** any invalid output or missing commit.

## Gate 3 — Sample correctness and baseline

**Pass:** untouched starter baseline reproduced; local scorer arithmetic matches official specification; candidate selected sets evaluated against sample answers; all 30 sample commits have zero missed failing-test IDs for promotion.  
**Fail:** unexplained scorer discrepancy or any unexplained missed failure.

## Gate 4 — Safety and fallback

**Pass:** dynamic/unknown/unsupported conditions widen selection monotonically; stale metadata cannot silently narrow selection; adversarial cases follow documented fallback.  
**Fail:** uncertainty causes pruning, unknown change is silently treated as no impact, or fallback misses known sample failures.

## Gate 5 — Performance and total score

**Pass:** candidate's median total (simulated + selector CPU) improves on the reproducible baseline measured in the same environment; three runs valid; build/runtime/RAM/stdout/repository/process caps satisfied.  
**Fail:** simulated savings are outweighed by CPU; candidate times out; resource cap exceeded; or score gain disappears across repeated runs.

Use provisional headroom targets from P08 only as internal engineering margins: ≤108s practice wall time, ≤162s final wall time and ≤2 GB peak memory. They are not official pass/fail limits unless the team explicitly adopts them as stricter internal gates.

## Gate 6 — Generalization

**Pass:** held-out labeled practice examples have no unexplained misses; structural scenarios trigger expected conservative paths; no patch-answer or edit-kind-to-failure lookup is used.  
**Fail:** candidate is overfit to the 30 examples or depends on hidden answer labels.

## Gate 7 — Final submission and clean-room rebuild

**Pass:** selected commit exists in public repository; every submitted commit retained; MIT license and attribution correct; clean rebuild from allowed public sources; final runtime and output checks pass; run manifest complete; independent reviewer signs off.  
**Fail:** unavailable repository, non-reproducible source, license conflict, invalid image, or incomplete acceptance evidence.

## Release authorization

Only the designated integration authority may mark all gates PASS and lock the final commit. Agents may recommend release but cannot independently submit.
