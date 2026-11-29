"""Append the P07 rows to the cumulative ledgers (idempotent; earlier rows untouched)."""
import csv, hashlib, io, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
F = "13_RWX_WINNING_ARCHITECTURES"


def sha(rel):
    return hashlib.sha256(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()[:16]


def ev(sid, title, rel, t, note):
    return [sid, title, F + "/" + rel, "own experiment", "json", t, sha(F + "/" + rel), "VERIFIED",
            "Added in P07. " + note]


rows = [
    ["S-173", "Blast Radius SCORING.md (P07 re-fetch)", "https://www.joinbuilders.org/buildathon/tracks/blast-radius/files/SCORING.md",
     "official rules", "markdown", "2026-11-21T12:53:10Z", "26a9941ca2980d8d", "OFFICIAL",
     "Added in P07. Byte-identical to the P02 snapshot (S-003)."],
    ["S-174", "RWX Blast Radius track page incl. embedded leaderboard (P07 re-fetch)", "https://www.joinbuilders.org/buildathon/tracks/blast-radius",
     "official page", "html", "2026-11-21T12:53:21Z", "7c5303b50457db3f", "OFFICIAL",
     "Added in P07. 252 teams; top-50 standings in E-P7-0; quotes: tests may be run while deciding (charged); comment-only changes not promised harmless; maps from the pinned commit allowed; no patch/edit-kind tables."],
    ev("S-175", "E-P7-0 leaderboard snapshot", "evidence/E-P7-0_leaderboard_snapshot.json", "2026-11-21T12:53:35Z", "Top 50 only; changes continuously."),
    ev("S-176", "E-P7-1 tests.json structure", "evidence/E-P7-1_inventory_structure.json", "2026-11-21T12:55:48Z", "Script tools/e_p7_1_inventory_structure.py."),
    ev("S-177", "E-P7-2 patch anatomy (answers aggregate only)", "evidence/E-P7-2_patch_anatomy.json", "2026-11-21T13:02:41Z", "No per-commit failing lists written; script tools/e_p7_2_patch_anatomy.py."),
    ev("S-178", "E-P7-3/3b in-box CPU probe + overlay shadowing check", "evidence/E-P7-3_inbox_cpu_probe.json", "2026-11-21T13:00:33Z", "Sandbox x86, not the grader; first ddtrace-contaminated run discarded."),
    ev("S-179", "E-P7-4 score trade-off arithmetic", "evidence/E-P7-4_score_tradeoffs.json", "2026-11-21T13:01:57Z", "Thresholds and scenarios with explicit assumptions."),
    ["S-180", "Council of three designers (static / dynamic / economics), internal", F + "/evidence/council/", "internal hypotheses", "markdown",
     "2026-11-21T12:58Z", sha(F + "/evidence/council/council_dynamic_designer.md") + " (dynamic)", "HYPOTHESIS",
     "Added in P07. Same model family (cross-family spawns failed); see R-51."],
    ["S-181", "NameRTS arXiv abstract page (title re-check)", "https://arxiv.org/abs/2605.25356", "research paper", "html", "2026-11-21T~13:09Z",
     "n/a (reader fetch)", "PAPER-REPORTED", "Added in P07. Title: Names Are All You Need: Effective and Safe Regression Test Selection for Python (erratum D-48)."],
    ["S-182", "NameRTS author PDF (P07 re-fetch, page 1 title)", "https://www.software-lab.org/publications/issta2026_NameRTS.pdf", "research paper", "pdf",
     "2026-11-21T13:10:11Z", "8f80826bb65bb008", "PAPER-REPORTED", "Added in P07. Confirms the title in S-181."],
    ["S-183", "PEP 669 Low Impact Monitoring for CPython", "https://peps.python.org/pep-0669/", "official docs", "html", "2026-11-21T~13:12Z",
     "n/a (reader fetch)", "OFFICIALLY DOCUMENTED", "Added in P07. Final; Python 3.12; sys.monitoring."],
    ["S-184", "CPython audit events table", "https://docs.python.org/3/library/audit_events.html", "official docs", "html", "2026-11-21T~13:12Z",
     "n/a (reader fetch)", "OFFICIALLY DOCUMENTED", "Added in P07. open(path, mode, flags); os.listdir(path); os.scandir(path)."],
    ["S-185", "Pinned sqlglot source reads (eb11aec)", "/tmp/br/sq (local, read-only)", "primary code", "python source", "2026-11-21T~13:05Z",
     "commit eb11aec4be8c", "VERIFIED", "Added in P07. generator.py:4421; dialects/__init__.py:120-126; tests/dialects/test_dialect.py:237; test_executor.py:176; test_optimizer.py:111; test_typing.py:56-60; test_sqlglotc.py runpy setup.py."],
]

reg = os.path.join(ROOT, "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv")
text = open(reg, newline="").read()
if "\r\nS-173," not in text:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    for r in rows:
        w.writerow(r)
    if not text.endswith("\r\n"):
        text += "\r\n"
    open(reg, "w", newline="").write(text + buf.getvalue())


def append(rel, marker, block, sep="\n\n"):
    p = os.path.join(ROOT, rel)
    t = open(p).read()
    if marker not in t:
        open(p, "w").write(t.rstrip("\n") + sep + block.strip("\n") + "\n")


append("05_DECISION_LEDGER/DECISIONS.md", "### P07 additions", """
### P07 additions (2026-11-21 ~13:25 UTC; D-01..D-41 unchanged; detail in 13/)

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-42 | Preferred hypothesis CPX-1 = coverage backbone + rules R1–R8 + T1 no-op + evidence tiers + LPT/k-sweep/slack fill + gated XC-lite (13/17) | static-only (B), NameRTS graph (C), incremental hybrid (G), run-all | 13/01 matrix; E-P7-1..4; S-174 quotes | each component targets one score lever; smallest design that keeps them | X-01/X-02/X-09 outcomes (13/17 H) |
| D-43 | Execute-to-certify ships only as XC-lite (all-pass → `[]`), only when no heavy candidate, only after X-01 shows 0 false passes over ≥ 448 certifications and ≤ 0.1 s/commit CPU on amd64 | XC-full; no XC; XC on every commit | E-P7-3, E-P7-3b, E-P7-4; S-174 ("allowed and charged") | the 300 s cliff vs ~2 s gain per harmless commit | X-01 results |
| D-44 | Every in-box child asserts `sqlglot.__file__` is inside the overlay; subprocess/ProcessPool/flaky tests are XC-ineligible | trust sys.path order | E-P7-3b (pytest imported the original tree) | silent fidelity loss observed | — |
| D-45 | T1 `[]` only if AST+bytecode identical, parsed from bytes, no other file changed and no test reads the changed source as data | "comments are harmless" | S-174 caveat; test_typing.py:56–60 (S-185) | official caveat plus a real source-reading test | X-06 |
| D-46 | No probabilities are estimated from the 30 samples; tiers by evidence type; thresholds only from exact score arithmetic | per-test or per-kind P(fail) | E-P7-4; P05 09 §3 | uncalibratable on 30 commits and close to the prohibited tables | a ≥ 448-commit blind corpus exists — and even then only global constants (A7) |
| D-47 | "Incremental" cross-commit state is dropped; one process per batch with sharded, lazily loaded maps | incremental RTS state | SCORING.md: every patch is against the pinned commit | no chain of revisions exists | rules change |
| D-48 | Erratum: the NameRTS title is "Names Are All You Need: Effective and Safe Regression Test Selection for Python"; P05 text preserved, corrected here | overwrite P05 | S-181, S-182 | preserve history; fix the citation | — |
""")

append("06_RISK_REGISTER/RISKS.md", "### P07 additions", """
### P07 additions (2026-11-21 ~13:25 UTC; earlier rows unchanged; detail in 13/16)

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-47 | pytest rootdir prepend makes in-box runs test the unpatched code (observed, E-P7-3b) | High if unmitigated | false `[]` → 300 s | D-44 assertion; unittest runner or importlib mode; X-01 | A6 |
| R-48 | in-box verdict ≠ grader verdict (runner, env, subprocess, ProcessPool, timeouts) | Unknown | false `[]` | XC-lite only; ineligible classes; X-01 | A6 |
| R-49 | the T1 no-op rule is wrong for some comment/docstring edit (official caveat) | Low–Medium | false `[]` | D-45; X-06 | A6 |
| R-50 | heavy tests leak into the max load through coverage of hot paths | Medium | up to +28.8 s per commit | finer evidence for heavy tests (N-2); X-03 | A3 |
| R-51 | council correlation: three same-family designers (cross-family spawns failed) | High | shared blind spots | evidence-gated decisions; self-challenge (13/17 G); cross-family review in Phase 2 if available | A1 |
| R-52 | XC CPU exceeds its gain on amd64 or with a different commit mix | Medium | net loss of several seconds | selective XC; partial re-import (N-3); turn off if net negative | A3 |
| R-53 | practice/final commit mix differs from the samples | Unknown | architecture ranking changes | D+E+F stays competitive without XC; learn from our own submissions | A1 |
| R-54 | citation errors persisting across protocols (NameRTS title since P05) | Low | traceability | re-verify titles at the primary page when cited (D-48) | A6 |
""")

append("04_INTELLIGENCE_RECORDS/INDEX.md", "IR-062", """
| IR-062 | RWX winning architectures (folder 13, files 00–18 + 13_ARCHITECTURE_DIAGRAMS + tools + evidence E-P7-0..4 + council) | VERIFIED (official re-fetch, source reads) / EXPERIMENTALLY VALIDATED (sandbox probes, arithmetic) / ARCHITECTURE HYPOTHESIS / UNRESOLVED per line | RWX |
""", sep="\n")

append("07_PROTOCOL_LOG/EXECUTION_HISTORY.md", "## P07 —", """
## P07 — Winning Technical Hypotheses & Algorithmic Architecture Design (2026-11-21)

| Time (UTC) | Protocol | Action | Result |
| --- | --- | --- | --- |
| ≤12:52 | P07 | read the P07 instruction | scope: folder 13, files 00–18; no product build |
| 12:53:10 | P07 | re-fetched SCORING.md | sha256 26a9941ca2980d8d…, identical to P02 |
| 12:53:21–12:53:35 | P07 | fetched track page; extracted the top-50 standings | E-P7-0 (S-174/S-175) |
| 12:54–12:58 | P07 | council: 3 designers with different lenses on a dossier-free brief; cross-family spawns (gpt/gemini/grok/opus) errored | evidence/council (S-180; R-51) |
| 12:55:48 | P07 | E-P7-1 tests.json structure | evidence/E-P7-1 |
| ≤12:59–13:00:33 | P07 | E-P7-3 in-box CPU probe; first run contaminated by the sandbox ddtrace plugin, discarded (kept at /tmp/p7, not shipped); E-P7-3b shadowing check | evidence/E-P7-3 |
| 13:01:57 | P07 | E-P7-4 score arithmetic | evidence/E-P7-4 |
| 13:02:41 | P07 | E-P7-2 patch anatomy (re-run with scope profile breakdown) | evidence/E-P7-2 |
| 13:03–13:20 | P07 | verified council code citations in the pinned source; wrote 01–18, CSVs and diagrams; re-checked the brief's §11/§13/§14 wording; NameRTS title erratum (13:10) | — |
| ~13:15 | P07 | rendered all 15 Mermaid blocks with mermaid-cli@11 | 13_ARCHITECTURE_DIAGRAMS/rendered (EV syntax only) |
| ~13:25 | P07 | appended S-173…S-185, D-42…D-48, R-47…R-54, IR-062 via tools/append_ledgers_p07.py (idempotent) | P07 complete |

Problems hit and fixed:
- The first E-P7-3 run was dominated by a sandbox-only ddtrace pytest plugin. It was discarded and re-run with `PYTEST_DISABLE_PLUGIN_AUTOLOAD=1`.
- E-P7-3b showed that the pytest child had imported the original tree. The S7/S9 numbers are therefore labelled "overhead of unpatched code", not overlay fidelity.
- The first patch-anatomy pass misclassified two comment + fixture commits; it now classifies by all touched files.
- 14 first mislabelled our own combinations with the brief's §11 letters A–G. It was rewritten to evaluate the brief's actual list first.
- The NameRTS title in P05 was wrong (D-48 erratum; P05 untouched).
- A stray literal `13_*` folder created by a shell glob was merged into the real folder and removed.

Boundary compliance:
- No product was built.
- The kit and starter were not executed. Sample data was read as data. Answers were used only in aggregate, with no per-commit failing lists written.
- The pinned checkout /tmp/br/sq was not modified; tests ran on a clone in /tmp/p7/sqc.
- No patch→test or edit-kind→test table was created.
- There are no invented probabilities and no benchmark claims. The council decided nothing by vote.

## P07 acceptance checklist
- [x] Seven or more distinct architectures explored (A–H, 01–08)
- [x] Technical differences explained (01 §3, distinctness note)
- [x] Relationship to the actual score established (01 §1, 10, E-P7-4)
- [x] Python-specific characteristics considered (03 §6b, 05, 08 §9, 11)
- [x] Research accurately represented, original vs ours separated (04, 12 CSV; erratum D-48)
- [x] Safety and uncertainty addressed: formal vs empirical (05 §6, 06)
- [x] Worker scheduling treated separately (07)
- [x] Compliance considered (05 §2, 08 §11, 14 N-6, S-174 quotes)
- [x] At least two hybrids evaluated (14: brief A–G + N-1…N-7)
- [x] Unseen-change risks documented (11)
- [x] Phase 2 experiments specified with all 8 fields (15)
- [x] Self-challenge of the preferred architecture (17 G)
- [x] Traceability (12 CSV, S-173…S-185)
""")
print("rows", len(rows))
