# SUBMISSION CHECKLIST (P11 §10.G)

## Before every submission

- [ ] Public GitHub repository of our own team; Dockerfile at the TOP level (VERIFIED rule).
- [ ] MIT LICENSE present; third-party attribution retained (12_SOURCE_AND_EVIDENCE/
      LICENSE_AUDIT.md); zero vendored research code (P10 10_ audit binding).
- [ ] Repo <= 20 MB; no git submodules; no Git LFS; maps committed as plain files
      readable by user nobody (no mode-600-written-by-root artifacts).
- [ ] Build reproducibility: digest-pinned base; --platform linux/amd64 verified in CI
      (G1); final rebuilds every image after the cutoff — nothing that changes post-deadline.
- [ ] Output validation: `make check` clean; emitter contract battery green (G2);
      stdout <= 2 MB; UTF-8; no log lines on stdout.
- [ ] Runtime compliance: no network at run; nobody 65534; <= 8 non-empty workers;
      every /data/commits file emitted (COR-05); artifacts ID-keyed with live join +
      number validation (COR-06).
- [ ] Official scoring reproduced locally: `make sample` simulated + misses exact;
      CPU measured; median-of-3 understood (validity of all 3 required).
- [ ] Gate state green (G1-G7 as applicable); last-green policy acknowledged (D-052).

## Strategic rules (VERIFIED + decided)

- DQ: same repository/commit/archive as another team disqualifies the LATER submission.
- Only the final counts; the practice board carries no prize. Final scores the commit
  hash you pick; if none, your best practice submission counts.
- Earliness ladder D-016: a defensible submission exists BEFORE any graph code is
  trusted (SENTINEL+PIVOT ships first).
- Final-entry selection by worst-case robustness; enter the final choice >= 2 h before
  cutoff; no new work inside the last 3 h (P07 §6.7 / R-002 clock).
- Prohibited forever (P10 verdict, class SPECIFICATION VIOLATION): any patch->tests or
  kind->tests table, answer-derived constants, kind-keyed branches on the sample
  vocabulary. "Top entries are read."

## Final verification steps

1. `unzip -t` the shipped image context is N/A — instead: clean-clone the repo, build
   from scratch, `make sample`, compare against BENCHMARK_LEDGER row.
2. sha256 of the frozen commit hash recorded in the submission log (AG-7).
3. Re-run 12_SOURCE_AND_EVIDENCE/LICENSE_AUDIT.md checklist on the frozen tree.
4. Record the submission timestamp; confirm board reception (rule code only on failure).
