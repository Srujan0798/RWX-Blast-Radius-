"""P04 quality gate: verify 15 deliverable files, parse CSVs, placeholder scan."""
import csv, os, re, sys

BASE = "/home/z/my-project/download/PHASE1_AGENT_A1/10_RWX_CAPABILITY_AND_RESOURCE_MAPPING"
expected = ["00_EXECUTIVE_SUMMARY.md","01_NINE_PART_ARCHITECTURE_MAPPING.md","02_THIRTY_SKILL_AUDIT.csv",
"03_MODEL_ALLOCATION_MATRIX.md","04_AGENT_RESPONSIBILITY_MATRIX.md","05_PLUGIN_AND_TOOL_INVENTORY.md",
"06_HARNESS_CAPABILITY_MAP.md","07_GRAPH_ENGINEERING_MAP.md","08_RESEARCH_RESOURCE_MAP.md",
"09_HARDWARE_AND_COMPUTE_PLAN.md","10_DEVELOPMENT_VS_PRODUCT.md","11_CAPABILITY_REQUIREMENT_MATRIX.csv",
"12_INTEGRATION_COSTS.md","13_RESOURCE_RISK_REGISTER.md","14_PHASE2_RESOURCE_BLUEPRINT.md"]
fails = []
for f in expected:
    p = os.path.join(BASE, f)
    if not os.path.exists(p) or os.path.getsize(p) == 0:
        fails.append(f"MISSING/EMPTY: {f}")
print(f"1) files: {len(expected)} expected, {sum(os.path.exists(os.path.join(BASE,f)) for f in expected)} present")

# CSV parse checks
with open(os.path.join(BASE,"02_THIRTY_SKILL_AUDIT.csv"), newline="", encoding="utf-8") as fh:
    rows = list(csv.DictReader(fh))
    ids = [r["id"] for r in rows]
    verdicts = {}
    for r in rows:
        verdicts[r["verdict"].split(" ")[0].split("(")[0]] = verdicts.get(r["verdict"].split(" ")[0].split("(")[0],0)+1
    print(f"2) skill audit: {len(rows)} data rows; ids 1..30 complete: {sorted(map(int,ids))==list(range(1,31))}; verdict counts: {verdicts}")
    bad = [r["id"] for r in rows if not (r["repo_url"].startswith("http") or r["repo_url"].startswith("NO OFFICIAL REPO"))]
    if bad: fails.append(f"bad urls: {bad}")
with open(os.path.join(BASE,"11_CAPABILITY_REQUIREMENT_MATRIX.csv"), newline="", encoding="utf-8") as fh:
    rows2 = list(csv.DictReader(fh))
    reqs = sorted({r["requirement_id"] for r in rows2})
    print(f"3) capability matrix: {len(rows2)} data rows; requirement coverage: {reqs}")
    if reqs != ["A","B","C","D","E","F","G"]: fails.append("requirement coverage incomplete")

# placeholder scan across the new dir + edited ledgers
pat = re.compile(r"XXX|TODO|TBD|待补充|【】|____|undefined|NaN(?![a-z])")
scan_files = [os.path.join(BASE,f) for f in expected]
ledgers = ["/home/z/my-project/download/PHASE1_AGENT_A1/README.md",
"/home/z/my-project/download/PHASE1_AGENT_A1/05_DECISION_LEDGER/DECISIONS.md",
"/home/z/my-project/download/PHASE1_AGENT_A1/06_RISK_REGISTER/RISKS.md",
"/home/z/my-project/download/PHASE1_AGENT_A1/07_PROTOCOL_LOG/EXECUTION_HISTORY.md",
"/home/z/my-project/download/PHASE1_AGENT_A1/01_OFFICIAL_SOURCES/SOURCE_REGISTER.csv"]
hits = []
for p in scan_files + ledgers:
    txt = open(p, encoding="utf-8").read()
    for m in pat.finditer(txt):
        hits.append((os.path.basename(p), m.group(0), txt[max(0,m.start()-30):m.end()+30].replace("\n"," ")))
print(f"4) placeholder scan: {len(hits)} hits")
for h in hits: print("   HIT:", h)

print("GATE:", "PASS" if not fails else f"FAIL {fails}")
sys.exit(1 if fails else 0)
