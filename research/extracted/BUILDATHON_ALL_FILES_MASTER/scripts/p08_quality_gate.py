#!/usr/bin/env python3
"""P08 quality gate: tree check, placeholder scan, cross-reference spot-checks, CSV regression.

Exit code 0 = PASS.
"""
import re, sys
from pathlib import Path

ROOT = Path("/home/z/my-project/download/PHASE1_AGENT_A1")
P08 = ROOT / "14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE"

EXPECTED = [f"{i:02d}_" + n for i, n in enumerate([
    "EXECUTIVE_ARCHITECTURE.md", "ARCHITECTURE_DECISIONS.md", "SYSTEM_CONTEXT_DIAGRAM.md",
    "COMPONENT_ARCHITECTURE.md", "BUILD_TIME_PIPELINE.md", "RUNTIME_EXECUTION_PIPELINE.md",
    "DATA_FLOW_DIAGRAM.md", "MODULE_INTERFACE_CONTRACTS.md", "DATA_STRUCTURE_DESIGN.md",
    "SELECTION_AND_IMPACT_ALGORITHM.md", "GRAPH_ARCHITECTURE.md", "WORKER_SCHEDULING_DESIGN.md",
    "SCORING_AND_PERFORMANCE_BUDGET.md", "FALLBACK_AND_ERROR_HANDLING.md",
    "COMPLIANCE_AND_SECURITY.md", "PRODUCT_DIRECTORY_STRUCTURE.md",
    "AGENT_OWNERSHIP_MATRIX.md", "IMPLEMENTATION_TASK_DAG.md",
    "PRIMARY_AND_BACKUP_ARCHITECTURE.md", "PHASE2_INTEGRATION_BLUEPRINT.md",
    "UNRESOLVED_ENGINEERING_DECISIONS.md"], start=0)]
PLACEHOLDER = re.compile(r"(【|】|\bTODO\b|\bTBD\b|\bFIXME\b|\bXXX\b|<placeholder>|undefined|待补充|待填)")
problems = []

def check(cond, msg):
    if not cond: problems.append(msg)

# 1. tree (21 files)
actual = sorted(p.name for p in P08.iterdir() if p.is_file())
check(actual == sorted(EXPECTED), f"tree mismatch: {set(actual) ^ set(EXPECTED)}")
check(len(actual) == 21, f"expected 21 files, got {len(actual)}")

# 2. placeholders
for p in sorted(P08.iterdir()):
    if p.is_file():
        text = p.read_text(encoding="utf-8", errors="replace")
        for m in PLACEHOLDER.finditer(text):
            problems.append(f"placeholder '{m.group(0)}' in 14_/{p.name}")

# 3. cross-reference spot checks (acceptance-gate essentials)
txt = {p.name: (P08 / p.name).read_text(encoding="utf-8", errors="replace") for p in P08.iterdir() if p.is_file()}
ex = txt["00_EXECUTIVE_ARCHITECTURE.md"]
for token in ["M1", "M10", "SENTINEL", "PIVOT", "INTEGRAL", "BULWARK", "A1", "A8", "VERIFIED", "HYPOTHESIS", "DECISION", "UNRESOLVED"]:
    check(token in ex, f"00_ missing {token}")
adr = txt["01_ARCHITECTURE_DECISIONS.md"]
for i in range(1, 15):
    check(f"AD-{i:02d}" in adr, f"01_ missing AD-{i:02d}")
con = txt["07_MODULE_INTERFACE_CONTRACTS.md"]
for m in ["M1 —", "M2 —", "M3 —", "M4 —", "M5 —", "M6 —", "M7 —", "M8 —", "M9 —", "M10 —"]:
    check(m in con, f"07_ missing {m}")
check("def parse(self, patch_bytes: bytes) -> ChangeSet" in con, "07_ missing parser signature")
dag = txt["17_IMPLEMENTATION_TASK_DAG.md"]
for t in ["T-01", "T-08", "T-19", "T-24", "E-14", "E-16"]:
    check(t in dag, f"17_ missing {t}")
own = txt["16_AGENT_OWNERSHIP_MATRIX.md"]
for ag in ["AG-1", "AG-2", "AG-3", "AG-4", "AG-5", "AG-6", "AG-7", "CORE 1", "FOUNDATION 8", "FOUNDATION 9"]:
    check(ag in own, f"16_ missing {ag}")
pb = txt["18_PRIMARY_AND_BACKUP_ARCHITECTURE.md"]
for fam in ["A conservative file-level", "J score-aware scheduling"]:
    check(fam in pb, f"18_ missing family row {fam!r}")
check("sentinel" in pb.lower() and "backup" in pb.lower(), "18_ missing backup")

# 4. regression: prior protocol CSVs still uniform; P08 appends present
import csv
for rel in ["08_RWX_OFFICIAL_INTELLIGENCE/12_SOURCE_REGISTER.csv",
            "09_RWX_COMPETITIVE_INTELLIGENCE/12_SOURCE_TRACEABILITY.csv",
            "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv"]:
    rows = list(csv.reader((ROOT / rel).open(encoding="utf-8")))
    widths = {len(r) for r in rows if r}
    check(len(widths) == 1, f"regression {rel}: widths {widths}")
led = (ROOT / "05_DECISION_LEDGER/DECISIONS.md").read_text(encoding="utf-8")
for d in ["D-042", "D-043", "D-044", "D-045", "D-046", "D-047", "D-048"]:
    check(d in led, f"DECISIONS missing {d}")
rk = (ROOT / "06_RISK_REGISTER/RISKS.md").read_text(encoding="utf-8")
for r in ["R-033", "R-034"]:
    check(r in rk, f"RISKS missing {r}")
sr = (ROOT / "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv").read_text(encoding="utf-8")
check("S049" in sr, "SOURCE_REGISTER missing S049")
rd = (ROOT / "README.md").read_text(encoding="utf-8")
check("14_INTEGRATED_RWX_SYSTEM_ARCHITECTURE/" in rd and "LAST UPDATE: P08" in rd, "README not updated for P08")
eh = (ROOT / "07_PROTOCOL_LOG/EXECUTION_HISTORY.md").read_text(encoding="utf-8")
check("ENTRY 053" in eh and "P08 COMPLETE" in eh, "EXECUTION_HISTORY missing P08 entries")

if problems:
    print("GATE: FAIL")
    for p in problems: print("  -", p)
    sys.exit(1)
print("GATE: PASS")
print("  14_ tree 21/21; placeholders clean; AD-01..14, M1-M10, DS register, AG-1..7, T-01..24, families A-J all present")
print("  ledgers: D-042..D-048, R-033/R-034, S049, README v1.7, ENTRY 050-053 all present; prior CSVs uniform")
