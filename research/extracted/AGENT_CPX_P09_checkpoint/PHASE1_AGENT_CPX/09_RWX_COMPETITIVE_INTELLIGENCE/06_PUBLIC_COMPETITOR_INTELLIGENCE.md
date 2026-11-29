# 06 — Public competitor intelligence

Scope and ethics. Entries must be submitted as public GitHub repositories (homepage and track page rules). I read only **public metadata and README files**. I opened no private repository, used no account, bypassed nothing, and **copied no code**. READMEs are stored by URL + SHA-256 only, not as text. Every competitor statement below is a **self-claim** (PUBLICLY DOCUMENTED, unverified) unless marked otherwise. Handles on the board are chosen by teams and do not identify people.

Method (reproducible):
1. `tools/repo_catalog.py` → GitHub repository search API, unauthenticated, 11 queries restricted to `created:>=2026-11-20`, retrieved **2026-11-21T10:19:24Z** → `public_repos/catalog.json` (119 unique repos; 117 mention "blast" or "sqlglot" in the name or description; 0 forks).
2. `tools/readme_classify.py` → README only, retrieved **10:19:44Z**; keyword classification A–L → `public_repos/readme_classification.json` (96 READMEs, 95 over 200 bytes).
3. `tools/repo_register.py` → `public_repos/repo_register.csv` (repo, created/pushed times, size, README hash, categories, board link + class, self-claimed score excerpts).

## 1. Population of public entries

| Fact | Value | Class |
| --- | --- | --- |
| Repos found that self-describe as Blast Radius / sqlglot selection entries | 117 (of 119 hits) | VERIFIED (search result at 10:19Z) |
| Board teams at the same time | 230 | VERIFIED |
| Coverage of the board by found repos | ≤ ~51 % (117/230). Some teams have several repos, others private names or no README | INFERRED |
| Repos created per hour (UTC): 23:25, 00:20, 01:12, 02:4, 03:7, 04:5, 05:10, 06:10, 07:9, 08:10, 09:7 | — | VERIFIED |
| Empty repos (size 0) | 12 | VERIFIED |

The search engine misses repos with unrelated names. The catalogue is a **sample** of public entries, not the population.

## 2. Board ↔ repo links

19 repos have a name or handle that matches a board team. Only one link is cross-verified.

