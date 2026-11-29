# 09 — GENERALIZATION AND UNSEEN-CHANGE TEST PLAN (VALIDATION STAGE I)

PROTOCOL: P09 | STAGE: I — Generalization beyond the known practice examples | OWNER: AG-3 (corpus) + AG-4 gate
STATUS: PLANNED. The final evaluation contains UNSEEN changes (~1.5× commit count,
4.5-min wall). The 30 sample commits carry kinds 16 code / 8 fixture / 3 multi /
3 comment (VERIFIED FACT) — that mix is NOT guaranteed for the final batch (R-032).
Stage I designs the experiments that test whether the architecture generalizes, and
the audits that prove we did not overfit.

---

## 1. Change-category coverage matrix (P09 §12 list → corpus classes)

| Class | Category | Corpus construction | Primary defense (P08) | Experiment |
| --- | --- | --- | --- | --- |
| C1 | Simple function modification | AST-guided body edit inside one function | function-range table + symbol graph | E-88 |
| C2 | Class method modification | method body/signature edit | class closure | E-88 |
| C3 | Import changes | add/remove/import-alias edits | import graph + insurance rule | E-88 |
| C4 | Shared-variable changes | module-level constant mutation | name-use edges | E-88 |
| C5 | Inheritance changes | base-class method move/override | class closure + MRO edges | E-89 |
| C6 | Refactoring | rename symbol across 2–4 files | rename-aware edges + union ladder | E-88 |
| C7 | Multiple-file modifications | 2–5 file patches (matches "multi" kind) | union of per-file impacts | E-88 |
| C8 | Deletions | remove function/module | deleted-symbol closure | E-88 |
| C9 | Renames | file or symbol rename (diff headers) | rename header parsing | E-88 |
| C10 | New modules | new file + optional new tests | L2b reverse index | E-88 |
| C11 | Changes crossing module boundaries | cross-module dependency edits | import closure propagation | E-89 |
| C12 | Unsupported/uncertain syntax patterns | exotic constructs (metaclass, exec, C-extension touch, dialect registry strings) | trigger tiers → conservative widening | E-89 |

Corpus rule: every patch gets full-suite ground truth generated at build time
(free compute, D-044) with provenance; target n ≥ 100 patches stratified across
C1–C12 × duration classes (E-04 lineage). NO official failing labels are touched.

## 2. Experiment designs (P09 §12 propose list)

| ID | Design | Question | Protocol | Acceptance | Failure interpretation |
| --- | --- | --- | --- | --- | --- |
| E-86 | Category holdout | does tuning on category set X hurt category Y? | freeze thresholds using only C1–C6; evaluate C7–C12 blind; then rotate | misses = 0 on held-out categories | holdout miss → threshold overfit → retune with leave-one-out (E-87) |
| E-87 | Leave-one-change-category-out | per-category marginal safety | for k in C1..C12: tune on all-but-Ck, evaluate on Ck | 0 misses per fold; fire rates within 2× of in-fold | any fold miss → that category needs a structural defense (tier), not a threshold tweak |
| E-88 | Synthetic structural scenarios | does the stack handle structurally valid unseen shapes? | corpus C1–C10, C7 multi-file; full replay | misses = 0; no category forces SUITE on > 20% of its commits (E-17 lineage) | kind-specific miss → tier boundary or trigger added; re-run until clean or demoted |
| E-89 | Adversarial dependency cases | do pathological graphs break completeness? | C5/C11/C12 adversarial set: cycles, dynamic resolution, registry strings, conftest edits, monkeypatch classes | misses = 0; fallback ladder exercised with audit reasons | miss → trigger added OR category demoted to conservative tier permanently |
| E-90 | Conservative-fallback validation under stress | does the fallback ladder actually catch everything when analysis is starved? | run stack with artifacts degraded (E-31/R-03) across corpus | 0 invalid outputs; 0 misses under degradation; widening logged | silent drop → GATE 4 fail; fix before any submission |
| E-91 | Sample-overfit audit | are we secretly keyed to the 30 samples? | (a) grep-level compliance: no patch hashes/ids anywhere in artifacts or code; (b) structural test: shuffle commit ids → identical plans; (c) artifact provenance: A1–A8 derive ONLY from pin + kit-allowed inputs | 3/3 audits clean | any hit → artifact is a prohibited lookup table → REBUILD before submission (rule S009) |
| E-92 | Final-batch scale generalization | does 1.5× batch size shift behavior? | 60-commit batch (sample-shaped + all classes), official final-envelope flags | wall within final envelope with ≥ 20% margin; misses = 0 | margin breach → batch-partitioning review (E-19/E-32 lineage) |
| E-93 | Offline-only experiment register | which generalization probes CANNOT run under official rules during competition? | classify each E-86..E-92 run: in-build (free), in-practice-submission (costs a slot), offline-only | register complete, each experiment labeled | mislabeling → accidental rule breach (e.g., mining practice board answers is prohibited) |

## 3. Anti-overfit rules (binding)

1. No threshold, tier boundary, or constant may be tuned on the practice leaderboard
   or on any hidden-practice feedback beyond what the official channel publishes.
2. The 30 sample failing sets may be used for EVALUATION reporting only — never as
   selection inputs, never as training rows, never as a patch→test map (S009 rule).
3. Every tuned constant carries: tuning corpus ID, fold policy, date, owner —
   reproducible via the ledger.
4. Structural defenses (tiers, unions, fallbacks) are preferred over statistical
   thresholds precisely because final-batch kinds may sit outside the sample support
   (R-032); a defense that only works for the sample mix is a liability, not a
   defense.

## 4. Where generalization experiments run (E-93 classification)

- Build-time corpus generation and full-suite labeling: INSIDE the official build
  (network + 4-core + 10-min budget) or locally against the pin — compliant (maps
  from pin are allowed, S009).
- Replay against sample answers.json: DEV-ONLY (answers shipped with sample set).
- Practice-submission probes (e.g., E-20 batch-size confirmation): costs a submission
  slot (1/hour budget) — spent deliberately, at most once, per D-016 earliness ladder.
- Everything else: offline research only, labeled as such in every row.

STATUS: Stage I PLANNED. No corpus has been generated in Phase 1; all class counts are
targets, not claims.
