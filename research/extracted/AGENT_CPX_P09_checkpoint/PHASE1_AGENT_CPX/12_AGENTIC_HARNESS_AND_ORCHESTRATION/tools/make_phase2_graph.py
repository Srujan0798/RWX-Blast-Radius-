"""Writes evidence/phase2_taskgraph.json: P04 DAG N1-N12/G1-G3/T0 + P05 queue items, 15 required fields per node.
Estimates (est_h) are copied from P04 file 14 (midpoints of ranges) and P05 file 16; new nodes are P06 ESTIMATES."""
import json
TIER = {"A1": "T1", "A3": "T2", "A4": "T2", "A5": "T3", "A6": "T3", "A7": "T3", "A2": "T4"}
CODE = ["S01"]
rows = [
 # id, name, owner, objective, deps, skills, tools, inputs, outputs, acceptance, retry, review, est_h, source
 ("T0", "harness verification", "A1", "prove the dev harness works before engineering", [], [], ["claude", "codex", "docker", "git"], ["P04/14 T0 table"], ["ops/t0_report.md"], "all 7 T0 checks pass or fallback recorded", 1, "A2", 0.5, "P04"),
 ("N0", "control-plane setup", "A1", "CLAUDE.md, AGENTS.md, 4 project skills, 2 hooks, taskgraph.json", ["T0"], [], ["claude", "git"], ["12/10, 12/07"], [".claude/", "CLAUDE.md", "AGENTS.md", "ops/taskgraph.json", "ops/events.jsonl"], "taskgraph.py exit 0; deny-hook blocks a write to kit/", 1, "A2", 0.75, "P06"),
 ("N1", "repo scaffold + Dockerfile", "A7", "image builds under scorer limits", ["N0"], CODE, ["claude", "docker"], ["08/07"], ["Dockerfile", "README.md", "COMPLIANCE.md"], "CI job green on linux/amd64", 2, "A1", 0.5, "P04"),
 ("N2", "freeze interfaces", "A1", "map schemas, selector I/O, label format", ["N1"], [], ["claude"], ["08/03-04"], ["contracts/"], "A2 review passed; schema hash recorded", 1, "A2", 0.5, "P04"),
 ("N15", "selector I/O parse/validate/emit", "A7", "contract-exact I/O", ["N2"], CODE, ["claude", "pytest"], ["contracts/"], ["selector/io.py", "tests_dev/test_io.py"], "golden I/O tests pass", 2, "A2", 1.0, "P04/04"),
 ("N3", "import+symbol+fixture map builder", "A3", "deterministic static maps", ["N2"], CODE + ["S08"], ["claude", "graphify"], ["sqlglot@eb11aec"], ["tools/build_maps/static/", "maps/static/"], "byte-identical rebuild; <= 2 s CPU", 2, "A2", 2.5, "P04"),
 ("N4", "coverage map at eb11aec", "A3", "line/file -> tests", ["N2"], CODE, ["claude", "coverage"], ["sqlglot@eb11aec"], ["tools/build_maps/coverage/", "maps/coverage/"], "every test id mapped or explained", 2, "A2", 1.25, "P04"),
 ("N14", "checksum-rule safety (E-P5-Q8)", "A3", "docstring/line-number sensitivity", ["N2"], [], ["claude", "rg"], ["sqlglot tests"], ["analysis/checksum_rule.md"], "0 failing tests on checksum-equal edits", 1, "A2", 0.5, "P05"),
 ("N5", "corpus generator + blind split (E-P5-Q1)", "A6", ">= 200 mutants, >= 12 kinds, labelled", ["N2"], CODE, ["claude", "pytest"], ["sqlglot@eb11aec"], ["corpus/"], "double-label agreement 100 %", 2, "A2", 3.5, "P04/P05"),
 ("N13", "suite determinism (E-P5-Q6)", "A5", "list nondeterministic tests incl. test_generator_memory", ["N1"], [], ["docker", "pytest"], ["image"], ["bench/determinism/"], "5 runs + 2 orders; list published", 1, "A2", 0.75, "P05+P06"),
 ("N6", "selector rules", "A4", "diff -> entities -> tests, conservative fallback", ["N3", "N4", "N15"], CODE, ["claude", "pytest"], ["maps/"], ["selector/decide.py"], "0 misses on sample + practice", 2, "A2", 3.0, "P04"),
 ("N7", "packer LPT + fill + exact small-n (E-P5-Q3)", "A4", "optimal packing", ["N2"], CODE, ["claude", "pytest"], ["contracts/"], ["selector/pack.py"], "= brute force for n <= 10", 2, "A2", 1.0, "P04"),
 ("N8", "eval harness + regression table (E-P5-Q2)", "A6", "score every candidate identically", ["N5", "N6", "N7"], CODE, ["pytest"], ["corpus/", "selector/"], ["eval/"], "results JSON in git, reproducible", 2, "A2", 1.5, "P04"),
 ("G1", "gate G1", "A2", "0 held-out misses + compliance review", ["N8", "N13"], [], ["codex"], ["eval/", "COMPLIANCE.md"], ["reviews/G1.md"], "pass/fail recorded with evidence", 0, "A1", 0.5, "P04"),
 ("N9", "refinements (E-P4-4, E-P3-2)", "A4", "fewer seconds at 0 misses", ["G1", "N14"], CODE, ["claude", "pytest"], ["eval/"], ["selector/decide.py"], "dseconds < 0 at dmisses = 0 on held-out", 2, "A2", 3.0, "P04"),
 ("N10", "native x86 CPU profile (E-P5-Q4)", "A5", "selector CPU ms per commit", ["N8"], [], ["gh-actions"], ["image"], ["bench/cpu/"], "median of 5 recorded", 1, "A2", 1.0, "P04/P05"),
 ("G2", "gate G2 practice submission", "A1", "practice score + misses", ["N9", "N10"], [], ["git"], ["eval/"], ["ops/submissions.md"], "board read with UTC time", 0, "A2", 0.5, "P04"),
 ("N11", "dynamic verification (optional, E-P3-3)", "A4", "only if time", ["G2"], CODE, ["claude"], ["D-17"], ["selector/verify_dynamic.py"], "identical selections 5/5", 1, "A2", 2.0, "P04"),
 ("N12", "final pick + docs", "A1", "freeze ~Sun 10:00 UTC", ["G2"], [], ["git"], ["ops/submissions.md"], ["ops/final_pick.md"], "chosen commit recorded", 0, "A2", 1.0, "P04"),
 ("G3", "gate G3 cross-family final review", "A2", "0 open findings", ["N12"], [], ["codex"], ["final diff"], ["reviews/G3.md"], "sign-off", 0, "A1", 0.5, "P04"),
]
tasks = [dict(id=r[0], name=r[1], owner=r[2], objective=r[3], deps=r[4], tier=TIER[r[2]], skills=r[5], tools=r[6],
              inputs=r[7], outputs=r[8], acceptance=r[9], deadline="derived: CPM latest finish vs freeze_utc",
              status="todo", retry=r[10], review=r[11], est_h=r[12], source=r[13], optional=r[0] == "N11") for r in rows]
json.dump({"freeze_utc": "2026-11-22T10:00:00Z", "cutoff_utc": "2026-11-22T16:00:00Z",
           "roster": ["A1", "A2", "A3", "A4", "A5", "A6", "A7"], "tasks": tasks},
          open("evidence/phase2_taskgraph.json", "w"), indent=1)
print(len(tasks))
