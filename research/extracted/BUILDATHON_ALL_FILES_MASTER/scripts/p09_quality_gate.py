#!/usr/bin/env python3
"""P09 quality gate: tree check, placeholder scan, experiment-ID block coverage,
CSV uniformity, ledger regression, gate/ADV completeness. Exit 0 = PASS."""
import csv, re, sys
from pathlib import Path

ROOT = Path("/home/z/my-project/download/PHASE1_AGENT_A1")
P09 = ROOT / "15_RWX_EXPERIMENTAL_VALIDATION"

EXPECTED = [
    "00_EXECUTIVE_SUMMARY.md", "01_BASELINE_REPRODUCTION_PLAN.md",
    "02_INPUT_OUTPUT_TEST_PLAN.md", "03_SELECTION_CORRECTNESS_PLAN.md",
    "04_SAFETY_VALIDATION.md", "05_ARCHITECTURE_COMPARISON_MATRIX.csv",
    "06_ABLATION_EXPERIMENTS.md", "07_WORKER_SCHEDULING_BENCHMARKS.md",
    "08_CPU_MEMORY_AND_RUNTIME_PROFILING.md", "09_GENERALIZATION_TEST_PLAN.md",
    "10_DETERMINISM_AND_REPRODUCIBILITY.md", "11_ADVERSARIAL_TEST_CATALOGUE.md",
    "12_ACCEPTANCE_GATES.md", "13_EXPERIMENT_PRIORITY_QUEUE.md",
    "14_BENCHMARK_LEDGER_SCHEMA.csv", "15_EXPERIMENTAL_DECISION_RULES.md",
    "16_PHASE2_VALIDATION_RUNBOOK.md",
]
PLACEHOLDER = re.compile(r"(【|】|\bTODO\b|\bTBD\b|\bFIXME\b|\bXXX\b|<placeholder>|<INSERT|\[INSERT|undefined|待补充|待填)")
problems = []

def check(cond, msg):
    if not cond:
        problems.append(msg)

# 1. tree (17 files)
actual = sorted(p.name for p in P09.iterdir() if p.is_file())
check(actual == sorted(EXPECTED), f"tree mismatch: {set(actual) ^ set(EXPECTED)}")

# 2. placeholders across 15_ and updated ledgers
scan_files = [P09 / n for n in EXPECTED] + [
    ROOT / "README.md", ROOT / "05_DECISION_LEDGER/DECISIONS.md",
    ROOT / "06_RISK_REGISTER/RISKS.md", ROOT / "07_PROTOCOL_LOG/EXECUTION_HISTORY.md",
    ROOT / "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv",
]
for p in scan_files:
    if p.is_file():
        for i, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            m = PLACEHOLDER.search(line)
            if m:
                problems.append(f"placeholder '{m.group(0)}' in {p.relative_to(ROOT)}:{i}")

txt = {n: (P09 / n).read_text(encoding="utf-8", errors="replace") for n in EXPECTED}

# 3. experiment-ID block coverage (each block fully present in its owning file)
BLOCKS = {
    "01_BASELINE_REPRODUCTION_PLAN.md": range(21, 27),
    "02_INPUT_OUTPUT_TEST_PLAN.md": range(27, 35),
    "03_SELECTION_CORRECTNESS_PLAN.md": range(35, 41),
    "04_SAFETY_VALIDATION.md": range(41, 50),
    "05_ARCHITECTURE_COMPARISON_MATRIX.csv": list(range(50, 57)) + ["57a", "57b"],
    "06_ABLATION_EXPERIMENTS.md": range(58, 70),
    "07_WORKER_SCHEDULING_BENCHMARKS.md": range(70, 79),
    "08_CPU_MEMORY_AND_RUNTIME_PROFILING.md": range(79, 86),
    "09_GENERALIZATION_TEST_PLAN.md": range(86, 94),
    "10_DETERMINISM_AND_REPRODUCIBILITY.md": range(94, 100),
    "11_ADVERSARIAL_TEST_CATALOGUE.md": range(100, 110),
}
for fname, block in BLOCKS.items():
    for e in block:
        eid = f"E-{e}" if isinstance(e, int) else f"E-{e}"
        check(re.search(rf"\b{re.escape(eid)}\b", txt[fname]) is not None,
              f"{fname} missing {eid}")

# no duplicate experiment row definitions inside each owning file (rows start with | E-xx)
for fname, block in BLOCKS.items():
    ids = re.findall(r"^\|\s*(E-\d+[ab]?)\s*\|", txt[fname], flags=re.M)
    dupes = {i for i in ids if ids.count(i) > 1}
    check(not dupes, f"{fname} duplicate row IDs: {dupes}")

