"""Append the P08 rows to the cumulative ledgers (idempotent; earlier rows untouched)."""
import csv, hashlib, io, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
F = "14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE"


def sha(rel):
    return hashlib.sha256(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()[:16]


def ev(sid, title, rel, t, note):
    return [sid, title, F + "/" + rel, "own experiment", "json", t, sha(F + "/" + rel), "VERIFIED",
            "Added in P08. " + note]


rows = [
    ["S-186", "Blast Radius starter kit README (read as data)", "/tmp/br/kit/README.md (official kit download)", "official kit", "markdown",
     "2026-11-21T~13:24Z", "ce0a2f23c3baa490", "OFFICIAL",
     "Added in P08. Build: 4 cores/8 GB/10 min, network, may clone the pinned commit and run tests for maps; run: 2 cores/4 GB/no network, 3 min (4.5 final); 300 s per missed commit; +2 s per worker; repo <= 20 MB; stdout <= 2 MB; allowed download sources."],
    ["S-187", "Blast Radius starter kit Dockerfile (read only)", "/tmp/br/kit/Dockerfile", "official kit", "dockerfile",
     "2026-11-21T~13:24Z", "3034662d4b9a9063", "OFFICIAL", "Added in P08. Base python:3.13-slim pinned by digest. Not built or executed."],
    ["S-188", "Blast Radius starter selector.py (read only)", "/tmp/br/kit/selector.py", "official kit", "python source",
     "2026-11-21T~13:24Z", "52ed812c2fc5bdac", "OFFICIAL", "Added in P08. Starter = run-all with LPT over 3 workers. Not executed."],
    ["S-189", "Blast Radius kit requirements.lock + Makefile (read only)", "/tmp/br/kit/requirements.lock; /tmp/br/kit/Makefile", "official kit", "text",
     "2026-11-21T~13:24Z", "4201e26c5e438697 (lock); f0547fbdb512eb5e (Makefile)", "OFFICIAL",
     "Added in P08. pytest 9.2.0, pytest-timeout 2.4.0, pytest-xdist 3.8.0; docker run flags --network none --cpus 2 --memory 4096m --read-only --user 65534. Kit file mtimes are 1970; read as data only."],
    ["S-190", "Python 3.13 command line and environment", "https://docs.python.org/3.13/using/cmdline.html", "official docs", "html",
     "2026-11-21T~13:33Z", "n/a (reader fetch)", "OFFICIALLY DOCUMENTED", "Added in P08. -I isolated mode; -B no .pyc writes; -S no site import."],
    ["S-191", "coverage.py: Managing processes", "https://coverage.readthedocs.io/en/latest/subprocess.html", "tool docs", "html",
     "2026-11-21T~13:33Z", "n/a (reader fetch)", "OFFICIALLY DOCUMENTED", "Added in P08. coverage 7.x: patch = subprocess, COVERAGE_PROCESS_START, concurrency = multiprocessing; basis for X-12."],
    ev("S-192", "E-P8-1 map format probe", "evidence/E-P8-1_map_format_probe.json", "2026-11-21T~13:27Z", "Sandbox Python 3.14.8; unique bitsets 6,958 line / 2,414 function; binary 221,463 B zlib; script tools/e_p8_1_map_format_probe.py."),
    ev("S-193", "E-P8-2 runtime primitive probe", "evidence/E-P8-2_runtime_primitive_probe.json", "2026-11-21T~13:28Z", "0.44 s CPU for 30 commits; sandbox, not amd64 grader."),
    ev("S-194", "E-P8-3 packing economics probe", "evidence/E-P8-3_packing_economics_probe.json", "2026-11-21T~13:29Z", "Run-all 36,817 ms at k=4; 0/2000 LPT superset anomalies; break-even p = 0.114."),
    ev("S-195", "E-P8-4 Phase 2 task DAG validation", "evidence/E-P8-4_taskgraph_validation.json", "2026-11-21T~13:30Z", "P06 taskgraph.py exit 0, 0 errors; graph sha256 e23bee07...; hours are estimates."),
]

reg = os.path.join(ROOT, "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv")
text = open(reg, newline="").read()
if "\r\nS-186," not in text:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\r\n")
    for r in rows:
        assert len(r) == 9, r[0]
        w.writerow(r)
    if not text.endswith("\r\n"):
        text += "\r\n"
    open(reg, "w", newline="").write(text + buf.getvalue())


def append(rel, marker, block, sep="\n\n"):
    p = os.path.join(ROOT, rel)
    t = open(p).read()
    if marker not in t:
        open(p, "w").write(t.rstrip("\n") + sep + block.strip("\n") + "\n")


append("05_DECISION_LEDGER/DECISIONS.md", "### P08 additions", """
### P08 additions (2026-11-21 ~13:46 UTC; D-01..D-48 unchanged; full register with all fields in 14/01)

| ID | Decision | Alternatives | Evidence | Reason | Reconsider if |
| --- | --- | --- | --- | --- | --- |
| D-49 | PRIMARY = CPX-P: coverage backbone + rules R1–R8 + T1 + tiers + L1/L2/L3 widening + k-sweep packer; XC-lite OFF | file-level, static import, NameRTS port, CPX-1 + XC | S-174, E-P8-1/2, P05 | every scoring lever with runtime lookups only; not benchmark-validated | X-02 misses that are not rule bugs |
| D-50 | BACKUP = CPX-B: no name graph or def BFS; class/module edits → users(C)/file users; same packer | file-level + run-all as backup | VF evidence sources only | removes the least-proven parts | backup also misses → widen strata |
| D-51 | Offline committed maps; Dockerfile clones sqlglot at the pinned commit + hash verify; coverage in docker build officially permitted but rejected | maps in build; runtime maps | S-186 | determinism under the final rebuild | clone failures (R-55) |
| D-52 | zlib binary bitsets + compact JSON; no pickle/marshal/SQLite | JSON lists, pickle, SQLite | E-P8-1 | 221 KB, 0.01 s decode vs 487 KB, 0.24 s | decode > 5% of budget (X-04) |
| D-53 | Layered acyclic modules L0–L5, stdlib only | frameworks, registries | design; X-14 | no cycles (P08 §5) | never for cycles |
| D-54 | Internal error → that commit's RUN_ALL line; FATAL → exit 2, empty stdout; never invalid output | partial output | S-186 300 s penalty | run-all is always valid | scoring change |
| D-55 | Correction of P07's T3 cap: replaced by widening ladder + superset guard + Δ/300 framing (P07 text preserved) | keep the cap | E-P8-3 | cap never binds under optimal packing | penalty change |
| D-56 | Zero-ms fill (94 tests) + slack fill within the makespan | none | E-P8-3 | safety at no makespan cost | scorer charges per test |
| D-57 | Erratum: P07 "≈26k unique bitsets" was a row count; real 6,958 line / 2,414 function | — | E-P8-1 | correction | — |
| D-58 | Module/class-level coverage lines are not selection evidence; import-time readers widen to class users | use them | E-P8-1 (18,721 empty-context hits) | uninformative under one pytest process | per-test import contexts |
| D-59 | Two repos (rwx-dev private, rwx-blast-radius public) linked only by an export allowlist | one repo + .dockerignore | V2 rule | leak is one mistake away otherwise | rules require one history |
| D-60 | Unmapped tests always included | exclude | 6 tests, 0.494 s | cheap insurance | cost > 1 s |
| D-61 | Entrypoint python -I -B + compileall + explicit sys.path | default | S-190, E-P8-2 | isolation, read-only image | base image change |
| D-62 | No multiprocessing in the selector | parallel analysis | E-P8-2 (0.44 s/30 commits) | CPU charged anyway | X-04 > 5 s for 90 commits |
| D-63 | Agent ownership (14/16) + 27-task DAG validated by taskgraph.py | ad-hoc | E-P8-4 | deterministic orchestration | progress deviates > 2 h at G1 |
| D-64 | 120 s wall-clock valve → RUN_ALL for remaining commits; exception to D-13, error containment only | none | S-186 (3 min batch) | protects the whole run | X-04 worst case |
""")

append("06_RISK_REGISTER/RISKS.md", "### P08 additions", """
### P08 additions (2026-11-21 ~13:46 UTC; earlier rows unchanged; detail in 14/13, 14/17, 14/20)

| ID | Risk | Likelihood | Impact | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- |
| R-55 | GitHub clone of the pinned commit unavailable during the final rebuild | Low | build failure = no final score | retry in Dockerfile; vendoring fallback (UE-08) | A7 |
| R-56 | coverage blind spots (subprocess, multiprocessing, exec) or heavy tests leaking into selections | Medium | misses (300 s) or +28.8 s | coverage process patch (S-191); X-12; flags → widening | A5 |
| R-57 | import-time widening too broad | Medium | score cost, not safety | X-09 fallback share; primary vs backup comparison | A4 |
| R-58 | memoized / once-executed lines attributed only to the first test | Medium | misses | shuffled pass flags (X-07); R1b widening | A5 |
| R-59 | M2 hunk applier differs from git apply semantics | Low | wrong regions → misses | X-13; mismatch → RUN_ALL | A7 |
| R-60 | tests.json id drift or staleness relative to the maps | Low–Medium | wrong selections | UE-07 threshold → DEGRADED_NO_MAPS → RUN_ALL; unmapped always included | A7 |
| R-61 | dev infrastructure leaking into the submission repo | Low | rule violation | export allowlist + X-14 + G3 | A2 |
| R-62 | Phase 2 schedule: cap-3 makespan 21.0 h vs 20.5 h to freeze (estimates) | Medium | late or untested final | BACKUP at G2; K20/K22 optional; cap 4 for non-test tasks | A1 |
""")

append("04_INTELLIGENCE_RECORDS/INDEX.md", "IR-063", """
| IR-063 | Integrated RWX system architecture (folder 14, files 00–20 + diagrams + tools + evidence E-P8-1..4 + p08_taskgraph.json) | OFFICIAL (kit read as data) / VERIFIED (sandbox probes, DAG validation) / ARCHITECTURAL DECISION (design) / HYPOTHESIS (safety, hours) | 2026-11-21 | P08 |
""", sep="\n")

append("07_PROTOCOL_LOG/EXECUTION_HISTORY.md", "## P08 —", """
## P08 — Integrated RWX System Architecture & Engineering Blueprint (2026-11-21)

| Time (UTC) | Protocol | Action | Result |
| --- | --- | --- | --- |
| 13:23:40 | P08 | read the P08 instruction | scope: folder 14, files 00–20; no implementation |
| ~13:24 | P08 | read kit README, Dockerfile, selector.py, requirements.lock, Makefile as data (not executed) | S-186…S-189 |
| ~13:27 | P08 | E-P8-1 map format probe | evidence/E-P8-1 (S-192) |
| ~13:28 | P08 | E-P8-2 runtime primitive probe | evidence/E-P8-2 (S-193) |
| ~13:29 | P08 | E-P8-3 packing economics probe | evidence/E-P8-3 (S-194) |
| 13:30 | P08 | generated the Phase 2 DAG; validated with P06 taskgraph.py | E-P8-4, 0 errors (S-195) |
| ~13:31–13:46 | P08 | wrote 02–20, then 01 and 00; fetched Python cmdline and coverage process docs (~13:33) | — |
| ~13:45 | P08 | rendered 9 Mermaid blocks with mermaid-cli@11 | diagrams/*.svg (syntax only) |
| 13:46:05 | P08 | appended S-186…S-195, D-49…D-64, R-55…R-62, IR-063 via tools/append_ledgers_p08.py (idempotent) | P08 complete |

Problems hit and fixed:
- P07's "≈26k unique bitsets" was a line_bits row count; corrected to 6,958 / 2,414 (D-57; P07 untouched).
- P07's T3 cap cost(S) ≤ cost(ALL) never binds under optimal packing; replaced (D-55).
- The first DAG exceeded the available time; K20 (N-2) and K22 (XC-lite) were made optional. A 0.5 h shortfall at cap 3 remains and is recorded (R-62, UE-12).
- DEGRADED_NO_MAPS was simplified to RUN_ALL, because T1 condition 4 needs the fixture map.
- 19 first stated X-04 under --cpus=8; corrected to the kit Makefile flags (2 cores, 4 GB).
- D-51 first omitted that build-time coverage is officially permitted; the rejection is now stated as a design preference, not compliance.
- 15 listed A5 as the Dockerfile owner, conflicting with the DAG (K02 = A7); fixed.

Boundary compliance:
- No product was built; no starter project was modified.
- The kit was read as data only; neither `make sample` nor any kit file was executed (UE-16).
- No patch→test or edit-kind→test table was created.
- No benchmark or rank claims; hours and safety are labelled HYPOTHESIS.
- No consolidated P07 package or other agents' dossiers were received; none are claimed.

## P08 acceptance checklist
- [x] All P07 candidates considered (14/18 §1)
- [x] One primary and one backup justified (14/18, D-49/D-50)
- [x] All product modules defined (14/03, 14/07)
- [x] Interfaces documented (14/07)
- [x] Build-time and runtime separated (14/02, 04, 05, 15)
- [x] Data structures specified (14/08)
- [x] Selection logic described (14/09, 10)
- [x] Scheduling integrated (14/11, 12)
- [x] Safety and fallback defined (14/13)
- [x] Official restrictions incorporated (14/14)
- [x] Agent ownership allocated (14/16)
- [x] Task DAG complete and validated (14/17, E-P8-4)
- [x] Phase 2 can begin without inventing architecture; 16 open decisions with defaults (14/19, 14/20)
""")
print("rows", len(rows))
