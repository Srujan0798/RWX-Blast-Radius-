#!/usr/bin/env python3
"""P06 quality gate: CSV parse checks across the dossier + P06 tree structure +
placeholder scan on the new 12_ directory (manifest gate covers the rest)."""

import csv
import sys
from pathlib import Path

DOSSIER = Path("/home/z/my-project/download/PHASE1_AGENT_A1")
P06 = DOSSIER / "12_AGENTIC_HARNESS_AND_ORCHESTRATION"

EXPECTED_P06 = [
    "00_EXECUTIVE_SUMMARY.md", "01_AGENTIC_ECOSYSTEM_COMPARISON.md",
    "02_NINE_PART_OPERATING_ARCHITECTURE.md", "03_MODEL_ROUTING_MATRIX.md",
    "04_HIERARCHICAL_AGENT_ARCHITECTURE.md", "05_THIRTY_SKILL_ACTIVATION_MATRIX.csv",
    "06_TOOL_AND_PLUGIN_REGISTRY.md", "07_HARNESS_ENGINEERING.md",
    "08_EXECUTION_LOOP_ARCHITECTURE.md", "09_MEMORY_AND_CONTEXT_ENGINEERING.md",
    "10_DETERMINISTIC_CONTROL_PLANE.md", "11_GRAPH_AND_TASK_ORCHESTRATION.md",
    "12_SECURITY_AND_PERMISSION_MODEL.md", "13_EVALUATION_AND_OBSERVABILITY.md",
    "14_DEVELOPMENT_TIME_ARCHITECTURE.md", "15_PRODUCT_TIME_BOUNDARY.md",
    "16_IMPLEMENTATION_PRIORITY.md", "17_PHASE2_OPERATING_BLUEPRINT.md",
    "18_UNRESOLVED_QUESTIONS.md",
]

PLACEHOLDER_TOKENS = ["TODO", "FIXME", "<INSERT", "[INSERT", "XXX",
                      "placeholder-removed", "undefined", "待补充", "【"]

problems = []

# 1. P06 tree structure
present = sorted(p.name for p in P06.iterdir())
missing = [f for f in EXPECTED_P06 if f not in present]
extra = [f for f in present if f not in EXPECTED_P06]
if missing:
    problems.append(f"P06 missing files: {missing}")
if extra:
    problems.append(f"P06 unexpected files: {extra}")

# 2. Placeholder scan on P06 text files
for p in P06.iterdir():
    if p.suffix.lower() in {".md", ".csv"}:
        text = p.read_text(encoding="utf-8", errors="replace")
        for tok in PLACEHOLDER_TOKENS:
            if tok in text:
                problems.append(f"placeholder token '{tok}' in 12_/{p.name}")

# 3. CSV parse checks (all dossier CSVs)
csvs = sorted(DOSSIER.rglob("*.csv"))
for p in csvs:
    try:
        with open(p, newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))
        # Known pre-existing artifact (P02 convention, disclosed here rather than
        # silently repaired): 08_OFFICIAL_COMPETITION_INTELLIGENCE/10_ begins with a
        # markdown-style title block (comment/blank lines) before the CSV header.
        # Preserve policy forbids rewriting P02 content, so width<=1 non-data lines
        # at the head are classified as header block; ALL remaining rows must be
        # uniform width.
        body_start = 0
        while body_start < len(rows) and len(rows[body_start]) <= 1:
            body_start += 1
        header_block = body_start
        body = rows[body_start:]
        widths = {len(r) for r in body if r}
        rel = p.relative_to(DOSSIER)
        if len(widths) > 1:
            problems.append(f"ragged CSV {rel}: data-row widths {sorted(widths)}")
        tag = f" (+{header_block} pre-existing header-block lines)" if header_block else ""
        print(f"CSV OK {rel}: {len(body)} data rows x {sorted(widths)} cols{tag}")
        if p.name == "05_THIRTY_SKILL_ACTIVATION_MATRIX.csv":
            if len(rows) != 31:
                problems.append(f"P06 skill matrix must have 31 rows (header+30), got {len(rows)}")
            if rows[0][:2] != ["id", "name"]:
                problems.append("P06 skill matrix header wrong")
            ids = [r[0] for r in rows[1:]]
            if ids != [str(i) for i in range(1, 31)]:
                problems.append("P06 skill matrix ids not 1..30 sequential")
        if p.name == "SOURCE_REGISTER.csv":
            ids = [r[0] for r in rows[1:] if r and r[0].startswith("S")]
            tail = ids[-1]
            if tail != "S046":
                problems.append(f"SOURCE_REGISTER tail is {tail}, expected S046")
    except Exception as e:
        problems.append(f"CSV parse FAILED {p.name}: {e}")

# 4. Empty-cell check on the P06 matrix (decision-relevant columns)
mat = P06 / "05_THIRTY_SKILL_ACTIVATION_MATRIX.csv"
with open(mat, newline="", encoding="utf-8") as f:
    rows = list(csv.reader(f))
for i, r in enumerate(rows[1:], start=2):
    for j in (7, 8):  # activation_decision, priority_tier
        if j < len(r) and not r[j].strip():
            problems.append(f"skill matrix row {i}: empty decision column")

print()
if problems:
    print("GATE: FAIL")
    for pr in problems:
        print("  PROBLEM:", pr)
    sys.exit(1)
print("GATE: PASS — P06 structure complete, CSVs parse clean, placeholder scan clean")