| Repo | Board team (score, rank at 10:16) | Link class |
| --- | --- | --- |
| [NecritsSoup/blast-radius-buildathon-2026](https://github.com/NecritsSoup/blast-radius-buildathon-2026) | NecritsSoup (225.4, #116) | **CROSS-VERIFIED**: the README says "225.4 s on the board" = the board row |
| [EkagraAgarwal/boilerbuild-blast-radius](https://github.com/EkagraAgarwal/boilerbuild-blast-radius) | Boilerbuild (168.9, #19) | INFERRED (name) |
| [anthonyteti/buildathon-blast-radius](https://github.com/anthonyteti/buildathon-blast-radius) | Anthony Teti (175.5, #29) | INFERRED |
| [kieranbrennan1/blast-radius](https://github.com/kieranbrennan1/blast-radius) | Kieran Brennan (197.0, #72) | INFERRED |
| [PRANAW2004/RWX---Blast-Radius---Team-Worst-Case](https://github.com/PRANAW2004/RWX---Blast-Radius---Team-Worst-Case) | WorstCase (200.5, #80) | INFERRED |
| [shubham-jadhav-FiatLux/blast-radius-selector](https://github.com/shubham-jadhav-FiatLux/blast-radius-selector) | FiatLux (264.2, #134) | INFERRED |
| [SteveWilsonK/blast-radius-selector](https://github.com/SteveWilsonK/blast-radius-selector) | Steve WK (158.0, #10)? | HYPOTHESIS (partial name only) |
| [sophiayuanproj/RWX---Blast-Radius](https://github.com/sophiayuanproj/RWX---Blast-Radius) | SophiaOmri (153.7, #8)? | HYPOTHESIS (partial name only) |
| 11 more (13Shreyansh, Asymmetrical, CandyOre, explorer-skp, PulseLogic, Bizz01, Eagle Eye, Pinpoint, Fog of War, whyMiso, Billion) | ranks 111–223 | INFERRED |

**No public repository is linked to the top 5 (67, 1212, fortnite pirate token, ND, Flare)** — UNKNOWN. The approaches of the actual leaders are therefore UNKNOWN. I do not infer them from their scores.

## 3. What public entries say they do (PUBLICLY DOCUMENTED, aggregate)

Keyword classification of 95 READMEs (a crude signal; one README can hit many categories; see 07 for definitions):

| Category | READMEs | Share |
| --- | --- | --- |
| L parallel worker optimisation (packing, worker count) | 91 | 96 % |
| C coverage (per-test coverage map) | 83 | 87 % |
| B test-file / import mapping | 76 | 80 % |
| K runtime-aware (durations, cost model) | 45 | 47 % |
| H dynamic execution / mutation | 32 | 34 % |
| D AST | 26 | 27 % |
| J hybrid / fallback tiers | 25 | 26 % |
| A file-based | 19 | 20 % |
| E symbol-level | 13 | 14 % |
| I historical TIA | 9 | 9 % |
| F dependency graph | 7 | 7 % |
| X ML model mentioned | 6 | 6 % |
| G slicing | 4 | 4 % |

Qualitative reading of the most detailed READMEs (each claim belongs to that repo; links above or in the register):

- **Dominant recipe** (most entries): build-time per-test coverage of the pinned sqlglot commit (pytest-cov contexts, child-process coverage for the spawn pools in `test_optimizer`/`test_executor`), a shipped map, an AST no-op check for comment/format edits, fallbacks to file/class/run-all, and longest-first packing over every worker count 1–8.
- **Soundness rules learned from misses**, reported independently by several teams: statement spans instead of single lines; class *references* and attribute *read sites* for class-body edits; import-time lines are not runtime lines; subprocess work must be attributed to the submitting test; fixture readers for SQL fixture edits ([yuji128](https://github.com/yuji128/RWX-Blast_Radius), [sophiayuanproj](https://github.com/sophiayuanproj/RWX---Blast-Radius), [NecritsSoup](https://github.com/NecritsSoup/blast-radius-buildathon-2026)).
- **Score-time dynamic verification**: [Hermes-25](https://github.com/Hermes-25/builders-blast-radius) applies the patch and runs bounded real unittest cases in a disposable process under CPU and wall budgets (45 s CPU allowance, 85 s wall, 135 s fallback deadline). A matching pass can remove a test, a failure adds it, and anything uncertain keeps it. The official README text allows this: "Running sqlglot's tests while you decide is allowed, and you pay for the time" (quoted in [shobhit1kapoor's README](https://github.com/shobhit1kapoor/blast-radius-impact-selector), matching the P02 reading of S-004).
- **Mutation harnesses for validation** (not shipped as tables, per their claims): sophiayuanproj (70 mutants, 0 misses), NecritsSoup (40 + 50 mutants; first round missed 6, all `Dialects` enum members), buidangnguyen05 (53 labelled mutants), Hiresh2007, skbgp.
- **Test-cost tricks**: [vid19](https://github.com/vid19/blast-radius-selector) mentions a scaled-down local copy of the 28.8 s `test_max_nodes`, used to decide at runtime. That affects only what the selector runs internally, not the scored test durations (INFERRED from the README; not evaluated).

## 4. Sample vs practice board — self-reported pairs (most important finding)

Zero-miss deduction (VERIFIED arithmetic): a miss adds 300 s to the simulated total. Any board score **below 300 s** means the median run had **zero misses**. At 10:16, **146 of 228** teams were below 300 s.

| Repo (claims) | Local sample, 30 commits | Practice board | Note |
| --- | --- | --- | --- |
| NecritsSoup | 128.496 s, 0 misses | 225.4 s (CROSS-VERIFIED) | 0 misses (deduction); per commit 4.28 (sample) vs ≈5.64 (practice, ÷40 ESTIMATE) |
| sandeepan-bora v1 | 139.731 s, 0 misses | **1620.7 s** | "exposed hidden-set blind spots" |
| sandeepan-bora v2 | 150.533 s, 0 misses | 480.2 s, 1 miss | — |
| 13-pieces-teen | (local sample, 0 misses) | 471.7 s; "all three runs missed one commit" | "unresolved generalization miss" |
| kundansai-138 (`d7cc934`) | not stated in excerpt | 328.4 s (325.703 simulated, **0 misses**) | "practice batch is larger and harder" |
| Hermes-25 (earlier revision) | — | 288.0 s, 0 misses | current local 106.2 s; board for the new revision not stated |
| buidangnguyen05 v2.2 | 191.257 s (v2) | 205.8 s, "rank 19 of 91" (undated; best then 168.9) | per commit ≈6.4 vs ≈5.1 |

Conclusions:
1. **Passing all 30 sample commits says little about hidden commits.** Two of the seven teams reporting pairs passed the sample cleanly and still missed on practice. One went from 139.7 to 1620.7 (PUBLICLY DOCUMENTED; n = 7, self-selected — not a rate).
2. At zero misses, the per-commit cost on practice differs from the sample by roughly 0.8×–1.3× in the two cases with comparable numbers (INFERRED, ÷40 estimate). The practice mix is not a scaled copy of the sample.
3. [buidangnguyen05](https://github.com/buidangnguyen05/builders-buildathon-blast-radius) independently makes the statistical point: 0 misses on 30 commits still leaves a 95 % upper bound of about 8–10 % on the per-commit miss rate. (Rule of three: 3/30 = 10 %.)
4. Historical point (undated, PUBLICLY DOCUMENTED): when the board had 91 teams, the best was 168.9 s. That is the score Boilerbuild holds now at #19.

## 5. Public chat (leaderboard page, Sat ≈ 4:28–4:37 AM ET) — PUBLICLY DOCUMENTED

- People report "waiting to submit right before deadline".
- "github can get scooped": public repos can be copied. The official rule disqualifies the **later** duplicate (same repo, commit or archive), so the earlier submitter is protected. A copier could still learn from our README and map design.
- Someone asked whether team 67 uses "fable" (an AI model name). There was no answer in the snapshot. **Not evidence of anything** about 67.
- Team 67 also leads Shopping (0.36 s) and CAD (760) at SN-1. That suggests a strong multi-track team (INFERRED; the same handle in several tracks could be different teams — UNKNOWN).

## 6. What I deliberately did not do

- I did not open, run or copy competitors' code, maps or Dockerfiles. I did not clone their repos.
- I did not try to match top teams to people or accounts.
- I did not use competitors' reported results as facts about our design. They are only signals for Phase 2 experiments (10).
