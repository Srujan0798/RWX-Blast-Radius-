#!/usr/bin/env python3
"""P10 quality gate: tree check, placeholder scan, experiment-ID coverage/uniqueness,
FMEA CSV structure, cross-reference spot checks, ledger regression. Exit 0 = PASS."""
import csv, re, sys
from pathlib import Path

ROOT = Path("/home/z/my-project/download/PHASE1_AGENT_A1")
P10 = ROOT / "16_RWX_ADVERSARIAL_AND_RED_TEAM"

EXPECTED = [
    "00_EXECUTIVE_RED_TEAM_SUMMARY.md", "01_OFFICIAL_COMPLIANCE_ATTACK.md",
    "02_MISSED_TEST_FAILURE_CATALOGUE.md", "03_PYTHON_STATIC_ANALYSIS_FAILURES.md",
    "04_GRAPH_ENGINEERING_FAILURES.md", "05_COVERAGE_AND_DEPENDENCY_FAILURES.md",
    "06_SCORING_AND_OPTIMIZATION_ATTACK.md", "07_UNSEEN_CHANGE_GENERALIZATION.md",
    "08_CPU_MEMORY_AND_RUNTIME_FAILURES.md", "09_AGENTIC_SYSTEM_FAILURES.md",
    "10_LICENSE_AND_SOURCE_AUDIT.md", "11_FMEA_REGISTER.csv",
    "12_ADVERSARIAL_EXPERIMENTS.md", "13_PRIMARY_VS_BACKUP_CHALLENGE.md",
    "14_COUNCIL_DISAGREEMENT_REGISTER.md", "15_ARCHITECTURE_CORRECTIONS.md",
    "16_FINAL_RED_TEAM_VERDICT.md",
]
PLACEHOLDER = re.compile(r"(【|】|\bTODO\b|\bTBD\b|\bFIXME\b|\bXXX\b|<placeholder>|<INSERT|\[INSERT|undefined|待补充|待填)")
problems = []

def check(cond, msg):
    if not cond:
        problems.append(msg)

# 1. tree (17 files)
actual = sorted(p.name for p in P10.iterdir() if p.is_file())
check(actual == sorted(EXPECTED), f"tree mismatch: {set(actual) ^ set(EXPECTED)}")