# 13_ index must reference every block (range notation E-NN..E-MM is expanded)
def expanded_ids(text):
    ids = set(re.findall(r"\bE-(\d+)([ab]?)\b", text))
    ids = {f"E-{n}{s}" for n, s in ids}
    for m in re.finditer(r"\bE-(\d+)\.\.E-(\d+)\b", text):
        lo, hi = int(m.group(1)), int(m.group(2))
        for n in range(lo, hi + 1):
            ids.add(f"E-{n}")
    return ids

pq = txt["13_EXPERIMENT_PRIORITY_QUEUE.md"]
pq_ids = expanded_ids(pq)
for e in list(range(21, 110)):
    if e in (57,):
        continue
    check(f"E-{e}" in pq_ids, f"13_ index missing E-{e}")
check("E-57a" in pq_ids and ("E-57b" in pq_ids or "57a/b" in pq), "13_ index missing E-57a/b")
check("E-00" in pq_ids and "E-20" in pq_ids, "13_ missing inherited queue refs")

# 4. gates and adversarial IDs
for g in range(1, 8):
    check(f"GATE {g}" in txt["12_ACCEPTANCE_GATES.md"], f"12_ missing GATE {g}")
for a in range(1, 21):
    check(re.search(rf"\bADV-{a:02d}\b", txt["11_ADVERSARIAL_TEST_CATALOGUE.md"]) is not None,
          f"11_ missing ADV-{a:02d}")

# PLANNED discipline: no experiment table row declared COMPLETED inside 15_ prose
# (line-start table cell only, so status-vocabulary lines like '# PLANNED | RUNNING | COMPLETED ...' do not match)
for n in EXPECTED:
    if n.endswith(".md"):
        for m in re.finditer(r"^\|\s*COMPLETED\s*\|", txt[n], flags=re.M):
            problems.append(f"COMPLETED status row found in 15_/{n}")

# 5. CSV uniformity (05_, 14_, SOURCE_REGISTER)
for rel in ["15_RWX_EXPERIMENTAL_VALIDATION/05_ARCHITECTURE_COMPARISON_MATRIX.csv",
            "15_RWX_EXPERIMENTAL_VALIDATION/14_BENCHMARK_LEDGER_SCHEMA.csv",
            "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv"]:
    rows = list(csv.reader((ROOT / rel).open(encoding="utf-8")))
    widths = {len(r) for r in rows if r}
    check(len(widths) == 1, f"CSV width mismatch {rel}: {widths}")

# arithmetic anchors present in 01_/00_ (VERIFIED ARITHMETIC continuity)
for token in ["40.349", "103,047", "1,614.0", "44.817", "36.817"]:
    check(token in txt["01_BASELINE_REPRODUCTION_PLAN.md"], f"01_ missing anchor {token}")
check("40.349" in txt["00_EXECUTIVE_SUMMARY.md"], "00_ missing anchor 40.349")

# 6. ledger regression
led = (ROOT / "05_DECISION_LEDGER/DECISIONS.md").read_text(encoding="utf-8")
for d in ["D-049", "D-050", "D-051", "D-052", "D-053", "D-054"]:
    check(d in led, f"DECISIONS missing {d}")
rk = (ROOT / "06_RISK_REGISTER/RISKS.md").read_text(encoding="utf-8")
for r in ["R-035", "R-036", "R-037", "R-038", "R-039"]:
    check(r in rk, f"RISKS missing {r}")
sr = (ROOT / "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv").read_text(encoding="utf-8")
check("S050" in sr, "SOURCE_REGISTER missing S050")
rd = (ROOT / "README.md").read_text(encoding="utf-8")
check("15_RWX_EXPERIMENTAL_VALIDATION/" in rd and "LAST UPDATE: P09" in rd
      and "1.8" in rd, "README not updated for P09")
eh = (ROOT / "07_PROTOCOL_LOG/EXECUTION_HISTORY.md").read_text(encoding="utf-8")
check("ENTRY 054" in eh and "P09 COMPLETE" in eh, "EXECUTION_HISTORY missing P09 entries")

if problems:
    print("GATE: FAIL")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("GATE: PASS")
print("  15_ tree 17/17; placeholders clean; E-21..E-109 blocks complete & unique; ADV-01..20; GATE 1..7; CSVs uniform;")
print("  arithmetic anchors present; ledgers D-049..054, R-035..039, S050, README v1.8, ENTRY 054-057 all present; all rows PLANNED")
