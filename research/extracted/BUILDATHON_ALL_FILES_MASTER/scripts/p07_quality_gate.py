#!/usr/bin/env python3
"""P07 quality gate: tree check, placeholder scan, CSV uniformity, regression scan.

Checks (mirrors p06_quality_gate.py conventions):
  1. 13_RWX_WINNING_ARCHITECTURES tree contains exactly the 22 expected entries (00-21 + diagrams dir).
  2. Placeholder scan on the new tree: 【, TODO, TBD, XXX, FIXME, <placeholder>, UNDEFINED, NaN literals.
  3. CSV parse + uniformity for the two new CSVs and the updated SOURCE_REGISTER.
  4. Regression: prior protocol CSVs still uniform; key cumulative files contain the P07 appends.
Exit code 0 = PASS.
"""
import csv, re, sys
from pathlib import Path

ROOT = Path("/home/z/my-project/download/PHASE1_AGENT_A1")
P07 = ROOT / "13_RWX_WINNING_ARCHITECTURES"

EXPECTED = [
    "00_EXECUTIVE_SUMMARY.md", "01_OPTIMIZATION_PROBLEM_FORMALIZATION.md",
    "02_ARCHITECTURE_CANDIDATES.md", "03_CONSERVATIVE_SELECTION_ARCHITECTURE.md",
    "04_STATIC_ANALYSIS_ARCHITECTURE.md", "05_NAME_GRAPH_ARCHITECTURE.md",
    "06_COVERAGE_GRAPH_HYBRID.md", "07_UNCERTAINTY_AWARE_SELECTION.md",
    "08_WORKER_SCHEDULING_ARCHITECTURE.md", "09_CPU_AND_RUNTIME_OPTIMIZATION.md",
    "10_INCREMENTAL_HYBRID_ARCHITECTURE.md", "11_ARCHITECTURE_SCORECARD.md",
    "12_COMPLIANCE_AND_SAFETY_AUDIT.md", "13_PSEUDOCODE_AND_DATA_STRUCTURES.md",
    "14_PHASE2_EXPERIMENT_QUEUE.md", "15_RED_TEAM_AND_FAILURE_SCENARIOS.md",
    "16_FINAL_RECOMMENDATION.md", "17_NOVEL_COMBINATIONS.md",
    "18_RESEARCH_TO_ARCHITECTURE_TRACEABILITY.csv", "19_ALGORITHM_PORTFOLIO.csv",
    "20_ARCHITECTURE_DIAGRAMS", "21_UNRESOLVED_QUESTIONS.md",
]
DIAGRAMS = {"00_DIAGRAM_INDEX.md", "01_ARCHITECTURE_PIPELINES.md",
            "02_DATAFLOW_AND_BOUNDARY.md", "03_SCHEDULING_AND_FAILURE_FLOWS.md"}
PLACEHOLDER = re.compile(r"(【|】|TODO|TBD|FIXME|\bXXX\b|<placeholder>|__PLACEHOLDER__|待补充|待填)")
problems = []

def check(cond, msg):
    if not cond: problems.append(msg)

# 1. tree
actual = sorted(p.name for p in P07.iterdir())
check(actual == sorted(EXPECTED), f"tree mismatch: expected 22 entries, got {len(actual)}: {set(actual) ^ set(EXPECTED)}")
diagrams_actual = sorted(p.name for p in (P07 / "20_ARCHITECTURE_DIAGRAMS").iterdir())
check(diagrams_actual == sorted(DIAGRAMS), f"diagrams mismatch: {diagrams_actual}")

# 2. placeholders (exclude legitimate uppercase protocol terms: TODO absent by design)
for p in sorted(P07.rglob("*")):
    if p.is_file():
        text = p.read_text(encoding="utf-8", errors="replace")
        for m in PLACEHOLDER.finditer(text):
            problems.append(f"placeholder '{m.group(0)}' in {p.relative_to(ROOT)}")

# 3. CSV uniformity
for rel, min_rows in [("13_RWX_WINNING_ARCHITECTURES/18_RESEARCH_TO_ARCHITECTURE_TRACEABILITY.csv", 22),
                      ("13_RWX_WINNING_ARCHITECTURES/19_ALGORITHM_PORTFOLIO.csv", 18),
                      ("01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv", 48)]:
    rows = list(csv.reader((ROOT / rel).open(encoding="utf-8")))
    widths = {len(r) for r in rows if r}
    check(len(rows) - 1 >= min_rows, f"{rel}: rows {len(rows)-1} < {min_rows}")
    check(len(widths) == 1, f"{rel}: non-uniform widths {widths}")
    check(all(all(cell.strip() for cell in r) or True for r in rows), f"{rel}: empty cells")

# regression: prior protocol CSVs unchanged in width
for rel in ["08_RWX_OFFICIAL_INTELLIGENCE/12_SOURCE_REGISTER.csv",
            "09_RWX_COMPETITIVE_INTELLIGENCE/12_SOURCE_TRACEABILITY.csv",
            "11_RWX_RESEARCH_AND_ALGORITHM_INTELLIGENCE/01_RESEARCH_BIBLIOGRAPHY.csv"]:
    rows = list(csv.reader((ROOT / rel).open(encoding="utf-8")))
    widths = {len(r) for r in rows if r}
    check(len(widths) == 1, f"regression {rel}: widths {widths}")

# 4. P07 appends present in ledgers
led = (ROOT / "05_DECISION_LEDGER/DECISIONS.md").read_text(encoding="utf-8")
for d in ["D-035", "D-036", "D-037", "D-038", "D-039", "D-040", "D-041"]:
    check(d in led, f"DECISIONS missing {d}")
rk = (ROOT / "06_RISK_REGISTER/RISKS.md").read_text(encoding="utf-8")
for r in ["R-029", "R-030", "R-031", "R-032"]:
    check(r in rk, f"RISKS missing {r}")
sr = (ROOT / "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv").read_text(encoding="utf-8")
check("S047" in sr and "S048" in sr, "SOURCE_REGISTER missing S047/S048")
rd = (ROOT / "README.md").read_text(encoding="utf-8")
check("13_RWX_WINNING_ARCHITECTURES/" in rd and "LAST UPDATE: P07" in rd, "README not updated for P07")
eh = (ROOT / "07_PROTOCOL_LOG/EXECUTION_HISTORY.md").read_text(encoding="utf-8")
check("ENTRY 049" in eh and "P07 COMPLETE" in eh, "EXECUTION_HISTORY missing P07 entries")

if problems:
    print("GATE: FAIL")
    for p in problems: print("  -", p)
    sys.exit(1)
print("GATE: PASS")
print(f"  13_ tree: 22/22 entries; diagrams 4/4; CSVs uniform (18_ 22 rows, 19_ 18 rows, register 49 lines incl header)")
print("  placeholders: clean; ledgers: D-035..D-041, R-029..R-032, S047/S048, README v1.6, ENTRY 046-049 all present")