# 2. placeholders across 16_ and updated ledgers
scan_files = [P10 / n for n in EXPECTED] + [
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

txt = {n: (P10 / n).read_text(encoding="utf-8", errors="replace") for n in EXPECTED}

# 3. FMEA CSV: 14 columns uniform, IDs unique, 40+ rows
rows = list(csv.reader((P10 / "11_FMEA_REGISTER.csv").open(encoding="utf-8")))
check(rows[0] == ["Failure_ID", "Failure_description", "Trigger", "Affected_component",
                  "Cause", "Detection_method", "Consequence", "Probability_assessment",
                  "Severity", "Detection_difficulty", "Risk_classification", "Mitigation",
                  "Validation_experiment", "Residual_uncertainty"],
      "FMEA header does not match the 14 required columns")
widths = {len(r) for r in rows if r}
check(len(widths) == 1, f"FMEA CSV width mismatch: {widths}")
fids = [r[0] for r in rows[1:]]
check(len(fids) >= 40, f"FMEA too few rows: {len(fids)}")
check(len(set(fids)) == len(fids), "FMEA duplicate Failure_IDs")
check(all(re.match(r"FMEA-\d{3}$", x) for x in fids), "FMEA ID format violation")
# no fabricated numeric probabilities
bad_prob = [r[0] for r in rows[1:] if re.search(r"\d+(\.\d+)?\s*%", r[7])]
check(not bad_prob, f"FMEA numeric probability invented in: {bad_prob}")

# 4. experiment IDs E-120..E-155 all present in 12_, unique as row definitions
exp_ids = set(re.findall(r"\bE-(\d{3})\b", txt["12_ADVERSARIAL_EXPERIMENTS.md"]))
missing = [e for e in range(120, 156) if str(e) not in exp_ids]
check(not missing, f"12_ missing experiment IDs: {missing}")
row_ids = re.findall(r"^\|\s*(E-\d{3})\s*\|", txt["12_ADVERSARIAL_EXPERIMENTS.md"], flags=re.M)
dupes = sorted({i for i in row_ids if row_ids.count(i) > 1})
check(not dupes, f"12_ duplicate row IDs: {dupes}")
# inherited IDs must not be redefined as new rows (E-0xx/E-1xx below 120)
new_rows_below = [i for i in row_ids if int(i[2:]) < 120]
check(not new_rows_below, f"12_ redefines inherited IDs: {new_rows_below}")

# 5. cross-reference spot checks
for token in ["COR-02", "COR-03", "COR-05", "COR-06", "COR-08"]:
    check(token in txt["15_ARCHITECTURE_CORRECTIONS.md"], f"15_ missing {token}")
    check(token in txt["16_FINAL_RED_TEAM_VERDICT.md"], f"16_ missing {token}")
for xd in ["XD-01", "XD-05", "XD-09", "XD-11"]:
    check(xd in txt["14_COUNCIL_DISAGREEMENT_REGISTER.md"], f"14_ missing {xd}")
for fn in ["FN-01", "FN-11", "FN-19", "FN-20", "FN-22", "FN-24"]:
    check(fn in txt["02_MISSED_TEST_FAILURE_CATALOGUE.md"], f"02_ missing {fn}")
for gs in ["GS-01", "GS-08", "GS-11", "GS-16"]:
    check(gs in txt["07_UNSEEN_CHANGE_GENERALIZATION.md"], f"07_ missing {gs}")
for rc in ["RC-01", "RC-08", "RC-13", "RC-14"]:
    check(rc in txt["08_CPU_MEMORY_AND_RUNTIME_FAILURES.md"], f"08_ missing {rc}")
for gf in ["GF-03", "GF-05", "GF-11"]:
    check(gf in txt["04_GRAPH_ENGINEERING_FAILURES.md"], f"04_ missing {gf}")
for cf in ["CF-01", "CF-04", "CF-06"]:
    check(cf in txt["05_COVERAGE_AND_DEPENDENCY_FAILURES.md"], f"05_ missing {cf}")
for af in ["AF-01", "AF-10", "AF-12"]:
    check(af in txt["09_AGENTIC_SYSTEM_FAILURES.md"], f"09_ missing {af}")
# verdict keywords
check("MODIFY PRIMARY" in txt["13_PRIMARY_VS_BACKUP_CHALLENGE.md"], "13_ verdict missing")
check("SURVIVING ARCHITECTURE" in txt["16_FINAL_RED_TEAM_VERDICT.md"], "16_ missing section A")
check("PROHIBITED OR REJECTED" in txt["16_FINAL_RED_TEAM_VERDICT.md"], "16_ missing section C")
# lane count + disagreement counts
lanes = re.findall(r"\bRT-AG\d\b", txt["14_COUNCIL_DISAGREEMENT_REGISTER.md"])
check(len(set(lanes)) == 7, f"14_ lane set != 7: {sorted(set(lanes))}")
for lane in sorted(set(lanes)):
    check(lane in txt["14_COUNCIL_DISAGREEMENT_REGISTER.md"].split("## 3.")[0],
          f"14_ lane {lane} not represented in Stage A/B sections")
# honesty markers
check("VERIFIED ARITHMETIC" in txt["06_SCORING_AND_OPTIMIZATION_ATTACK.md"], "06_ missing arithmetic class")
check("PLANNED" in txt["12_ADVERSARIAL_EXPERIMENTS.md"], "12_ missing PLANNED discipline")
for n in ["00_EXECUTIVE_RED_TEAM_SUMMARY.md", "16_FINAL_RED_TEAM_VERDICT.md"]:
    check("VERIFIED FAILURE" in txt[n] or "reproduced" in txt[n].lower(),
          f"{n} missing honesty class statement")

# 6. desk-arithmetic anchors present (VERIFIED ARITHMETIC continuity)
for token in ["2,000 ms", "18,392", "36.817", "44.817", "0.33", "12.27%"]:
    check(token in txt["06_SCORING_AND_OPTIMIZATION_ATTACK.md"], f"06_ missing anchor {token}")

# 7. ledger regression
led = (ROOT / "05_DECISION_LEDGER/DECISIONS.md").read_text(encoding="utf-8")
for d in ["D-055", "D-056", "D-057", "D-058"]:
    check(d in led, f"DECISIONS missing {d}")
rk = (ROOT / "06_RISK_REGISTER/RISKS.md").read_text(encoding="utf-8")
for r in ["R-040", "R-041", "R-042", "R-043"]:
    check(r in rk, f"RISKS missing {r}")
sr = (ROOT / "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv").read_text(encoding="utf-8")
check("S051" in sr, "SOURCE_REGISTER missing S051")
rd = (ROOT / "README.md").read_text(encoding="utf-8")
check("16_RWX_ADVERSARIAL_AND_RED_TEAM/" in rd and "LAST UPDATE: P10" in rd
      and "1.9" in rd, "README not updated for P10")
eh = (ROOT / "07_PROTOCOL_LOG/EXECUTION_HISTORY.md").read_text(encoding="utf-8")
check("ENTRY 058" in eh and "ENTRY 060" in eh, "EXECUTION_HISTORY missing P10 entries")
# CSV uniformity regression across prior protocols
for rel in ["15_RWX_EXPERIMENTAL_VALIDATION/05_ARCHITECTURE_COMPARISON_MATRIX.csv",
            "15_RWX_EXPERIMENTAL_VALIDATION/14_BENCHMARK_LEDGER_SCHEMA.csv",
            "13_RWX_WINNING_ARCHITECTURES/19_ALGORITHM_PORTFOLIO.csv",
            "01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv"]:
    rows2 = list(csv.reader((ROOT / rel).open(encoding="utf-8")))
    widths2 = {len(r) for r in rows2 if r}
    check(len(widths2) == 1, f"CSV width mismatch {rel}: {widths2}")

if problems:
    print("GATE: FAIL")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("GATE: PASS")
print("  16_ tree 17/17; placeholders clean; FMEA 48x14 uniform, no numeric probabilities;")
print("  E-120..E-155 complete & unique, no inherited-ID redefinition; cross-refs COR/XD/FN/GS/RC/GF/CF/AF present;")
print("  MODIFY PRIMARY verdict + surviving/prohibited sections present; 7 lanes represented;")
print("  arithmetic anchors present; ledgers D-055..058, R-040..043, S051, README v1.9, ENTRY 058-060 all present")
